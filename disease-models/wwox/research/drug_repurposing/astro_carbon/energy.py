"""Matrix net ATP production equals outward delivery when matrix stocks cannot drift."""
from pathlib import Path
from dataclasses import replace
import time,sys
import numpy as np
from scipy.optimize import linprog
from repeat import periods, CASES, save
from delivery import grid, axes, arms, scenarios

selected=['base','C7','C8','BHP','alanine','malate','citrate','AKG']
protocols={'out':selected,'activation_outside':['C7','C8'],'matrix_use':selected,'etf':['C7','C8']}
def bound(c,fuel,mode):
    cost,U,upper,A,y,b,k=periods(c,fuel,.15,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    for i in [0,2]:b[i*len(k)+k.index('work')]=(8,None)
    # Reuse the envelope variable as the smallest required capacity across intervals.
    # In each interval total ATP balance is unchanged except for optional matrix maintenance.
    spare=.5 if mode=='matrix_use' else 0
    lim=np.zeros((8,len(b)))
    right=[]
    for i in range(4):
        row,=np.flatnonzero(A[:,i*len(k)+k.index('work')])
        offset=i*len(k)
        assert A[row,offset+k.index('work')]==-1 and A[row,offset+k.index('pc')]==-1
        y[row]+=spare
        terms=['pc','pcc_mut','nadh','quinol','succ_to_mal','ketolysis']
        if mode!='activation_outside':terms+=['c7ox','c8ox']
        for target in terms:
            if target in k:
                j=offset+k.index(target)
                lim[i,j]=A[row,j]
        lim[i+4]=-lim[i]
        # No net ATP import to matrix. For ETF minimize its capacity instead.
        if mode=='etf':
            lim[i]=0
            lim[i,offset+k.index('c7ox')]=2
            lim[i,offset+k.index('c8ox')]=3
        lim[i,-1]=-1
        right.append(spare)
    U=np.concatenate([U[:4],lim])
    upper=upper[:4]+right+[-spare]*4
    q=linprog(-cost,U,upper,A,y,b,method='highs-ds')
    if q.status==2:return np.inf
    if not q.success:raise RuntimeError(q.message)
    assert np.max(abs(A@q.x-y))<2e-6 and np.max(U@q.x-upper)<2e-6
    m=dict(zip(k,q.x[:4*len(k)].reshape((4,len(k))).sum(axis=0)))
    incoming=m['entry'] if fuel in ('AKG','citrate','malate') else 0
    assert abs(m['pc']+m['pcc_mut']+incoming-m['malic']-.4)<2e-6
    return max(0.,q.fun)

def collect(cache,tag,mode,cols):
    path=cache/f'{tag}_{mode}.npy'
    if not path.exists():
        a=np.array([[bound(replace(CASES[tag],**dict(zip(axes,z))),f,mode) for f in cols] for z in grid])
        np.save(path,a,allow_pickle=False)
    return np.load(path,allow_pickle=False)
def tabulate(tag,mode,cols,a,orig,ref):
    thresholds=[0,.05,.1,.2,.3,.4,.5,.75,1.] if mode=='etf' else [4.,5.,6.,7.,7.5,8.,8.5,9.,10.]
    for j,fuel in enumerate(cols):
        x=a[:,j]
        old=orig[:,arms.index(fuel)]
        valid=np.isfinite(x)
        if mode!='matrix_use':assert not any(valid&~old)
        if mode=='etf':assert np.array_equal(valid,np.isfinite(ref[:,selected.index(fuel)]))
        stats=[round(float(t),7) for t in np.quantile(x[valid],[0,.25,.5,.75,1])] if any(valid) else ['NA']*5
        for cap in thresholds:
            ok=x<=cap+1e-7
            h=a[:,cols.index('C7')]<=cap+1e-7
            yield [tag,mode,fuel,len(x),sum(old),sum(valid),sum(valid&~old),sum(~valid&old),*stats,
                   cap,sum(ok),sum(ok&~h),sum(h&~ok)]
if __name__=='__main__':
    cache,original=map(Path,sys.argv[1:]);cache.mkdir(exist_ok=True)
    start=time.monotonic();rows=[]
    for tag in ['pc_low','mpc_low','mpc_off','shared_low']:
        orig=np.load(original/f'{tag}-standard.npy',allow_pickle=False)
        for mode,cols in protocols.items():
            a=collect(cache,tag,mode,cols)
            if mode=='out':ref=a
            rows.extend(tabulate(tag,mode,cols,a,orig,ref))
            save('energy','setting check fuel total pooled feasible gain loss minimum q1 median q3 maximum cap meets only_this only_C7',rows)
            print(tag,mode,round(time.monotonic()-start),flush=True)
