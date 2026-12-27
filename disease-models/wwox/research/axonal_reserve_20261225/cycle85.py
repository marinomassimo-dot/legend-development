"""Post hoc two-system comparison across targets. Uses cycle84.sha256 and the cycle72 mosaic."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle84.sha256')
genes=[l.split()[1][:-4] for l in manifest.read_text().splitlines()]
fields={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
def meta(k):
    return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
def names(k):return [s for s,n in fields[k]['valCounts']]
tag=meta('gene_target')
target=names('gene_target')
assert target[2:4]==['Non_target','Safe_target']
keep=(meta('neuron_type')==names('neuron_type').index('GABA'))&(meta('region_level2')==names('region_level2').index('Isocortex'))&(tag>=2)
targets=tag[keep]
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
ww=target.index('Wwox')
def values(cl,depth):
    take=(sc!=52) if cl==0 else (sc==cl)
    ids=np.flatnonzero(take)
    ind=ids[np.argsort(targets[ids],kind='stable')]
    arms=np.split(ind,np.cumsum(np.bincount(targets[ind],minlength=len(target)))[:-1])
    by={}
    cols=[genes.index(g) for g in ['Abcc1','Gclc','Gsr','Gclm','Slc1a1']]
    for label in range(4,len(target)):
        ids=np.r_[arms[label],arms[2],arms[3]]
        if not len(arms[label]):continue
        t=np.where(targets[ids]==label,0,targets[ids]-1)
        m={k:v[ids] for k,v in keys.items()}
        _,_,w=weights(t,m,d[ids],depth,None)
        size=w.sum()/3
        if size<=0:continue
        z=mat[ids][:,cols]
        y=np.column_stack([z*1e6/d[ids,None],z,z>0])
        b=np.zeros((len(names('source')),3,16))
        np.add.at(b,(m['source'],t),w[:,None]*np.column_stack([y,np.ones(len(y))]))
        assert np.allclose(b[:,0,-1,None],b[:,:,-1])
        by[label]=b
    return by
mouse_litter=np.array([info[name][0] for name in names('source')])
def contrasts(x):
    with np.errstate(divide='ignore',invalid='ignore'):
        v=x[...,0,:]/x[...,1:,:].mean(-2)
        return np.concatenate([v,(v[...,0]/v[...,1])[...,None]],axis=-1)
tests='Abcc1 Gclc Gsr Gclm Slc1a1 Abcc1_over_Gclc'.split()
rows=[]
paired=[]
rng=np.random.default_rng(20261227)
absolute=[]
for k in (5,3,10):
    pv=values(52,k)
    for sub in (0,):
        other=values(sub,k)
        ids=sorted(set(pv)&set(other))
        ix=ids.index(ww)
        first=np.stack([pv[i] for i in ids])
        second=np.stack([other[i] for i in ids])
        for pairing in ('within_mouse','all_mice'):
            u,v=first,second
            if pairing=='within_mouse':
                a,b=(r[:,:,0,-1] for r in (first,second))
                wt=np.minimum(a,b)
                u,v=(x*np.divide(wt,y,out=np.zeros_like(y),where=y>0)[:,:,None,None] for x,y in [(first,a),(second,b)])
            for off,scale in [(0,'cpm'),(5,'weighted_counts'),(10,'detection')]:
                x=u[:,:,:,off:off+5]
                y=v[:,:,:,off:off+5]
                p=contrasts(x.sum(1))
                q=contrasts(y.sum(1))
                w=np.column_stack([r[:,:,0,-1].sum(1) for r in (u,v)])
                if scale=='cpm':
                    b=np.stack([x[ix].sum(0),y[ix].sum(0)])
                    b=b/w[ix,:,None,None]
                    for j,g in enumerate(tests[:5]):
                        absolute.append([k,pairing,g,*w[ix],*b[0,:,j],*b[1,:,j],b[0,0,j]/b[1,0,j],b[0,1:,j].mean()/b[1,1:,j].mean()])
                masks=[np.all((w>=w[ix]/tol)&(w<=w[ix]*tol)&(w>0),1) for tol in (1.5,2)]
                for tol,mask in zip((1.5,2),masks):
                    mask[ix]=False
                    for j,test in enumerate(tests):
                        z=(mask&np.isfinite(p[:,j])&np.isfinite(q[:,j])&(p[:,j]>0)&(q[:,j]>0))
                        ratios=p[z,j]/q[z,j]
                        with np.errstate(divide='ignore',invalid='ignore'):ratio=p[ix,j]/q[ix,j]
                        rows.append([k,sub,pairing,scale,tol,test,*w[ix],p[ix,j],q[ix,j],ratio,z.sum(),
                                     sum(ratios<=ratio),sum(ratios>=ratio),sum(p[z,j]<=p[ix,j]),sum(q[z,j]<=q[ix,j])])
                    # Exploratory joint tails use high Abcc1 and low Gclc in PV, the opposite in the second arm.
                    z=mask&np.isfinite(p[:,5])&np.isfinite(q[:,5])&(p[:,5]>0)&(q[:,5]>0)
                    four=(p[:,0]>=p[ix,0])&(p[:,1]<=p[ix,1])&(q[:,0]<=q[ix,0])&(q[:,1]>=q[ix,1])
                    if pairing=='within_mouse':
                        both=(u[ix,:,0,-1]>0)&(v[ix,:,0,-1]>0)
                        lt=np.unique(mouse_litter[both])
                        a,b=(np.stack([r[ix,mouse_litter==l].sum(0) for l in lt]) for r in (x,y))
                        reps=rng.multinomial(len(lt),[1/len(lt)]*len(lt),size=20000)
                        boot=[contrasts(np.einsum('br,rqj->bqj',reps,r)) for r in (a,b)]
                        for j in (0,1,2,3,4,5):
                            with np.errstate(divide='ignore',invalid='ignore'):
                                r=boot[0][:,j]/boot[1][:,j]
                            f=r[np.isfinite(r)&(r>0)]
                            paired.append([k,sub,scale,tol,tests[j],both.sum(),len(lt),w[ix,0],z.sum(),sum(z&four),len(f),*np.quantile(f,[.025,.975])])
save(out/'cycle85_depth.tsv','bins subgroup pairing scale tolerance test pv_support other_support pv_fold other_fold split comparators split_le split_ge pv_le alternative_le',rows)
save(out/'cycle85_overlap.tsv','bins subgroup scale tolerance test mice litters support eligible match_all usable q025 q975',paired)

save(out/'cycle85_levels.tsv','bins pairing gene pv_support other_support pv_guide pv_non_target pv_safe other_guide other_non_target other_safe guide_ratio control_ratio',absolute)
