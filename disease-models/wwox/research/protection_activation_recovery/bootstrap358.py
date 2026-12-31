"""Refit the entire mouse holdout after sampling mice. Public M1, SCRATCH OUT [start stop].
Full run is numbered 0 (unperturbed) through 2000. Save only aggregate losses."""
from pathlib import Path
import numpy as np
from late357 import get_data, col, fit, design, extend, countmean
import csv
import sys
import os

N=2000
def prepare(scratch,mode):
    rows=[v for v in get_data(scratch,mode) if v['prep']=='room' and v['n1']]
    ms=col(rows,'mouse')
    z,g=np.unique(ms,return_inverse=True)
    y=(col(rows,'n6')>0).astype(float)
    assert (len(rows),len(z),sum(y))==(224,92,184)
    x,n=design(rows)
    common=extend(rows,x,n,['Kcnb1'])
    both=extend(rows,x,n,['Kcnb1','Acan'])
    noearly=(np.delete(common[0],n-1,axis=1),common[1]-1)
    return g,col(rows,'asset'),y,[noearly,common,both]

def score(g,y,models,counts):
    # Cell frequency weights implement whole-mouse replication, with an equal-mouse final score.
    assert sum(counts)==92
    w=counts[g].astype(float)
    losses=np.zeros(3)
    predicted=np.zeros(3)
    for hold in np.flatnonzero(counts):
        test=g==hold
        train=w*(~test)
        assert not train[test].any()
        for j,(x,n) in enumerate(models):
            yh=fit(x,n,y,train)[test]
            losses[j]+=counts[hold]*np.mean((y[test]-yh)**2)
            predicted[j]+=counts[hold]*np.mean(yh)
    actual=counts@countmean(y,g)/sum(counts)
    return np.r_[losses/sum(counts),predicted/sum(counts),actual]

def trial(scratch,out,lo,hi):
    data=[prepare(scratch,k) for k in ('exon','sum')]
    assert all(np.array_equal(a,b) for a,b in zip(data[0][:3],data[1][:3]))
    assert 0<=lo<hi<=N+1
    dest=out/f'block358_{lo}_{hi}.tsv'
    tmp=dest.with_suffix('.partial')
    with tmp.open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('rep mode without_early kcn bivariate pred0 pred1 pred2 prevalence'.split())
        for i in range(lo,hi):
            w=np.bincount(np.random.default_rng(3580000+i).integers(0,92,92),minlength=92) if i else np.ones(92,int)
            for name,(g,_,y,models) in zip(('exon','sum'),data):
                s=score(g,y,models,w)
                if i==0 and name=='exon':
                    assert np.allclose(s[1:3],[.1022744,.1014911],rtol=0,atol=1.e-7)
                assert np.isfinite(s).all()
                write([i,name,*[format(a,'.11g') for a in s]])
            if i%10==0:f.flush()
    tmp.replace(dest)

def report(q,out):
    d={}
    for file in sorted(q.glob('block358_*.tsv')):
        with file.open() as f:
            for r in csv.DictReader(f,delimiter='\t'):
                k=int(r['rep']),r['mode']
                assert k not in d
                d[k]=np.array([float(v)for v in list(r.values())[2:]])
    assert len(d)==2*(N+1)
    with (out/'bootstrap358.tsv').open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('mode added reps original q025 median q975 positive positive_fraction'.split())
        gains=[]
        for name in ('exon','sum'):
            x=np.stack([d[i,name]for i in range(N+1)])
            for j,label in [(0,'early_count'),(1,'Acan')]:
                z=x[:,j]-x[:,j+1]
                if j==1:gains.append(z)
                write([name,label,N,round(z[0],9),*np.round(np.percentile(z[1:],[2.5,50,97.5]),9),sum(z[1:]>0),np.mean(z[1:]>0)])
        z=np.min(gains,axis=0)
        write(['both_positive','Acan_minimum',N,round(z[0],9),*np.round(np.percentile(z[1:],[2.5,50,97.5]),9),sum(z[1:]>0),np.mean(z[1:]>0)])

if __name__=='__main__':
    a,b=map(Path,sys.argv[1:3])
    if len(sys.argv)==3:report(a,b)
    else:trial(a,b,*map(int,sys.argv[3:5]))
