"""Small public UCSC feature projection, referencing the existing VM4 matched metadata."""
from pathlib import Path
import numpy as np,sys,json,gzip,zlib,hashlib
from paired_summary import save,root
sys.path.append(str(root.parents[1]/'axonal_reserve_20261225'))
from fetch import get,URL
from urllib.request import urlopen
extra='Ap2a1 Ap2a2 Ap2b1 Ap2m1 Ap2s1 Ap3m2 Ap3b2 Cltc Clta Cltb Syt3 Syt7 Dnm1 Gak Sh3gl2'.split()
def main(cache,mosaic,old):
    folder=cache/'mosaic'
    folder.mkdir(exist_ok=True)
    metadata=json.loads((mosaic/'dataset.json').read_text())
    idx=json.loads((mosaic/'index.json').read_text())
    info={i['name']:i for i in metadata['metaFields']}
    def v(k):return np.frombuffer(gzip.decompress((mosaic/(k+'.gz')).read_bytes()),info[k]['arrType'].lower())
    def member(k,t):return v(k)==[z[0] for z in info[k]['valCounts']].index(t)
    valid=(v('gene_target')>=2)&(member('neuron_type','GABA')|member('neuron_type','Glut'))&(member('region_level2','Isocortex')|member('region_level2','HIP'))
    subset=valid&(np.isin(v('gene_target'),[j for j,(t,n) in enumerate(info['gene_target']['valCounts']) if t in ['Wwox','Non_target','Safe_target']+extra]))
    a=np.load(old/'mix.npz')
    out={'position':np.flatnonzero(subset[valid])}
    for k,j in [('source','source'),('t','gene_target'),('batch','batch'),('dep','numRNAUMIs')]:assert np.array_equal(a[k],v(j)[valid])
    inputs=[]
    for g in extra+['Wwox','Clcn3']:
        f=next((d/(g+'.bin') for d in [mosaic,old/'mix',folder] if (d/(g+'.bin')).is_file()),None)
        if f is None:
            get(folder,g+'.bin','exprMatrix.bin',idx[g]);f=folder/(g+'.bin')
        assert f.stat().st_size==idx[g][1]
        b=zlib.decompress(f.read_bytes());pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        raw=np.frombuffer(b,dtype='<f4',offset=pos)
        assert raw.shape==subset.shape
        y=np.expm1(raw[subset].astype(float))*v('numRNAUMIs')[subset]/10000
        assert y.min()>=0 and np.abs(y-np.rint(y)).max()<.001 and y.max()<65535
        out[g]=np.rint(y).astype('uint16')
        if g in a.files:assert np.array_equal(out[g],a[g][out['position']])
        inputs.append(dict(gene=g,start=idx[g][0],size=idx[g][1],sha256=hashlib.sha256(f.read_bytes()).hexdigest(),source=URL+'exprMatrix.bin'))
        print(g,int(y.size),int(out[g].sum()),flush=True)
    save('adaptor_inputs.tsv',inputs)
    np.savez_compressed(cache/'adaptor.npz',**out)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
