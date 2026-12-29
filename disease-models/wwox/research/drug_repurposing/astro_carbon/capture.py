"""Alternative captured substrate. All cases retain the matched work target and repay stores."""
import time,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from dataclasses import replace
from network import atoms,save
from repeat import periods,LOAD,CASES,GRID,AXES
from delivery import arms
profiles={'glutamate':(0,3,False),'ten':(.10,3,False),'twenty':(.2,3,False),
          'forty':(.4,3,False),'twoNa':(.2,2,False),'added':(.2,3,True)}
def solve(c,fuel,profile):
    fraction,na,added=profiles[profile]
    cost,U,upper,A,y,b,k=periods(c,fuel,.15,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    m=list(atoms)+['rc','rm','qh','atp','na']+(['scot'] if 'scl' in k else [])+['nadph']
    assert A.shape[0]==4*len(m)
    for i,load in enumerate(LOAD):
        # Fold the mandatory uptake and complete shunt into one boundary reaction.
        j=i*len(k)+k.index('capture')
        scale=1 if added else 0
        delta={'na':na-3*(1-scale),'glu':scale,'km':-1,'succ':1,'rm':1,'atp':-1}
        if 'scot' in m:delta['scot']=-1
        assert sum(atoms[x][0]*v for x,v in delta.items() if x in atoms)==4-(1-scale)*5
        assert sum(atoms[x][1]*v for x,v in delta.items() if x in atoms)==scale
        for met,v in delta.items():A[i*len(m)+m.index(met),j]+=v*fraction
        if added:
            j=i*len(k)+k.index('export')
            b[j]=(b[j][0]+load*fraction,)*2
            assert b[j][0]<=c.glncap
    r=linprog(0*cost,U,upper,A,y,b,method='highs-ds')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<2e-6 and np.max(U@r.x-upper)<2e-6
    v=dict(zip(k,r.x[:4*len(k)].reshape((4,len(k))).sum(axis=0)))
    source=v['entry'] if fuel in ('AKG','citrate','malate') else 0
    assert abs(v['pc']+v['pcc_mut']+source-v['malic']-.4)<2e-6
    return True
def run(cache,case,profile):
    path=cache/(case+'_'+profile+'.npy')
    if path.exists():return np.load(path,allow_pickle=False)
    grid=np.empty((len(GRID),len(arms)),bool)
    for i,x in enumerate(GRID):
        c=replace(CASES[case],**dict(zip(AXES,x)))
        for j,fuel in enumerate(arms):grid[i,j]=solve(c,fuel,profile)
    assert not (grid[:,0,None]&~grid).any()
    np.save(path,grid,allow_pickle=False)
    print(case,profile,round(time.monotonic()-start),flush=True)
    return grid
if __name__=='__main__':
    cache=Path(sys.argv[1]);cache.mkdir(exist_ok=True)
    rows=[]
    start=time.monotonic()
    for case in ['mpc_low','mpc_off','pc_low','shared_low']:
        old=run(cache,case,'glutamate')
        for tag in profiles:
            grid=run(cache,case,tag)
            for label,idx in [('all',np.ones(len(GRID),bool))]+[
                (ax+'='+str(bound),GRID[:,i]==bound)
                for i,(ax,val) in enumerate(AXES.items()) if ax in ('shunt','sodium','snat','respiration')
                for bound in val]:
                for j,fuel in enumerate(arms):
                    a=grid[idx,j];b=old[idx,j];odd=grid[idx,1]
                    rows.append([case,tag,label,fuel,len(a),sum(a),sum(b),sum(a&~b),sum(~a&b),sum(a&~odd),sum(~a&odd)])
        save('capture','capacity mixture subset fuel corners sustainable glutamate_only gain loss only_this_vs_C7 only_C7',rows)
