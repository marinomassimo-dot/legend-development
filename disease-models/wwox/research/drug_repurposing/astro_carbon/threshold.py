"""Smallest sustainable common activity cap, or delivered carbon ceiling. Post hoc."""
import sys,time
from pathlib import Path
from dataclasses import replace
import numpy as np
from scipy.optimize import linprog
from repeat import CASES, GRID, AXES, periods, save
from network import atoms,fuels
from delivery import arms
modes={
    'mut':(['pc_off','pc_low','mpc_low','mpc_off'],['C7','BHP','propionate']),
    'both':(['intact','mpc_low'],arms),
    'carbon':(['mpc_low','mpc_off','pc_low','shared_low'],arms[1:])
}
scans=[(j/100,0.) for j in [0,5,10,15,20,25,30]]+[(.15,.25)]
def minimum(c,fuel,goal,bank,mode,alg='highs-ipm'):
    cost,U,upper,A,y,b,k=periods(c,fuel,goal,.05,True,False,True,bank)
    # Pin work directly in each active interval, re-use the old objective variable as cap.
    b[-4:-1]=[(0,0)]*3
    for i in [0,2]:b[i*len(k)+k.index('work')]=(8,None)
    if mode=='mut':terms=dict(pcc_mut=1.)
    elif mode=='both':terms=dict(pc=c.pc,pcc_mut=c.pcc)
    elif mode=='carbon':terms=dict(entry=1./atoms[fuels.get(fuel,fuel)][0])
    else:raise ValueError(mode)
    lim=np.zeros((4*len(terms),len(b)))
    for i in range(4):
        for j,(variable,factor) in enumerate(terms.items()):
            lim[i*len(terms)+j,i*len(k)+k.index(variable)]=1
            lim[i*len(terms)+j,-1]=-factor
    U=np.concatenate([U[:4],lim])
    upper=upper[:4]+[0]*len(lim)
    r=linprog(-cost,U,upper,A,y,b,method=alg)
    if r.status not in (0,2):
        print('retry',mode,goal,bank,fuel,c,r.message,flush=True)
        a,both=[linprog(-cost,U,upper,A,y,b,method='highs-ds',options={'presolve':v}) for v in (False,True)]
        if a.status!=both.status or (a.success and abs(a.fun-both.fun)>1e-6):
            raise ArithmeticError('Unresolved solver disagreement')
        r=a
    if r.status==2:return np.nan
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<2e-6 and np.max(U@r.x-upper)<2e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape((4,len(k))).sum(axis=0)))
    incoming=m['entry'] if fuel in ('AKG','citrate','malate') else 0
    assert abs(m['pc']+m['pcc_mut']+incoming-m['malic']-2*(goal+.05))<2e-6
    if mode=='mut':assert 4*(c.pc+r.fun)+1e-6>=2*(goal+.05)
    if mode=='both' and not incoming:assert 4*(c.pc+c.pcc)*r.fun+1e-6>=2*(goal+.05)
    return max(0.,r.fun)
def collect(cache,mode,scenario,goal,bank,choices):
    path=cache/f'{mode}_{scenario}_{goal}_{bank}.npy'
    if path.exists():
        a=np.load(path,allow_pickle=False)
        assert a.shape==(len(GRID),len(choices))
        return a
    a=np.empty((len(GRID),len(choices)))
    for i,coords in enumerate(GRID):
        case=replace(CASES[scenario],**dict(zip(AXES,coords)))
        for j,fuel in enumerate(choices):
            a[i,j]=minimum(case,fuel,goal,bank,mode)
    np.save(path,a,allow_pickle=False)
    print(mode,scenario,goal,bank,round(time.monotonic()-start),flush=True)
    return a
def describe(a,meta,choices):
    for j,fuel in enumerate(choices):
        x=a[:,j];allok=np.isfinite(x)
        masks=[('all',np.ones(len(x),bool))]+[
            (n+'='+str(bound),GRID[:,i]==bound) for i,(n,val) in enumerate(AXES.items())
            if n in ('sodium','snat','shunt','respiration') for bound in val]
        for tag,mask in masks:
            v=x[allok&mask]
            stats=[round(float(t),7) for t in np.quantile(v,[0,.25,.5,.75,1])] if len(v) else ['NA']*5
            yield [*meta,fuel,tag,int(mask.sum()),len(v),int(sum(v<=1e-6)),*stats]
def paired(a,meta,choices):
    for j,fuel in enumerate(choices):
        for h,other in enumerate(choices[:j]):
            x=a[:,j];y=a[:,h];ok=np.isfinite(x);ref=np.isfinite(y)
            yield [*meta,fuel,other,len(x),sum(ok&ref),sum(ok&~ref),sum(~ok&ref),
                   sum(x<y-1e-6),sum(x>y+1e-6),sum(abs(x-y)<=1e-6)]
if __name__=='__main__':
    cache=Path(sys.argv[1]);cache.mkdir(exist_ok=True)
    start=time.monotonic()
    for mode in (sys.argv[2:] or modes):
        scenarios,choices=modes[mode]
        rows=[];pairs=[]
        for goal,bank in sorted(scans,key=lambda t:t[0]!=.15):
            for scenario in scenarios:
                a=collect(cache,mode,scenario,goal,bank,choices)
                meta=[mode,scenario,goal,bank]
                rows.extend(describe(a,meta,choices))
                pairs.extend(paired(a,meta,choices))
            prefix='limit capacity extra bank '
            save('threshold_'+mode,prefix+'fuel subset corners feasible zero minimum q1 median q3 maximum',rows)
            save('pairs_'+mode,prefix+'fuel other corners both only_fuel only_other lower higher equal',pairs)
