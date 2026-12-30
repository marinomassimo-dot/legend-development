"""Public mouse RNA guide controls. From root, specific288.py UCSC_CACHE OUT.
Inspect transfer of the transport result with real negative-guide subsamples.
"""
from pathlib import Path
import numpy as np
from mature284 import load,band,weighted
from interaction249 import dump
import sys
TARGETS='Snph Myo6 Trak1 Wwox Mfn1 Mfn2 Syt1 Cplx1 Gad1 Gad2'.split()
def ratios(x):
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.concatenate([x,x[...,:1]/x[...,1:2]],axis=-1)
def main(q,out):
    X,d,mice,lit,tg,gg,pv,col=load(q,manifest='dock287.sha256')
    y=np.column_stack([X[g]for g in TARGETS])*1e6/d[:,None]
    state=y[:,6:].sum(1)
    names=TARGETS+['Snph/Myo6']
    u=gg.index('Wwox');ctrl=[gg.index(k)for k in ('Non_target','Safe_target')]
    rng=np.random.default_rng(20261230);R=10000
    ag=[];samples=[];local=[]
    assert (col('num_guides')==1).all()
    for pop,m in [('PV',pv),('SST',~pv)]:
        keys=[mice,col('batch')]
        def bins(x,n):
            v=np.zeros(len(d));v[m]=band(x[m],n)
            return v
        base=keys+[bins(d,5)]
        gu=col('guideUMIs')
        for label,valid,extra in [
                ('base',m,[]),('guide',m,[bins(gu,2)]),('guide8',m&(gu>=8),[]),
                ('mt',m,[bins(col('pct_mt'),2)]),('state',m,[bins(state,2)]),
                ('genes',m,[bins(col('num_genes'),2)]),('all3',m,[bins(state,2),bins(gu,2),bins(col('pct_mt'),2)])]:
            h,ix=np.unique(np.column_stack(base+extra),axis=0,return_inverse=True)
            ix=ix.ravel()
            ids,w,v=weighted(y,valid,tg,ctrl,ix)
            a=tg[ids]
            sums=np.zeros((len(gg),*v.shape[1:]))
            np.add.at(sums,a,v*w[:,None,None])
            support=np.bincount(a,w,minlength=len(gg));M=support[u]
            assert M>0
            j=ids[a==u]
            group=ix[j]
            B,nt=np.unique(group,return_counts=True)
            weights=np.array([w[a==u][group==k].sum() for k in B])
            assert np.allclose(weights,np.rint(weights)) and np.isclose(weights.sum(),M)
            for ref,r in [('N',1),('S',2)]:
                with np.errstate(divide='ignore',invalid='ignore'):
                    q=ratios(sums[:,0])/ratios(sums[:,r])
                score=q[u]
                for n,g in enumerate(names):
                    use=(support>=M*.8)&(support<=M*1.25)&(np.arange(len(gg))!=u)&np.isfinite(q[:,n])
                    ag.append([pop,label,ref,g,M,len(j),np.unique(mice[j]).size,len(set(lit[j])),score[n],use.sum(),sum(q[use,n]<=score[n]),np.median(q[use,n])])
                if label!='base':continue
                cols=np.zeros((R,len(TARGETS)))
                for b,amount in zip(B,np.rint(weights).astype(int)):
                    loc=np.flatnonzero(valid&(tg==ctrl[2-r])&(ix==b))
                    assert len(loc)>=amount>0
                    pool=y[loc]
                    idx=np.argpartition(rng.random((R,len(loc))),amount-1,axis=1)[:,:amount]
                    cols+=pool[idx].sum(1)
                with np.errstate(divide='ignore',invalid='ignore'):
                    res=ratios(cols)/ratios(sums[u,r])
                for n,g in enumerate(names):
                    sel=res[:,n];sel=sel[np.isfinite(sel)]
                    samples.append([pop,ref,g,M,score[n],len(sel),sum(sel<=score[n]),*np.quantile(sel,[.025,.5,.975])])
            for half in [0,1]:
                sub=valid&(tg==u)&(bins(gu,2)==half)
                for k in ['Snph','Trak1','Myo6','Wwox']:
                    local.append([pop,label,half,sub.sum(),k,X[k][sub].sum()])
    dump(out/'specific288.tsv','subclass design ref gene support nuclei mice litters ratio comparators as_low median',ag)
    dump(out/'subsample288.tsv','subclass ref gene support ratio draws as_low low median high',samples)
    dump(out/'guide288.tsv','subclass design half n gene raw_umi',local)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
