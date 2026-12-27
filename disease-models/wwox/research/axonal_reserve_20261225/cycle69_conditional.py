"""Redistribute fine weights within each coarser stratum and arm. Cache and output as for cycle69."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle69.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=(meta('neuron_type')==names('neuron_type').index('GABA'))&(meta('region_level2')==names('region_level2').index('Isocortex'))&(tag>=2)
a=tag[keep]
keys={k:meta(k)[keep] for k in ['source','batch','predicted_group','predicted_subclass']}
subnames=names('predicted_subclass')
sc=np.array([int(n.split()[0]) if n.split()[0].isdigit() else -1 for n in subnames])[keys['predicted_subclass']]
assert 'Pvalb chandelier' in next(n for n in subnames if n.startswith('051 '))
d=meta('numRNAUMIs')[keep].astype(float)
labels,mat=feature_columns(cache,keep,d,genes,manifest.name)
assert labels==genes
info=animals(cache/'media-3.xlsx')
lit=np.array([info[name][0] for name in names('source')])[keys['source']]
ww=target.index('Wwox')
sel=(sc==49)&np.isin(a,[ww,2,3])
t=np.where(a[sel]==ww,0,a[sel]-1)
def bit(label):return mat[sel,genes.index(label)]>0
def encode(cols):
    return np.unique(np.column_stack(cols),axis=0,return_inverse=True)[1].ravel()
def weights(u):
    v=np.bincount(u*3+t,minlength=(max(u)+1)*3).reshape(-1,3)
    return v.min(1)[u]/v[u,t]
def contrast(x):return x[:,0]/x[:,1:].mean(axis=1)
targets=['Mpc1','Slc16a7','Ckmt1','Ckb']
y=mat[sel][:,[genes.index(g) for g in targets]]*1e6/d[sel,None]
reps=20000
seed=20261227
rng=np.random.default_rng(seed)
rows=[]
for bins in (3,5,10):
    cols=[v[sel] for v in keys.values()]+[np.searchsorted(np.quantile(d[sel],np.arange(1,bins)/bins),d[sel]),bit('Lamp5'),bit('Reln')]
    coarse=encode(cols)
    fine=encode(cols+[bit('Ndnf'),bit('Cplx3')])
    wc,wf=weights(coarse),weights(fine)
    idx=coarse*3+t
    sums=np.zeros((reps,3,len(targets)))
    nchange=0
    for level in np.unique(idx):
        z=idx==level
        w=wf[z]
        if not w.sum():continue
        arm=level%3
        if w.min()==w.max():
            sums[:,arm]+=w@y[z]
            continue
        nchange+=1
        for start in range(0,reps,500):
            order=np.argsort(rng.random((500,len(w))),axis=1)
            sums[start:start+500,arm]+=w[order]@y[z]
    observed=lambda w:contrast(np.array([[w[t==j]@y[t==j] for j in range(3)]]))[0]
    c0,c1=observed(wc),observed(wf)
    assert np.isclose(wf.sum()/3, {3:53,5:41,10:35}[bins])
    null=contrast(sums)
    for i,g in enumerate(targets):
        v=null[:,i]
        assert np.isfinite(v).all()
        rows.append([bins,g,seed,reps,int(wc.sum()/3+.5),int(wf.sum()/3+.5),nchange,c0[i],c1[i],*np.quantile(v,[.025,.50,.975]),int((v>=c1[i]-1e-10).sum()),int((v<=c1[i]+1e-10).sum()),int((v>=1).sum())])
save(out/'cycle69_permute.tsv','bins gene seed draws coarse_weight fine_weight variable_stratum_arms coarse_ratio fine_ratio q025 q50 q975 at_least_observed at_most_observed at_least_one',rows)
