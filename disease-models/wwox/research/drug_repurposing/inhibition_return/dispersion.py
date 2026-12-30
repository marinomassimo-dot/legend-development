"""Cross-sweep moments of measured fitted amplitudes. Units mV^4. No ratio estimation."""
from pathlib import Path
from itertools import permutations
import math
import numpy as np
import sys
from transfer import read
from synphys import write


def distinct(*columns):
    # Ordered samples, without replacement. dp[mask] is sum over injections into processed rows.
    n=len(columns[0])
    k=len(columns)
    assert n>=k
    dp=[0.]*(1<<k)
    dp[0]=1.
    for row in zip(*columns):
        for mask in range((1<<k)-1,0,-1):
            for j,x in enumerate(row):
                if mask&(1<<j):
                    dp[mask]+=dp[mask^(1<<j)]*x
    return dp[-1]/math.perm(n,k)


def check():
    rng=np.random.default_rng(116)
    for k in (3,4):
        for n in (k,k+2,9):
            c=rng.normal(size=(k,n))
            v=[math.prod(c[j,r] for j,r in enumerate(ii)) for ii in permutations(range(n),k)]
            assert abs(distinct(*c)-np.mean(v))<1e-12
    a=np.array([.12,.14,-.213,.7,.5,.5])
    z=measure(a,a*.61,0*a,0*a,'center')
    assert abs(z[0]-z[1])<1e-12
    assert distinct(np.ones(5),np.ones(5),np.ones(5))==1.


def measure(a,b,x,y,mode):
    if mode=='raw':
        return distinct(b*b,a,a),distinct(a*a,b,b)
    if mode=='center':
        u,v=a-x,b-y
        left=distinct(b*b-y*y,u,u)-2*distinct(v,y,u,u)
        right=distinct(a*a-x*x,v,v)-2*distinct(u,x,v,v)
        return left,right
    assert mode=='second'
    return distinct(b*b-y*y,a,a),distinct(a*a-x*x,b,b)


def one(path,version):
    x,i,g,complete,direct,stable=read(path)
    p=i[:,0].astype(int)
    t=i[:,10].astype(int)
    if version=='paired':
        mask=i[:,7]=='PV-ex'
        times=[250,4000]
    else:
        mask=(i[:,7]=='patch')&(i[:,14]=='50')
        times=[250]
    rows=[]
    for group,gate in [('stable',stable),('complete',complete)]:
        keep=mask&gate
        for minimum in (3,4,5):
            pairs=[k for k in np.unique(p[keep]) if min((keep&(p==k)&(t==u)).sum() for u in times)>=minimum]
            if not pairs:continue
            if (version,group,minimum)==('paired','stable',3):assert len(pairs)==41
            for field,mode in [('response','second'),('response','center'),('response','raw'),('fit','raw'),('noise','raw')]:
                if minimum<4 and mode=='center':continue
                for pos,slots in [('first',[0]),('later',[1,2,3])]:
                    cols=np.array(slots)
                    results={}
                    for gap in times:
                        pairscores=[]
                        for k in pairs:
                            ix=keep&(p==k)&(t==gap)
                            a,b=[g[field][ix][:,cols+h].mean(1) for h in (0,8)]
                            m,n=[g['noise'][ix][:,cols+h].mean(1) for h in (0,8)]
                            left,right=measure(a,b,m,n,mode)
                            pairscores.append([int(i[ix,3][0]),ix.sum(),left,right,left-right])
                        z=np.array(pairscores)
                        assert np.isfinite(z).all()
                        ids=np.unique(z[:,0])
                        v=np.stack([z[z[:,0]==q].mean(0) for q in ids])
                        results[str(gap)]=(v,len(z),int(z[:,1].sum()))
                    if len(times)==2:
                        a,b=results['250'][0],results['4000'][0]
                        assert np.array_equal(a[:,0],b[:,0])
                        results['difference']=(a-b,len(z),sum(val[2] for val in results.values()))
                    for gap,(v,pairs_n,n) in results.items():
                        w=v[:,-1]
                        m=len(v)
                        loo=(w.sum()-w)/(m-1) if m>1 else np.array([np.nan])
                        rows.append([version,group,minimum,field,mode,pos,gap,m,pairs_n,n,*v[:,2:].mean(0),
                                     np.median(w),sum(w>0),loo.min(),loo.max(),np.max(abs(w))])
    return rows

if __name__=='__main__':
    check()
    root=Path(sys.argv[1])
    rows=one(root/'paired.npz','paired')+one(root/'external.npz','patch')
    write('dispersion','sample filter minimum readout correction slot gap_ms prefixes pairs sweeps return_start2 start_return2 diff_mV4 median positive omit_min omit_max max_abs',rows)
