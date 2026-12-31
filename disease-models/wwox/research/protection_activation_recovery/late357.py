"""Public M1 probe. Run after work357.py with SCRATCH OUT. BLAS threads = 1 recommended."""
from pathlib import Path
import numpy as np
from scipy.special import expit
from predict265 import features, countmean, col
from interaction249 import dump
import json
import sys

def get_data(q,mode='exon',level='base',gap=20,qc='clean'):
    raw=json.loads((q/(mode+'_'+level+'.json')).read_text())
    return [s for s in raw if s['gap']==gap and s[qc]]

def design(rows):
    x,n=features(rows,'passive')
    w=np.column_stack([col(rows,'first'),np.log1p(col(rows,'n1'))])
    return np.column_stack([x[:,:n],w,x[:,n:]]),n+w.shape[1]

def fit(x,n,y,w,alpha=4):
    # Penalized logit, very weak intercept shrinkage. Standardize continuous columns on training only.
    ix=w>0
    xx=x[ix]
    wt=w[ix]
    mu=np.average(xx,axis=0,weights=wt)
    z=xx-mu
    scale=np.sqrt(np.average(z[:,:n]**2,axis=0,weights=wt))
    scale[scale<1e-8]=1
    z[:,:n]/=scale
    z=np.c_[np.ones(len(z)),z]
    beta=np.zeros(z.shape[1])
    ridge=np.eye(len(beta))*alpha
    ridge[0,0]=.01
    u=y[ix]
    for _ in range(60):
        prob=expit(z@beta)
        change=np.linalg.solve((z.T*(wt*prob*(1-prob)))@z+ridge, z.T@(wt*(u-prob))-ridge@beta)
        beta+=change
        if abs(change).max()<1e-8: break
    else: raise ValueError('no convergence')
    beta[1:n+1]/=scale
    return expit((x-mu)@beta[1:]+beta[0])

def extend(rows,x,n,markers):
    if not markers:return x,n
    w=np.column_stack([col(rows,k) for k in markers])
    return np.column_stack([x[:,:n],w,x[:,n:]]),n+len(markers)

def evaluate(rows):
    base,n=design(rows)
    ms=col(rows,'mouse')
    room=col(rows,'prep')=='room'
    assert not set(ms[room])&set(ms[~room])
    y=(col(rows,'n6')>0).astype(float)
    names={'baseline':[], 'Kcnb1':['Kcnb1'], 'Acan':['Acan'],'both':['Kcnb1','Acan']}
    pred={}
    for name,m in names.items():
        x,k=extend(rows,base,n,m)
        p=np.full_like(y,np.nan)
        for group in np.unique(ms[room]):
            test=room&(ms==group)
            p[test]=fit(x,k,y,(room&~test).astype(float))[test]
        p[~room]=fit(x,k,y,room.astype(float))[~room]
        assert np.isfinite(p).all()
        pred[name]=p
    for series,test in [('room',room),('warm',~room)]:
        def avg(z):return countmean(z[test],ms[test])
        for name,ref in [('Kcnb1','baseline'),('Acan','baseline'),('both','Kcnb1'),('both','Acan'),('both','baseline')]:
            e=avg((pred[name]-y)**2)
            r=avg((pred[ref]-y)**2)
            yield [series,name,ref,sum(test),len(e),sum(y[test]),avg(y).mean(),avg(pred[name]).mean(),r.mean(),e.mean(),(r-e).mean(),sum(r>e)]

def main(q,out):
    summary=[];support=[]
    for mode in ('exon','sum'):
        for level,qc in [('base','clean'),('low','clean'),('high','clean'),('base','stable')]:
            for gap in (20,0,100):
                rows=get_data(q,mode,level,gap,qc)
                entry=[v for v in rows if v['n1']]
                for series in ('room','warm'):
                    a=[v for v in rows if v['prep']==series]
                    support.append([mode,level,qc,gap,series,len(a),sum(v['n']==0 for v in a),
                                    sum(v['n1']>0 for v in a),sum(v['n6']>0 for v in a),
                                    sum(v['n1']>0 and v['n6']>0 for v in a)])
                for row in evaluate(entry):summary.append([mode,level,qc,gap,*row])
    dump(out/'entry357.tsv','mode level qc gap series valid silent early late both',support)
    dump(out/'late357.tsv','mode level qc gap series model reference cells mice successes outcome predicted reference_brier model_brier brier_gain mice_improved',summary)

if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
