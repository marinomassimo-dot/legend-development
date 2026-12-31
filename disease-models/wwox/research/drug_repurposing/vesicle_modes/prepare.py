"""Public UCSC processed vectors. Current metadata must agree with the original capture."""
from tools_vt import *
import numpy as np,json,zlib,gzip
from mosaic import animals
new=['guideUMIs','num_guides','num_genes','pct_mt']
modules=dict(transport='Clcn3 Clcn4 Slc17a7 Slc17a6 Slc32a1 Slc6a1 Slc9a9 Slc6a17',gates='Atp6v1h Atp6v1g1 Atp6v1g2 Atp6v1a Atp6v0a1 Atp6v0c Atp6v1f Atp6v1d Atp6ap1 Atp6ap2',assembly='Dmxl2 Rogdi Wdr7',vesicle='Sv2a Syp Syn1 Vamp2',control='Wwox Pvalb Kcnc1 Kcnc2 Syt2 Syt1 Gad1 Gad2 Snap25 Stxbp1',cycle='Synj1 Dnajc6 Hspa8 Ckb Ckmt1 Aldoa Pkm Pgk1 Hk1')
features=' '.join(modules.values()).split()
def encode(p,prev,d,out):
    inputs=[]
    prior={r['name']:r['sha256']for r in tsv(Path(__file__).resolve().parents[1]/'vesicle_thiol'/'perturb_inputs.tsv')}
    def get(f):
        path=next(t/f for t in (p,prev,d) if (t/f).exists())
        check=sha(path)
        if f in prior:assert prior[f]==check
        inputs.append((f,path.stat().st_size,check))
        return path
    m=json.loads(get('dataset.json').read_text())
    assert json.loads(get('new.json').read_text())==m
    idx=json.loads(get('index.json').read_text())
    info={i['name']:i for i in m['metaFields']}
    def vec(k):
        x=np.frombuffer(gzip.decompress(get(k+'.gz').read_bytes()),info[k]['arrType'].lower())
        assert len(x)==m['sampleCount'];return x
    def names(k):return [a for a,n in info[k]['valCounts']]
    tar=names('gene_target');tag=vec('gene_target')
    reg=animals(get('media-3.xlsx'))
    assert np.array_equal(np.bincount(tag),[n for a,n in info['gene_target']['valCounts']])
    nt,st,g=map(tar.index,['Non_target','Safe_target','Wwox'])
    assert (nt,st)==(2,3) and g>st
    guide,ng,genes,mt=map(vec,new)
    dep=vec('numRNAUMIs')
    assert (ng[tag>=2]==1).all() and (guide[tag>=2]>=3).all() and (ng[tag==0]==0).all() and (ng[tag==1]>=2).all()
    assert np.all(genes<=dep)
    ctx=vec('region_level2')==names('region_level2').index('Isocortex')
    hip=vec('region_level2')==names('region_level2').index('HIP')
    it=vec('neuron_type')
    inh=it==names('neuron_type').index('GABA')
    exc=it==names('neuron_type').index('Glut')
    sub=vec('predicted_subclass')
    pv=sub==names('predicted_subclass').index('052 Pvalb Gaba')
    qc=[]
    for site,s in zip(('all','PV','I','E','HIP_I','HIP_E'),(np.ones(len(tag),bool),ctx&inh&pv,ctx&inh,ctx&exc,hip&inh,hip&exc)):
        for t in [g,nt,st]:
            i=s&(tag==t)
            qc.append([site,tar[t],i.sum(),*np.quantile(guide[i],[0,.25,.5,.75,1]),np.median(dep[i]),np.median(genes[i]),np.median(mt[i])])
    write('guide_qc','site arm raw_n guide_min guide_q1 guide_median guide_q3 guide_max depth_median detected_median mt_median',qc)
    sel=(ctx|hip)&(inh|exc)&(tag>=2)
    src=vec('source')[sel]
    data=dict(t=tag[sel],labels=np.array(tar),source=src,batch=vec('batch')[sel],group=vec('predicted_group')[sel],sub=sub[sel],subnames=np.array(names('predicted_subclass')),dep=dep[sel],genes=genes[sel],mt=mt[sel],gu=guide[sel],I=inh[sel],cx=ctx[sel],pv=pv[sel],lit=np.array([reg[s][0]for s in names('source')])[src],age=np.array([reg[s][2]for s in names('source')])[src])
    for g in features:
        path=get(g+'.bin')
        assert idx[g][1]==path.stat().st_size
        b=zlib.decompress(path.read_bytes());pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        raw=np.frombuffer(b,dtype='<f4',offset=pos)
        assert raw.shape==tag.shape
        y=np.expm1(raw[sel].astype(float))*data['dep']/10000
        assert y.min()>=0 and np.abs(y-np.rint(y)).max()<.001 and y.max()<65535
        data[g]=np.rint(y).astype('uint16')
    write('mix_sources','file bytes sha256',inputs)
    np.savez(out/'mix.npz',**data)
    print(sel.sum(),len(features))
if __name__=='__main__':encode(*map(Path,sys.argv[1:]))
