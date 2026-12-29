"""Crossed stress corners, not a population. Cache only outside the analysis folder."""
from itertools import product
from collections import defaultdict
from pathlib import Path
import numpy as np
import csv, sys, time
from dataclasses import replace
from network import Case, solve, save, fuels
CASES={
    'intact':Case(),
    'mpc_low':Case(mpc=.25),
    'mpc_off':Case(mpc=0),
    'pc_low':Case(pc=.05),
    'pc_off':Case(pc=0),
    'pc_pcc_low':Case(pc=.05,pcc=.05),
    'mpc_mut_low':Case(mpc=.25,mut=.05),
    'mpc_pc_low':Case(mpc=.25,pc=.05)}
AXES=dict(respiration=(4,10),coupling=(.7,1.),transfer=(.25,2.),nitrogen=(1.35,3.),
          sodium=(3.15,5.),snat=(0.,1.),shunt=(0.,1.),spill=(0.,1.),malic=(0.,1.),
          dic=(.05,1.),exchange=(.05,1.),alanine=(.05,1.),carbon=(1.5,3.))
GOALS=(1.2,1.1,1.3)
GRID=np.array(list(product(*AXES.values())))
ARMS=list(fuels)
def run(cache,label,goal):
    path=cache/(label+'_'+str(goal)+'.npy')
    if path.exists():
        x=np.load(path,allow_pickle=False)
        assert x.shape==(len(GRID),len(fuels))
        return x
    x=np.full((len(GRID),len(fuels)),np.nan)
    for i,coords in enumerate(GRID):
        case=replace(CASES[label],work=0,**dict(zip(AXES,coords)))
        for j,fuel in enumerate(fuels):
            v=solve(case,fuel,'work',goal)
            if v is not None:x[i,j]=v['work']
        if i%2048==2047:print(label,goal,i+1,round(time.monotonic()-start),flush=True)
    np.save(path,x,allow_pickle=False)
    return x
def describe(x,goal,label):
    # A missing solution is an infeasible steady state, never imputed as zero ATP.
    eps=1e-6
    f=np.isfinite(x)
    assert np.all(f[:,1:]|~f[:,0:1])
    assert np.all((x>=x[:,0:1]-eps)|~f[:,0:1])
    for j,fuel in enumerate(ARMS):
        if not j:continue
        for k in ([0,2] if fuel=='C7' else [0]):
            for tag,mask in [('all',np.ones(len(x),bool))]+[
                (name+'='+str(bound),GRID[:,i]==bound)
                for i,(name,limits) in enumerate(AXES.items()) for bound in limits]:
                diff=x[:,j]-x[:,k]
                both=mask&f[:,j]&f[:,k]
                d=diff[both]
                lead=(x[:,j]>=8-eps)&~(x[:,k]>=8-eps)
                trail=(x[:,k]>=8-eps)&~(x[:,j]>=8-eps)
                summary=[int(a.sum()) for a in [mask,mask&f[:,j],mask&f[:,k],both,
                         mask&f[:,j]&~f[:,k],mask&~f[:,j]&f[:,k],d>eps,d< -eps,
                         mask&lead,mask&trail,mask&(x[:,j]>=8-eps),mask&(x[:,k]>=8-eps)]]
                bounds=np.round([d.min(),np.median(d),d.max()],6).tolist() if len(d) else ['NA']*3
                yield [goal,label,fuel,ARMS[k],tag,*summary,*bounds]
if __name__=='__main__':
    cache=Path(sys.argv[1])
    cache.mkdir(exist_ok=True)
    start=time.monotonic()
    rows=[]
    for goal in GOALS:
        for label in CASES:
            x=run(cache,label,goal)
            rows.extend(describe(x,goal,label))
        save('stress_'+str(round(goal*10)),'release case added reference subset corners feasible_added feasible_ref both only_added only_ref more_work less_work crosses8 loses8 meets8_added meets8_ref min_paired median_paired max_paired',rows)
        rows=[]
        print('Finished release',goal,round(time.monotonic()-start),flush=True)
