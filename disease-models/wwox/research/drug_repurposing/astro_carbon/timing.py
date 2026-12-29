"""Sensitivity to WHEN new glutamine is required, at fixed paired work and carbon limits."""
import sys,time
from pathlib import Path
import numpy as np
from dataclasses import replace
from scipy.optimize import linprog
from repeat import periods, GRID, AXES, CASES, save
from delivery import arms
arms4=['base','C7','C8','alanine','malate']
def split(withdrawal,slope):
    # One active + one quieter period. GSH is always paid during the active period.
    delta=.75*slope
    a,b=(withdrawal+delta)/2,(withdrawal-delta)/2
    assert a>=.05 and b>=0
    return (a-.05,b)
def burden(f):return (1.25*f-.05)/(1-f)+.05
profiles={'pulse':(.15,0),'shift':split(.2,.005/.067),'flat':split(.2,0),
          'lower':split(burden(.12),.005/.067),'upper':split(burden(.14),.005/.067),
          'cycle_only':(0,0),'pulse_no_stock':(.15,0),'shift_no_stock':split(.2,.005/.067)}
def supported(c,fuel,label):
    extra,quiet=profiles[label]
    cost,U,upper,A,y,b,k=periods(c,fuel,extra,.05,True,False,stock='no_stock' not in label)
    for i in [1,3]:b[i*len(k)+k.index('export')]=(.25+quiet,)*2
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    q=linprog(0*cost,U,upper,A,y,b,method='highs-ds')
    if q.status==2:return False
    if not q.success:raise RuntimeError(q.message)
    assert np.max(abs(A@q.x-y))<2e-6 and np.max(U@q.x-upper)<2e-6
    v=dict(zip(k,q.x[:4*len(k)].reshape((4,len(k))).sum(axis=0)))
    source=v['entry'] if fuel=='malate' else 0
    assert abs(v['pc']+v['pcc_mut']+source-v['malic']-2*(extra+quiet+.05))<2e-6
    return True
def run(folder,case,tag):
    path=folder/(case+'_'+tag+'.npy')
    if path.exists():return np.load(path,allow_pickle=False)
    grid=np.empty((len(GRID),len(arms4)),bool)
    for i,coords in enumerate(GRID):
        c=replace(CASES[case],**dict(zip(AXES,coords)))
        for j,f in enumerate(arms4):grid[i,j]=supported(c,f,tag)
    assert not (grid[:,0,None]&~grid).any()
    np.save(path,grid,allow_pickle=False)
    print(case,tag,round(time.monotonic()-start),flush=True)
    return grid
if __name__=='__main__':
    cache,orig,rep=map(Path,sys.argv[1:4]);cache.mkdir(exist_ok=True)
    rows=[]
    start=time.monotonic()
    for case in ['pc_low','mpc_low','mpc_off','shared_low']:
        base=run(cache,case,'pulse')
        for tag,(a,b) in profiles.items():
            m=run(cache,case,tag)
            if tag in ('pulse','pulse_no_stock'):
                policy='standard' if tag=='pulse' else 'no_stores'
                assert np.array_equal(m,np.load(orig/(case+'-'+policy+'.npy'))[:,[arms.index(g) for g in arms4]])
            if tag=='cycle_only':assert np.array_equal(m,np.load(rep/(case+'_cycle_thiol.npy'))[:,:5,1]>=8-1e-6)
            for i,f in enumerate(arms4):
                x=m[:,i];y=base[:,i]
                rows.append([case,tag,*[round(t,7) for t in (a,b,(a+b+.05)/(1.25+a+b))],f,len(x),
                             sum(x),sum(x&~y),sum(~x&y),sum(x&~m[:,1]),sum(x&~m[:,2]),sum(x&~m[:,0])])
            save('timing','condition profile extra_active extra_quiet net_over_output fuel n meets8 gain_vs_pulse loss_vs_pulse only_vs_C7 only_vs_C8 only_vs_background',rows)
