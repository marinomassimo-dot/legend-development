"""Audit whether apparent specificity reflects a nearly silent excitatory reference."""
from tools_vt import *
import numpy as np
from itertools import product
from observed import cols
def run(path):
    m={}
    for s in cols:
        for r in tsv(path/f'{s}_32768.tsv'):
            idx=[int(r[k])for k in 'pool gap policy stage clock change'.split()]
            m[(s,float(r['requests_s']),*idx)]=np.array([float(r[k])for k in ['gain','SE','baseline','fusions','fresh']])
    out=[]
    for ri,re,pi,pe,g,p,t,q in product(*[(.1,.3,1.,3.,10.)]*2,*[(8,24,64)]*2,(2,10,30,120),range(4),range(2),range(2)):
        def v(r,k,c):
            return np.array([[m[s,r,k,g,p,h,2*t+c,q] for h in range(3)] for s in cols]).transpose(2,0,1)
        a,b,i,fi,ni=v(ri,pi,1)
        c,d,e,fe,ne=v(re,pe,0)
        A=a-b*3; C=c+d*3
        if A[:,2].min()<.02 or C[:,2].max()>.005:continue
        rel=np.divide(C,e,out=np.full_like(C,np.inf),where=e>0)
        out.append([ri,re,pi,pe,g,p,t,q,A[:,2].min(),C[:,2].max(),C.max(),e.min(),e.max(),e[:,2].min(),e[:,2].max(),fe.min(),fi.min(),ne[:,2].min(),rel.max(),(C*re).max(),(A[:,2]*ri).min()])
    assert len(out)==440
    X=np.array(out)
    guard=[];keep=(X[:,10]<=.005)
    for n,v in [('late',np.ones(len(X),dtype=bool)),('all',keep),('strict',X[:,10]<=0)]:
        for k in (0.,.0001,.001,.01,.05,.1,.2):
            ok=v&(X[:,11]>=k);safe=ok&(X[:,15]>=.98)&(X[:,16]>=.98)
            guard.append([n,k,v.sum(),ok.sum(),safe.sum(),(ok&(X[:,18]<=.05)).sum(),(ok&(X[:,19]<=.005)).sum(),X[v,11].max(),X[v,14].max()])
    write('rate_floor','gate min_baseE n eligible full_fusion relative_5pct Emax005_s highestMin highestLate',guard)
    write('rate_window','I_rate E_rate I_slots E_slots gap reset clock action Imin Elate Emax minBaseE maxBaseE lateBaseE_low lateBaseE_high minFuseE minFuseI minNewE maxRelativeE EperSecond IperSecond',sorted(X[keep].tolist(),key=lambda x:-x[11]))
if __name__=='__main__':run(Path(sys.argv[1]))
