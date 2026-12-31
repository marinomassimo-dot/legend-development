"""Cross only the workload and reserve. Hold gap, absolute time, reset, change and series fixed."""
from tools_vt import *
from observed import cols
import numpy as np
from itertools import product
from collections import defaultdict
def run(path):
    m={}
    for s in cols:
        for r in tsv(path/f'{s}_32768.tsv'):
            idx=[int(r[k])for k in 'pool gap policy stage clock change'.split()]
            m[(s,float(r['requests_s']),*idx)]=np.array([float(r[k])for k in ['gain','SE','baseline','fusions','fresh']])
    def groups(rate,pool):
        a,b=rate; i,j=pool
        return ('same' if a==b else 'I_faster' if a>b else 'E_faster',
                'same' if i==j else 'I_larger' if i>j else 'E_larger')
    rates=(.1,.3,1.,3.,10.)
    pool=(8,24,64)
    hist=defaultdict(list); examples=[];cases=[]
    for ri,re,pi,pe,g,p,t,q in product(rates,rates,pool,pool,(2,10,30,120),range(4),range(2),range(2)):
        def v(r,k,c):
            return np.array([[m[s,r,k,g,p,h,2*t+c,q] for h in range(3)] for s in cols]).transpose(2,0,1)
        a,b,i,fi,ni=v(ri,pi,1)
        c,d,e,fe,ne=v(re,pe,0)
        A=a-b*3;C=c+d*3
        good=A[:,2]>=.02
        last=good&(C[:,2]<=.005)
        entire=good&(C.max(axis=1)<=.005)
        repeat=entire&(A[:,1]>=.02)
        intact=entire&(fi.min(axis=1)>.98)&(fe.min(axis=1)>.98)
        literal=good&(C.max(axis=1)<=0)
        demand=good&(C[:,2]*re<=.005*ri)
        k=(*groups((ri,re),(pi,pe)),t,q)
        hist[k].append([good.sum(),last.sum(),entire.sum(),repeat.sum(),intact.sum(),literal.sum(),demand.sum(),last.all(),entire.all(),repeat.all(),intact.all(),literal.all()])
        if last.all():
            examples.append([ri,re,pi,pe,g,p,t,q,A[:,2].min(),C[:,2].max(),C.max(),A[:,1].min(),i[:,2].mean(),e[:,2].mean(),fi[:,2].mean(),fe[:,2].mean(),ni[:,2].mean(),ne[:,2].mean(),int(entire.all()),int(repeat.all()),int(intact.all())])
        cases.append([ri,re,pi,pe,g,p,t,q,A[:,2].min(),C[:,2].max(),C.max(),int(entire.all()),int(literal.all())])
    rows=[[ *k,len(z),*np.sum(z,axis=0)] for k,z in sorted(hist.items())]
    write('rate_match','rate reserve clock action settings I_arms late_arms allE_arms repeat_arms intact_arms literal_arms per_time_arms late allE repeated intact literal',rows)
    summary=[]
    for key in ('all','equalPool','sameRate','fasterI','same','sparseE','nonSparseE','broadE','fasterE'):
        u=np.array([v for v in cases if dict(all=True,equalPool=v[2]==v[3],sameRate=v[0]==v[1],fasterI=v[0]>v[1],same=v[0]==v[1] and v[2]==v[3],sparseE=v[1]<1,nonSparseE=v[1]>=1,broadE=v[3]>v[2],fasterE=v[0]<v[1])[key]])
        m=u[:,8]>=.02
        l=u[:,9]<=.005
        summary.append([key,len(u),m.sum(),(m&l).sum(),int(u[:,11].sum()),int(u[:,12].sum()),u[m,9].min()if m.any()else None,u[m,10].min()if m.any()else None])
    write('rate_bound','family n I_only I_and_E_late I_and_E_all no_E_increase minLateE minMaxE',summary)
    write('rate_examples','I_rate E_rate I_slots E_slots gap reset clock action Imin Emax worstE earlyI meanBaseI meanBaseE fuseI fuseE firstUseI firstUseE allE repeated intact',sorted(examples,key=lambda r:(-r[-1],-r[-2],r[10]))[:100])
if __name__=='__main__':run(Path(sys.argv[1]))
