"""Prespecified perturbations to the repeated calculation after inspection of the first grid.
Fixed demand. All reserves repaid. The two ketone routes are conditional models only.
"""
import numpy as np
from pathlib import Path
from itertools import product
from scipy.optimize import linprog
from dataclasses import replace
from repeat import CASES, periods, save
import time,sys
axes=dict(respiration=(4.,10.),coupling=(.7,1.),sodium=(3.,5.),snat=(0.,1.),
          shunt=(0.,1.),malic=(0.,1.),dic=(.05,1.),exchange=(.05,1.),nitrogen=(1.,3.),
          transfer=(.25,2.),carbon=(1.5,3.))
grid=np.array(list(product(*axes.values())))
scenarios=['mpc_low','mpc_off','pc_low','shared_low']
arms=['base','C7','C8','BHP','BHB','alanine','malate','citrate','AKG','propionate']
policies={
    'standard':arms,'no_stores':arms,'store_surplus':arms,'quarter_entry':arms[1:],
    'fade':['C7','BHP','propionate'],'fade_store':['C7','BHP','propionate'],
    'low_ALT2':['base','alanine','C7','C8'],'no_ALT2':['base','alanine','C7','C8'],
    'restricted_output':arms,'no_shuttle':['base','C7','C8','BHP','BHB','alanine']}
def check(c,fuel,policy):
    if policy=='quarter_entry':c=replace(c,carbon=c.carbon*.25)
    if policy=='low_ALT2':c=replace(c,alanine=.05)
    if policy=='no_ALT2':c=replace(c,alanine=0)
    if policy=='no_shuttle':c=replace(c,transfer=0)
    # "restricted_output" tests an absolute glutamine ceiling below the scheduled active export.
    if policy=='restricted_output':c=replace(c,glncap=1)
    args=periods(c,fuel,.15,.05,True,policy.startswith('fade'),
                 stock=policy!='no_stores',bank=.25 if policy in ('store_surplus','fade_store') else 0)
    if args is None:return False
    cost,U,upper,A,y,b,k=args
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    r=linprog(0*cost,U,upper,A,y,b,method='highs')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<2e-6 and np.max(U@r.x-upper)<2e-6
    return True
def collect(c,tag,policy,path):
    chosen=policies[policy]
    file=path/(tag+'-'+policy+'.npy')
    if file.exists():
        a=np.load(file,allow_pickle=False)
        assert a.shape==(len(grid),len(chosen))
        return a
    a=np.empty((len(grid),len(chosen)),bool)
    for i,coords in enumerate(grid):
        params=replace(c,**dict(zip(axes,coords)))
        for j,fuel in enumerate(chosen):
            a[i,j]=check(params,fuel,policy)
    np.save(file,a,allow_pickle=False)
    print(tag,policy,round(time.monotonic()-start),flush=True)
    return a
def write(rows):
    save('delivery','capacity policy fuel subset total paid8 standard8 gain_vs_standard loss_vs_standard gain_vs_same_policy_base',rows)
if __name__=='__main__':
    cache=Path(sys.argv[1]);cache.mkdir(exist_ok=True)
    rows=[]
    start=time.monotonic()
    for tag in scenarios:
        c=CASES[tag]
        standard=collect(c,tag,'standard',cache)
        for policy,chosen in policies.items():
            a=collect(c,tag,policy,cache)
            base=a[:,0] if chosen[0]=='base' else standard[:,0]
            for j,fuel in enumerate(chosen):
                ok=a[:,j];ref=standard[:,arms.index(fuel)]
                assert not any(base&~ok)
                if policy in ('no_stores','quarter_entry','fade','no_ALT2','low_ALT2','no_shuttle','restricted_output'):
                    assert not any(ok&~ref)
                if policy=='store_surplus':assert not any(ref&~ok)
                for label,mask in [('all',np.ones(len(grid),bool))]+[
                        (ax+'='+str(bound),grid[:,i]==bound)
                        for i,(ax,val) in enumerate(axes.items()) for bound in val]:
                    rows.append([tag,policy,fuel,label,int(mask.sum()),*[int(sum(mask&x))
                        for x in (ok,ref,ok&~ref,ref&~ok,ok&~base)]])
        write(rows)
