"""Public Wwox mosaic. Sensitivity to high-expressing cells, depth scale and guide labels. Same cache and output arguments as cycle70."""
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
features=['Ckmt1','Ckb']
cols=[genes.index(g) for g in features]
rows=[]
omit=[]
null=[]
rng=np.random.default_rng(20261227)
def run(t,mass,v):
    # Compare ratios within arm, with no molecule count pseudocount.
    z=np.stack([mass[t==i]@v[t==i] for i in range(3)])
    if (z<=0).any():return np.full(5,np.nan)
    r=z[:,0]/z[:,1]
    return np.r_[r[0]/r[1:].mean(),z[0]/z[1:].mean(0),r[0]/r[1:]]
def match(cl,k):
    sel=(sc==cl)&np.isin(a,[ww,2,3])
    t=np.where(a[sel]==ww,0,a[sel]-1)
    m={g:v[sel] for g,v in keys.items()}
    idx,_,w=weights(t,m,d[sel],k,None)
    return t,m['source'],mat[sel][:,cols],d[sel],w,idx
for k in (3,5,10):
    data=[match(cl,k) for cl in [49,53]]
    totals=np.stack([np.bincount(u,weights=w,minlength=len(names('source')))/3 for t,u,z,h,w,b in data])
    shared=totals.min(0)
    for mode in ('common','separate'):
        limits=[]
        random=[]
        for i,(t,u,y,h,w,b) in enumerate(data):
            if mode=='common':
                w=w*shared[u]/np.maximum(totals[i,u],1)
            use=w>0
            raw=y[use]
            t,u,b,h,w=t[use],u[use],b[use],h[use],w[use]
            assert np.allclose(np.bincount(t,weights=w),w.sum()/3)
            z=raw*1e6/h[:,None]
            values={'base':z,'weighted_counts':raw,'presence':(raw>0).astype(float)}
            for q in [.90,.95,.99]:
                cap=np.quantile(z,q,axis=0)
                values[f'cap{q}']=np.minimum(z,cap)
            for lim in [1,2,3,5,10]:
                values[f'max{lim}']=np.minimum(raw,lim)*1e6/h[:,None]
            for label,v in values.items():
                rows.append([k,mode,[49,53][i],label,w.sum()/3,*np.bincount(t),*run(t,w,v)])
            # Remove individual profiles before arm renormalization. A leverage check only.
            base=run(t,w,z)
            vals=[]
            for j in range(len(t)):
                mass=w.copy()
                mass[j]=0
                mass=mass/np.bincount(t,weights=mass)[t]
                vals.append(run(t,mass,z))
            vals=np.stack(vals)
            limits.append((vals[:,0].min(),vals[:,0].max()))
            omit.append([k,mode,[49,53][i],len(t),base[0],*limits[-1],*np.nanmin(vals[:,1:3],0),*np.nanmax(vals[:,1:3],0)])
            # Within matched strata permute labels preserving all arm counts. Descriptive calibration only.
            # The multiset of (arm,weight) pairs is fixed. Draw control and guide assignments jointly.
            reps=20000
            sums=np.zeros((reps,3,2))
            for s in np.unique(b):
                f=b==s
                n=f.sum()
                coef=(np.eye(3)[t[f]]*w[f,None]).T
                for j in range(0,reps,1000):
                    idx=np.argsort(rng.random((1000,n)),axis=1)
                    sums[j:j+1000]+=np.matmul(coef,z[f][idx])
            r=sums[:,:,0]/sums[:,:,1]
            random.append((base[0],r[:,0]/r[:,1:].mean(1)))
        (l,l0),(s,s0)=random
        diff=s0/l0
        assert np.isfinite(diff).all()
        null.append([k,mode,reps,l,s,s/l,limits[1][0]/limits[0][1],limits[1][1]/limits[0][0],*np.quantile(diff,[.025,.50,.975]),int(((l0<=l)&(s0>=s)).sum()),int((diff>=s/l).sum())])
save(out/'cycle71_caps.tsv','bins mode class estimator weight guide_n nt_n safe_n ratio Ckmt1 Ckb vs_nt vs_safe',rows)
save(out/'cycle71_omit.tsv','bins mode class n ratio low high low_Ckmt1 low_Ckb high_Ckmt1 high_Ckb',omit)
save(out/'cycle71_shuffle.tsv','bins mode reps Lamp5 Sst S_over_L min_after_one_each max_after_one_each shuffle_q025 shuffle_q50 shuffle_q975 both_extreme ratio_extreme',null)
