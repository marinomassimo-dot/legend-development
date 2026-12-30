"""Public Allen r2.1 slice references. Run split309.py CACHE OUT with the cycle 307 cache.
Leave matched sweep contrasts out. A directed repeat requires the same target to be the exception.
"""
from same307 import bundle,align,assign,linear_sum_assignment,difference,dump,baseline
from itertools import combinations
from pathlib import Path
from collections import defaultdict
import numpy as np
import sys

def matched(q):
    sets=defaultdict(list)
    for (lab,s,d),targets in bundle(q).items():
        for (f,x),(g,y) in combinations(sorted(targets),2):
            z=align(x,y)
            if z is None:continue
            ref=assign(z,'time')
            if ref is None:continue
            (u,tx),(v,ty)=z
            cost=abs(ty[None,:]-tx[:,None])/120
            ok=(cost>0)&(cost<=1.)
            a,b=linear_sum_assignment(np.where(ok,cost,1+len(tx)+len(ty)))
            h=ok[a,b];a=a[h];b=b[h]
            val=np.array([difference(u[a,i],v[b,i])for i in [0,1]])
            np.testing.assert_allclose(val.mean(1),ref[1],rtol=0,atol=1e-12)
            sets[lab].append((s,d,val))
    return sets

def score(a,m):
    return a[...,1] if m=='raw' else np.min(a[...,[1,6,8]],axis=-1)

def compare(x,m,margin):
    n=x.shape[1]; ix=np.array(list(combinations(range(n),n//2)))
    sub=x[:,ix].mean(2)
    other=(x.sum(1)[:,None]-sub*ix.shape[1])/(n-ix.shape[1])
    # Recompute identically for each complement, including ties and zeroes.
    rest=np.array([np.delete(np.arange(n),r)for r in ix])
    np.testing.assert_allclose(other,x[:,rest].mean(2),atol=1e-12)
    def signed(z):
        f=(score(z,m)>margin).astype(int)
        return f[0]-f[1]
    left=signed(sub);right=signed(x[:,rest].mean(2))
    disc=left!=0
    return np.array([disc.mean(),(left*right==1).mean(),(left*right==-1).mean(),(disc&(right==0)).mean(),
                     (left*right).mean(),float(signed(x.mean(1))!=0)])

def run(q,out):
    sets=matched(q)
    v=sets['pvalb_E']
    baseline('time pairs',sum(x.shape[1] for s,d,x in v),44,axes=[('dyad',len(v))],
        reference_axes=[('dyad',10)],settings='pvalb_E',reference_settings='pvalb_E',atol=0.)
    rows=[]
    for lab,r in sorted(sets.items()):
        for recipe in ('raw','all'):
            for margin in (0.,.05):
                for floor in (2,4,6):
                    a=[(s,d,x)for s,d,x in r if x.shape[1]>=floor]
                    if not a:continue
                    p=np.array([compare(x,recipe,margin)for s,d,x in a])
                    f,t,b,z,c,alln=p.mean(0)
                    assert np.isclose(t+b+z,f)
                    if lab=='pvalb_E'and not margin and floor==2:
                        assert p[:,5].sum()==(2 if recipe=='raw'else 7)
                    rows.append([lab,recipe,margin,floor,len(a),len(set((s,d)for s,d,x in a)),len(set(s for s,d,x in a)),
                                 sum(x.shape[1]for s,d,x in a),alln,f,t,b,z,c,t/f if f else np.nan,b/f if f else np.nan])
    dump(out/'split309.tsv','path criterion margin_mV min_sweeps dyads drivers slices pairs all_mixed split_mixed same opposite no_repeat signed_repeat conditional_same conditional_opposite',rows)

if __name__=='__main__':run(*map(Path,sys.argv[1:]))
