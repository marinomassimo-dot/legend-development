"""Reconstruct selected public perturbation profiles and verify alignment to the earlier class extraction."""
from tools_vt import *
import numpy as np
from features import glist
import json,gzip,zlib
from mosaic import animals
def build(p,cache,full=False):
    m=json.loads((p/'dataset.json').read_text())
    info={i['name']:i for i in m['metaFields']}
    inputs=[]
    def loadfile(f):
        inputs.append((f.name,f.stat().st_size,sha(f)))
        return f
    def vec(k):
        x=np.frombuffer(gzip.decompress(loadfile(p/(k+'.gz')).read_bytes()),info[k]['arrType'].lower())
        assert len(x)==m['sampleCount'];return x
    def labels(k):return [a for a,n in info[k]['valCounts']]
    for key in ['index.json','dataset.json','media-3.xlsx']:loadfile(p/key)
    classes=['Wwox','Non_target','Safe_target']
    tag=vec('gene_target')
    region=vec('region_level2')
    tp=vec('neuron_type')
    inh=tp==labels('neuron_type').index('GABA')
    exc=tp==labels('neuron_type').index('Glut')
    ctx=region==labels('region_level2').index('Isocortex')
    hip=region==labels('region_level2').index('HIP')
    idx=np.isin(tag,[labels('gene_target').index(g) for g in classes]) & (ctx|hip) & (inh|exc)
    if full:idx=(tag>=2)&ctx&inh
    depth=vec('numRNAUMIs')[idx].astype(float)
    reg=animals(p/'media-3.xlsx')
    cat=np.column_stack([vec(k)[idx] for k in ('source','batch','predicted_group','predicted_subclass')])
    litter=np.array([reg[s][0] for s in labels('source')])[cat[:,0]]
    age=np.array([reg[s][2] for s in labels('source')])[cat[:,0]]
    data=dict(inh=inh[idx],names=np.array(labels('gene_target')),sub=np.array(labels('predicted_subclass')),dep=depth,cat=cat,lit=litter,age=age,cx=ctx[idx],tag=tag[idx])
    prev=np.load(p/'classes.npz') if not full and (p/'classes.npz').exists() else None
    if prev is not None:
        for k,v in data.items():assert np.array_equal(prev[k],v)
    key=json.loads((p/'index.json').read_text())
    for g in glist:
        if g=='Gpx4':
            assert g not in key;continue
        f=p/(g+'.bin')
        if not f.exists():f=cache/'mosaic'/f.name
        assert f.stat().st_size==key[g][1]
        b=zlib.decompress(loadfile(f).read_bytes())
        pos=2+int.from_bytes(b[:2],'little')
        assert b[2:pos].decode()==g
        raw=np.frombuffer(b,dtype='<f4',offset=pos)
        assert raw.shape==idx.shape
        v=np.expm1(raw[idx].astype(float))*depth/10000
        assert v.min()>=0 and np.abs(v-np.rint(v)).max()<.001
        data[g]=np.rint(v).astype('int32')
        if prev is not None and g in prev:assert np.array_equal(data[g],prev[g])
    if full:
        assert [[str(i)for i in r]for r in inputs]==[list(x.values()) for x in tsv('perturb_inputs.tsv')]
    else:write('perturb_inputs','name bytes sha256',inputs)
    np.savez(cache/('all_inh.npz'if full else 'three.npz'),**data)
    print(len(depth),len(set(litter)),len(set(cat[:,0])),len(set(tag[idx])))
if __name__=='__main__':build(*map(Path,sys.argv[1:3]),full="--all" in sys.argv)
