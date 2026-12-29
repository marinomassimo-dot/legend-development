"""Public aggregate RNA sensitivity. Run python3 interaction249.py CACHE AUX OUT from root.
Prepare the local-only AUX context using context249.py. Normalized counts use no pseudocount.
"""
import numpy as np
from itertools import product
from pathlib import Path
import sys
from oxidant248 import load
from contrast228 import comparable
from balance227 import support
from ph242 import save

GENES='Kcnq5 Gpx1 Gsr Gclc Gclm Gss Kcnq2 Kcnq3 Kcnj11 Abcc8 Hcn1 Adora1 Prdx2 Wwox'.split()
NAMES=GENES+['synthesis','M','KATP']
def dump(path,keys,rows):
    save(path,keys,[['NA' if isinstance(i,(float,np.floating))and not np.isfinite(i)else i for i in v]for v in rows])
def measures(z):
    # z is two classes by three arms by measures
    with np.errstate(divide='ignore',invalid='ignore'):
        v=z[:,[0,0,2]]/z[:,[1,2,1]]
        return np.concatenate([v,v[:1]/v[1:]],0)
def sums(gs,q,lit):
    lt=sorted({lit[l[0][0]]for region in gs for l,w in region})
    z=np.zeros((len(lt),2,3,q.shape[1]))
    for i,region in enumerate(gs):
        for cells,w in region:
            j=lt.index(lit[cells[0][0]])
            for arm,idc in enumerate(cells):z[j,i,arm]+=w*q[idc].mean(0)
    return z
def sample(gs,arm,q,rng,draws):
    # For each animal-batch, sample Wwox-sized groups from controls in the same subclass and depth.
    z=np.zeros((draws,2,q.shape[1]))
    for i,region in enumerate(gs):
        for cells,w in region:
            pool=q[cells[arm]]
            m=min(map(len,cells))
            if m==1:
                z[:,i]+=w*pool[rng.integers(len(pool),size=draws)]
            else:
                for k in range(0,draws,256):
                    end=min(k+256,draws)
                    ids=np.argpartition(rng.random((end-k,len(pool))),m-1,axis=1)[:,:m]
                    z[k:end,i]+=w*pool[ids].mean(1)
    return z
def run(cache,aux,out):
    g,a,d,x,src,lit,cat,m=load(cache)
    t=np.load(aux/'context249.npz')
    for k,j in [('source',src),('depth',d),('arm',a)]:assert np.array_equal(t[k],j)
    u=x[:,[g.index(gene)for gene in GENES]]
    rc=np.column_stack([u,u[:,3:6].sum(1),u[:,6:8].sum(1),u[:,8:10].sum(1)])
    y=1e6*rc/d[:,None]
    used=(m['ctxPV']|m['ctxOtherI'])
    keep=np.ones(len(a),bool)
    # First two controls are distinct. All comparisons reuse the same targeted profiles.
    schemes=[('main',keep,cat,5),('depth1',keep,cat,1),('depth10',keep,cat,10),
        ('pass',t['passes'],cat,5),('pass80',t['passes']&(t['quality']>=.8),cat,5),
        ('supertype',t['passes'],np.c_[cat[:,:3],t['subtype']],5),
        ('guide_depth',keep,np.c_[cat[:,:3],cat[:,3]*2+(t['guide_count']>10)],5)]
    schemes += [('omit'+str(k),t['guide']!=k,cat,5)for k in range(1,5)]
    schemes += [('only'+str(k),(t['guide']==k)|(a!=0),cat,5)for k in range(1,5)]
    results=[];resample=[];overview=[];signs=[]
    for typ,mask,c,bins in schemes:
        groups=[support(mask&m[key],c,a,d,bins)for key in ('ctxPV','ctxOtherI')]
        for common in ['independent','source','min']:
            gs=([[(b,min(map(len,b))) for b in region]for region in groups]if common=='independent'else comparable(groups,c,common))
            if not all(gs):continue
            z=sums(gs,y,lit)
            totals=z.sum(0)
            reference=measures(totals)
            lo=np.stack([measures(totals-sub)for sub in z])
            n=np.array([np.concatenate([b[0]for b,w in region]) for region in gs],dtype=object)
            inds=[np.asarray(b,dtype=int)for b in n]
            counts=np.array([rc[v].sum(0)for v in inds])
            overview.append([typ,common,len(z),*[len(k)for k in inds],*[len(np.unique(src[k]))for k in inds],
                             *[len(np.unique(t['guide'][k]))for k in inds]])
            for k,name in enumerate(NAMES):
                for i,label in enumerate(['Pvalb','other','relative']):
                    v=reference[i,:,k]
                    results.append([typ,common,label,name,*counts[:,k],*v,lo[:,i,0,k].min(),lo[:,i,0,k].max(),
                                    lo[:,i,1,k].min(),lo[:,i,1,k].max()])
            if typ!='main' or common!='source':continue
            rng=np.random.default_rng(20261229249)
            draws=25000
            sign=np.array(list(product([-1,1],repeat=len(z))))
            # Litter-level score for an additive contrast across the same mice.
            for arm in [1,2]:
                nz=z[:,:,0]-z[:,:,arm]
                diff=np.stack([nz[:,0],nz[:,1],nz[:,0]-nz[:,1]],1)
                for j,label in enumerate(['Pvalb','other','relative']):
                    sim=sign@diff[:,j]
                    for i,name in enumerate(NAMES):
                        signs.append([arm,label,name,len(z),int((diff[:,j,i]>0).sum()),diff[:,j,i].sum()/len(np.unique(src[inds[0]])),
                                      int((abs(sim[:,i])>=abs(diff[:,j,i].sum())-1e-8).sum()),len(sign)])
                pseudo=sample(gs,arm,y,rng,draws)
                raw=pseudo/totals[None,:,arm]
                score=np.stack([raw[:,0],raw[:,1],raw[:,0]-raw[:,1]],axis=1)
                val=totals[:,0]/totals[:,arm]
                target=np.stack([val[0],val[1],val[0]-val[1]])
                for i,label in enumerate(['Pvalb','other','relative']):
                    for j,name in enumerate(NAMES):
                        sample_values=score[:,i,j]
                        est=target[i,j]
                        low,hi=np.quantile(sample_values,[.025,.975])
                        pivot=0 if i==2 else 1
                        resample.append([arm,label,name,est,low,hi,float((abs(sample_values-pivot)>=abs(est-pivot)-1e-10).mean())])
    dump(out/'panel249.tsv','mask match group endpoint W_PV_UMI W_other_UMI wn ws sn min_wn max_wn min_ws max_ws',results)
    dump(out/'support249.tsv','mask match litters targeted_pv targeted_other mice_pv mice_other labels_pv labels_other',overview)
    dump(out/'draws249.tsv','control comparison endpoint fold_or_difference q025 q975 as_far',resample)
    dump(out/'cluster249.tsv','control comparison endpoint litters positive_litters additive_CPM as_far possible',signs)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
