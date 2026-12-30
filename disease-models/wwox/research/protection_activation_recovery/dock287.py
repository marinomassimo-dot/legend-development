"""Public mouse transport and quality-control context. Run from repository root
with the same inputs as 284 and 276 plus the cache manifest for 287.
Arguments UCSC_CACHE OUT. No cell-level export or inference on UMI replicates.
"""
import sys
from pathlib import Path
import numpy as np
from mature284 import load,band
from branch276 import design,fold,pinned
from interaction249 import dump
BASE='Vdac1 Tomm20 Cox4i1 Ndufs1'.split()
def gm(x):
    return np.exp(np.mean(np.log(x),axis=0))
def mosaic(q,out):
    X,d,mice,lit,tg,gg,pv,col=load(q,manifest='dock287.sha256')
    genes=list(X);raw=np.column_stack(list(X.values()))
    cpm=raw*1e6/d[:,None]
    ref=[genes.index(g) for g in BASE]
    cohort=[gg.index(k)for k in ('Wwox','Non_target','Safe_target')]
    keep=np.isin(tg,cohort)
    agg=[];by=[]
    for group,g in [('PV',pv),('SST',~pv)]:
        use=g&keep
        for n in (5,1,3,10):
            keys=np.column_stack([mice[use],col('batch')[use],band(d[use],n)])
            a,idx=np.unique(keys,axis=0,return_inverse=True)
            z=np.bincount(idx.ravel(),minlength=len(a))
            arr=np.flatnonzero(use)
            sides=[np.where(tg[arr]==t)[0]for t in cohort]
            ids=[idx.ravel()[v]for v in sides]
            counts=np.array([np.bincount(i,minlength=len(z)) for i in ids])
            common=counts.min(axis=0)
            assert np.all(counts.sum(0)==z)
            included=[];contrib=[]
            for pos,slots,num in zip(sides,ids,counts):
                k=arr[pos];wt=common[slots]/num[slots]
                included.append(raw[k[wt>0]].sum(0))
                ct=np.zeros((lit.max()+1,len(genes)))
                np.add.at(ct,lit[k],cpm[k]*wt[:,None])
                contrib.append(ct)
            v=np.stack(contrib);t=v.sum(1)
            assert (t[:,ref]>0).all()
            by_lit=np.flatnonzero(v[0].sum(1)>0)
            for label,j in [('N',1),('S',2)]:
                with np.errstate(divide='ignore',invalid='ignore'):
                    ratio=t[0]/t[j];norm=ratio/gm(ratio[ref])
                    om=t[:,None,:]-v[:,by_lit,:]
                    loo=om[0]/om[j]
                    nl=loo/gm(loo[:,ref].T)[:,None]
                for i,k in enumerate(genes):
                    agg.append([group,n,label,k,common.sum(),len(by_lit),int(included[0][i]),int(included[j][i]),t[0,i]/common.sum(),t[j,i]/common.sum(),ratio[i],norm[i],loo[:,i].min(),loo[:,i].max(),nl[:,i].min(),nl[:,i].max()])
            for h in by_lit:
                for k in ['Snph','Pak3','Myo6','Prkaa1','Prkaa2','Wwox']:
                    a,b,c=v[:,h,genes.index(k)]
                    by.append([group,n,k,int(h),a,b,c])
    dump(out/'dock287.tsv','subclass bands ref gene support litters guide_umi ref_umi guide_cpm ref_cpm ratio relative omit_min omit_max relative_min relative_max',agg)
    dump(out/'lit287.tsv','subclass bands gene litter_group sum_weighted_w sum_weighted_n sum_weighted_s',by)
    return genes
def tissue(genes,out):
    _,paths=pinned()
    bag=[]
    for study,c,data in design(paths,[g.upper()for g in genes]):
        for scope in ('coding','all'):
            targets={}
            for g in genes:
                vals=[x for gene,k,n,x in data.values() if gene==g.upper() and (scope=='all'or k=='protein_coding')]
                if vals:targets[g]=np.sum(vals,axis=0)
            den=gm(np.array([targets[g] for g in BASE]))
            for g,v in targets.items():
                lo=[fold(np.delete(v/den,i),np.delete(c,i))for i in range(len(v))]
                bag.append([study,scope,g,v[c].mean(),v[~c].mean(),fold(v,c),fold(v/den,c),min(lo),max(lo)])
    dump(out/'region287.tsv','dataset scope gene mean_ctrl mean_ko ratio relative omit_rel_min omit_rel_max',bag)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    tissue(mosaic(cache,out),out)
