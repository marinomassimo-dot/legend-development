"""Public Wwox mosaic. Same-source Lamp5 and Sst kinase contrast. Arguments as in cycle69."""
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
from idh1 import weights
from itertools import combinations
# Columns are in cycle69 order. Index only by symbol.
ww=target.index('Wwox')
pairs=[]
omits=[]
other=[]
def folds(x):
    # Cell values, common scaling within each arm. No pseudocounts.
    ok=(x>0).all(axis=(1,2))
    r=np.full(len(x),np.nan)
    r[ok]=(x[ok,0,0]/x[ok,0,1])/(x[ok,1:,0]/x[ok,1:,1]).mean(1)
    return r
def values(cl,depth):
    take=sc==cl
    ids=np.flatnonzero(take)
    ind=ids[np.argsort(a[ids],kind='stable')]
    arms=np.split(ind,np.cumsum(np.bincount(a[ind],minlength=len(target)))[:-1])
    by={}
    cols=[genes.index(g) for g in ['Ckmt1','Ckb']]
    for label in range(4,len(target)):
        ids=np.r_[arms[label],arms[2],arms[3]]
        if not len(arms[label]):continue
        t=np.where(a[ids]==label,0,a[ids]-1)
        m={k:v[ids] for k,v in keys.items()}
        _,_,w=weights(t,m,d[ids],depth,None)
        size=w.sum()/3
        if size<=0:continue
        z=mat[ids][:,cols]
        y=np.column_stack([z*1e6/d[ids,None],z,z>0])
        b=np.zeros((len(names('source')),3,7))
        np.add.at(b,(m['source'],t),w[:,None]*np.column_stack([y,np.ones(len(y))]))
        assert np.allclose(b[:,0,-1,None],b[:,:,-1])
        by[label]=b
    return by
mouse_litter=np.array([info[name][0] for name in names('source')])
rng=np.random.default_rng(20261227)
for depth in (3,5,10):
    c1,c2=values(49,depth),values(53,depth)
    keys_both=np.array(sorted(set(c1)&set(c2)))
    j=np.where(keys_both==ww)[0][0]
    b=np.stack([[src[k] for k in keys_both] for src in (c1,c2)])
    for mode in ['separate','common','equal','litter']:
        w=b[:,:,:,0,-1]
        def minimum(x):
            return np.divide(x.min(0),x,out=np.zeros_like(x),where=x>0)
        if mode=='separate':aweight=np.ones_like(w)
        if mode=='common':aweight=minimum(w)
        if mode=='equal':aweight=np.divide(w.min(0)>0,w,out=np.zeros_like(w),where=w>0)
        if mode=='litter':
            sums=np.stack([w[:,:,mouse_litter==u].sum(2) for u in np.unique(mouse_litter)],axis=2)
            aweight=minimum(sums)[:,:,np.searchsorted(np.unique(mouse_litter),mouse_litter)]
        v=b*aweight[:,:,:,None,None]
        mass=v.sum(2)[:,:,0,-1]
        if min(mass[:,j])<=0:continue
        core=v[:,j]
        used=(core[:,:,0,-1]>0).any(0)
        both=(core[:,:,0,-1]>0).all(0)
        litters=np.unique(mouse_litter[used])
        bootstrap=rng.multinomial(len(litters),np.ones(len(litters))/len(litters),size=20000)
        for k,scale in enumerate(['cpm','count','detected']):
            x=v[:,:,:,:,k*2:k*2+2]
            y=x.sum(2)
            u,r=map(folds,y)
            valid=np.isfinite(u)&np.isfinite(r)
            if not valid[j]:continue
            base=y[:,j]
            component=base[:,0]/base[:,1:].mean(1)
            blocks=np.stack([x[:,j,mouse_litter==l].sum(1) for l in litters],1)
            sh=np.einsum('ij,kjmn->kimn',bootstrap,blocks)
            first,last=map(folds,sh)
            positive=np.isfinite(first)&np.isfinite(last)
            z=last[positive]/first[positive]
            pairs.append([depth,mode,scale,*mass[:,j],int(both.sum()),len(litters),*component.ravel(),u[j],r[j],r[j]/u[j],len(z),*np.quantile(z,[.025,.5,.975]),int(((last>1)&(first<1)&positive).sum())])
            for name,ids in [('litter',mouse_litter),('mouse',np.arange(len(mouse_litter)))]:
                remove=np.stack([x[:,j,ids!=i].sum(1) for i in np.unique(ids[used])],1)
                left,right=map(folds,remove)
                ok=np.isfinite(left)&np.isfinite(right)
                z=right[ok]/left[ok]
                if len(z):omits.append([depth,mode,scale,name,len(ok),len(z),min(z),max(z),int(((right>1)&(left<1)&ok).sum())])
            for width in [.25,.5]:
                eligible=valid&(np.abs(mass/mass[:,j,None]-1)<=width+1e-10).all(0)&(keys_both!=ww)
                names_hit=[target[g] for g in keys_both[eligible&(u<=u[j])&(r>=r[j])]]
                if eligible.any():
                    other.append([depth,mode,scale,width,int(eligible.sum()),int((u[eligible]<=u[j]).sum()),int((r[eligible]>=r[j]).sum()),len(names_hit),int(((r[eligible]/u[eligible])>=r[j]/u[j]).sum()),'|'.join(names_hit) or 'none'])
save(out/'cycle70_classes.tsv','bins mode scale mass_L mass_S common_mice litters L_Ckmt1 L_Ckb S_Ckmt1 S_Ckb L_balance S_balance S_over_L valid_draws q025 median q975 opposite_draws',pairs)
save(out/'cycle70_omit.tsv','bins mode scale unit n complete min_S_over_L max_S_over_L opposite',omits)
save(out/'cycle70_background.tsv','bins mode scale support_width eligible lower_L higher_S both ratio joint_targets',other)
