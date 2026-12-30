"""Empirical magnitude witnesses, conditional on cell weights. No event-level p values."""
from tools_vt import *
import numpy as np
from miniatures import get

def cdf(z,t):
    return np.array([np.searchsorted(np.sort(e),t,side='right')/len(e) for e in z])
def deltas(x,y,fx,fy,r,k):
    t=np.unique(y)
    aa=cdf(x,t/k)
    bb=cdf(y,t)
    a=fx/fx.sum()
    b=fy/fy.sum()
    # extrema at a fixed t from the rearrangement inequality, envelope over t
    lo=np.sort(b)[::-1]@np.sort(bb,axis=0)-(np.sort(a)@np.sort(aa,axis=0))/r
    hi=np.sort(b)@np.sort(bb,axis=0)-(np.sort(a)[::-1]@np.sort(aa,axis=0))/r
    equal=bb.mean(axis=0)-aa.mean(axis=0)/r
    linked=b@bb-(a@aa)/r
    # Delete one cell from one group, recomputing r for the rate proxy.
    omitted=[]
    for arm in (0,1):
        for j in range(len(x)):
            q=fx.copy()
            v=fy.copy()
            (q if arm==0 else v)[j]=0
            s=(v.sum()/np.count_nonzero(v))/(q.sum()/np.count_nonzero(q)) if r!=1 else 1
            z=(v@bb/v.sum()-q@aa/q.sum()/s).max()
            omitted.append(z if z>1e-10 else 0)
    assert np.all(lo<=linked+1e-10) and np.all(hi>=linked-1e-10)
    return [0 if f.max()<1e-10 else f.max() for f in (equal,linked,lo,hi)]+[min(omitted),max(omitted),t[linked.argmax()] if linked.max()>1e-10 else None]

def run(p):
    meta=next(tsv('../vesicle_reacidification/mini_input.tsv'))
    assert sha(p)==meta['sha256']
    rows=[]
    for tab,name,cc,ev in [('Supplementary Fig. 12','I','CDKL','QR'),('Figure 9','E','BCIJ','OP')]:
        xx={i:r for i,r in get(p,tab,20002) if i>=3}
        val=lambda k,n:np.array([float(xx[i][k+str(i)]) for i in range(3,n+3)])
        x,y,fx,fy=[val(k,20) for k in cc]
        a,b=[val(k,20000).reshape(20,1000) for k in ev]
        assert all(np.allclose(u.mean(1),v,atol=1.e-4) for u,v in [(a,x),(b,y)])
        for ratio in [fy.mean()/fx.mean(),1]:
            for k in [.7,.8,.9,.95,1]:
                rows.append([name,ratio,k,*deltas(a,b,fx,fy,ratio,k)])
    write('event_control','channel assumed_fraction assumed_min_gain equal_cells aligned_rate worst_permutation_lower worst_permutation_upper omit_aligned_min omit_aligned_max peak_pA',rows)
if __name__=='__main__':run(Path(sys.argv[1])/'41467_2021_22389_MOESM6_ESM.xlsx')
