"""Common-support decomposition and conditional hypergeometric tails for rare detections."""
from astro_control import mods,gate
from tools_vt import *
import numpy as np
from collections import defaultdict, Counter
from itertools import combinations
from scipy.stats import hypergeom
def run(path):
    f=np.load(path)
    z,d,nm,arm,span=[f[i]for i in ('z','d','names','arm','span')]
    c=Counter(nm); nm=list(nm)
    idx=lambda s:[nm.index(g) for g in s.split()if c[g]==1]
    result=[];records=[]
    i,j=idx('PPARA ATP6V0E')
    exclude=set(idx(' '.join(mods.values())))|{i,j}
    for b,w in gate(z,d,nm,arm):
        if b[0]!='astro':continue
        use=np.flatnonzero(w.sum(1)>0)
        dep=np.searchsorted(np.quantile(d[use],np.arange(1,6)/6),d)
        means=(z[:,use]>0)@w[use]
        valid=np.array([k for k,t in enumerate(nm) if k not in exclude and c[t]==1 and min(means[k])>0 and span[k]>0])
        F=np.column_stack([means,span])
        near=valid[np.argsort((np.log(F[valid]/F[j])**2).sum(1),kind='stable')[:200]]
        for k in range(5):
            for subset in combinations(mods['home'].split(),k):
                strata=defaultdict(lambda:[[],[]])
                for s in use:
                    strata[dep[s],tuple(z[idx(' '.join(subset)),s]>0)][arm[s]].append(s)
                common=[p for p in strata.values()if all(p)]
                weight=np.zeros_like(w)
                for p in common:
                    for a,items in enumerate(p):weight[items,a]=min(map(len,p))/len(items)
                keep=weight.sum(1)>0
                total=weight.sum(0)[0];weight/=total
                h=w*keep[:,None];h/=h.sum(0)
                cpm=z[i]/d*1e6
                def rate(u):
                    y=cpm@u
                    return y[1]/y[0]
                result.append([b[1],'+'.join(subset)or 'depth',*(weight>0).sum(0),total,rate(w),rate(h),rate(weight)])
                if k not in (0,4):continue
                for a in range(2):
                    def tail(l):
                        pmf=np.ones(1);actual=0;mu=0
                        for q in common:
                            loc=q[a]
                            r=z[i,loc]>0;t=z[l,loc]>0
                            actual+=int((r&t).sum())
                            if r.any() and t.any():
                                mu+=r.sum()*t.sum()/len(r)
                                pmf=np.convolve(pmf,hypergeom.pmf(np.arange(min(r.sum(),t.sum())+1),len(r),r.sum(),t.sum()))
                        assert abs(pmf.sum()-1)<1e-8
                        return actual,mu,pmf[actual:].sum()
                    target=tail(j)
                    vals=[tail(t)[2]for t in near]
                    records.append([b[1],k,a,(weight[:,a]>0).sum(),*target,len(vals),sum(s<=target[-1] for s in vals)])
    write('glial_decomp','depth add ctrl loss mass initial restricted weighted',result)
    write('glial_tails','depth markers arm nuclei observed expected upperTail features atLeastAsExtreme',records)
if __name__=='__main__':run(Path(sys.argv[1]))
