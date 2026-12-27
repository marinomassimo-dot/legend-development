"""Mosaic synthesis versus uptake. Same inputs as cycle72. Explore guide specificity and class differences."""
import numpy as np
from pathlib import Path
import sys,json,gzip
from pv_transfer import save
from resolution import feature_columns
from mosaic import animals
cache,out=map(Path,sys.argv[1:])
manifest=Path(__file__).with_name('cycle72.sha256')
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
ww=target.index('Wwox')
def values(cl,depth):
    take=sc==cl
    ids=np.flatnonzero(take)
    ind=ids[np.argsort(a[ids],kind='stable')]
    arms=np.split(ind,np.cumsum(np.bincount(a[ind],minlength=len(target)))[:-1])
    by={}
    cols=[genes.index(g) for g in ['Gclc','Gclm','Gss','Slc1a1','Gsr']]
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
        b=np.zeros((len(names('source')),3,16))
        np.add.at(b,(m['source'],t),w[:,None]*np.column_stack([y,np.ones(len(y))]))
        assert np.allclose(b[:,0,-1,None],b[:,:,-1])
        by[label]=b
    return by
mouse_litter=np.array([info[name][0] for name in names('source')])
def contrast(x):
    with np.errstate(divide='ignore',invalid='ignore'):
        v=x[...,0,:]/x[...,1:,:].mean(-2)
        synth=np.prod(v[...,:3],-1)**(1/3)
        return synth/v[...,3],synth/v[...,4],synth,np.max(v[...,:3],-1)
outp=[]
comp=[]
rng=np.random.default_rng(20261227)
for k in [5,3,10]:
    classes=[values(c,k) for c in [52,53,49]]
    for cl,b in zip([52,53,49],classes):
        idx=sorted(b)
        j=idx.index(ww)
        z=np.stack([b[i].sum(0) for i in idx])
        for off,scale in [(0,'cpm'),(5,'weighted_counts'),(10,'detection')]:
            s,r,y,peak=contrast(z[:,:,off:off+5])
            w=z[:,0,-1]
            for tol in (1.5,2,1000):
                mask=(w>=w[j]/tol)&(w<=w[j]*tol)&(w>0)&np.isfinite(s)&(s>0)&np.isfinite(r)&np.isfinite(y)
                mask[j]=False
                outp.append([k,cl,scale,tol,w[j],s[j],r[j],y[j],peak[j],mask.sum(),sum(mask&(s<=s[j])),sum(mask&(r<=r[j])),sum(mask&(y<=y[j])),sum(mask&(peak<=peak[j])),sum(mask&(s<=s[j])&(r<=r[j]))])
    for cl,alt in zip([53,49],classes[1:]):
        x=np.stack([classes[0][ww],alt[ww]])
        w=x[:,:,0,-1]
        wt=np.divide(w.min(0),w,where=w>0,out=np.zeros_like(w))
        x=x*wt[:,:,None,None]
        used=x[0,:,0,-1]>0
        lt=np.unique(mouse_litter[used])
        reps=rng.multinomial(len(lt),[1/len(lt)]*len(lt),size=20000)
        for off,scale in [(0,'cpm'),(5,'weighted_counts'),(10,'detection')]:
            v=x[:,:,:,off:off+5]
            a0=contrast(v.sum(1))
            split=np.stack([v[:,mouse_litter==l].sum(1) for l in lt],1)
            boots=contrast(np.einsum('br,irqj->ibqj',reps,split))
            for item,ratio,bv in zip(['synthesis_vs_entry','synthesis_vs_recycling','synthesis'],a0,boots):
                with np.errstate(divide='ignore',invalid='ignore'):br=bv[0]/bv[1]
                finite=br[np.isfinite(br)&(bv[0]>0)&(bv[1]>0)]
                comp.append([k,cl,scale,item,w.min(0).sum(),used.sum(),len(lt),*ratio,ratio[0]/ratio[1],len(finite),*np.quantile(finite,[.025,.975])])
save(out/'cycle74_pv.tsv','bins subgroup scale tolerance support vs_entry vs_recycling synth max_component comparators as_low_entry as_low_recycling as_low_synth as_low_max joint',outp)
save(out/'cycle74_paired.tsv','bins other scale item support mice litters Pvalb alternative ratio usable q025 q975',comp)
