"""Dilution by a second, completely full population not exposed to the refill constraint."""
from tools_vt import *
import numpy as np
from itertools import product
from observed import cols
from scipy.stats import ttest_ind_from_stats
def run(path):
    m={}
    for s in cols:
        for r in tsv(path/f'{s}_32768.tsv'):
            idx=[int(r[k])for k in 'pool gap policy stage clock change'.split()]
            m[(s,float(r['requests_s']),*idx)]=np.array([float(r[k])for k in ['gain','SE','baseline','fusions','fresh']])
    out=[]
    for r,k,g,p,t,q in product((.1,.3,1.,3.,10.),(8,24,64),(2,10,30,120),range(4),range(2),range(2)):
        def v(c):
            return np.array([[m[s,r,k,g,p,h,2*t+c,q] for h in range(3)] for s in cols]).transpose(2,0,1)
        a,b,i,fi,ni=v(1)
        c,d,e,fe,ne=v(0)
        A=a-b*3; C=c+d*3
        if A[:,2].min()<.02:continue
        fraction=max(0,1-.005/C.max())
        B=80*r*fraction
        out.append([r,k,g,p,t,q,A[:,2].min(),C.max(),fraction,B,B/k,min(fe.flatten()),A[:,2].min()*(1-fraction),ne[:,2].max()])
    assert len(out)==225
    write('reserve_cost','rate slots gap reset clock action lateI maxE diverted extraPerTerminal extraPerSlot fusionMin sameDilutionI maxFreshLate',sorted(out,key=lambda v:v[8]))
    res=[]
    x=np.array(out)
    for r in (.1,.3,1.,3.,10.,0.):
        f=x[x[:,0]==r] if r else x
        if not len(f):continue
        res.append([r,len(f),min(f[:,8]),np.median(f[:,8]),np.max(f[:,8]),(f[:,10]<=1).sum(),((f[:,10]<=1)&(f[:,11]>.98)).sum(),(f[:,12]>=.02).sum(),np.median(f[:,10])])
    write('reserve_size','rate n low median high upToOnePool upToOneWithoutLoss sameI medianPoolRatio',res)
    rows=[]
    for rho,eq in product((0,.01,.05,.1),[True,False]):
        sd=lambda e,n,m:e*np.sqrt(n*(1+rho*(n/m-1)))
        t,p=ttest_ind_from_stats(41.2,sd(1.6,74,7),74,37.2,sd(.9,119,4),119,equal_var=eq)
        rows.append([rho,int(eq),t,p])
    write('preferential','illustrative_ICC pooled t tail_two',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
