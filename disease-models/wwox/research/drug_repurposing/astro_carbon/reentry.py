"""Can consumption of extracellular glutamine subsidize gross output?"""
from pathlib import Path
from dataclasses import replace
import time,sys
import numpy as np
from scipy.optimize import linprog
from repeat import periods, CASES, save
from delivery import grid, axes, arms
from network import atoms
choices=['base','C7','C8','alanine','malate','BHP']

def minimum(c,fuel,net):
    cost,U,upper,A,y,b,k=periods(c,fuel,.15,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    price=np.r_[0*cost,np.tile([1.,0.],4)]
    A=np.pad(A,((0,0),(0,8)))
    U=np.pad(U,((0,0),(0,8)))
    stride=len(y)//4
    for i in range(4):
        b.extend([(0,.25),(0,None)])
        row=i*stride
        # Original release is fixed. Add the import and, if required, its export
        # at the same interval. Both directions explicitly pay the sodium balance.
        j=len(cost)+i*2
        A[row+list(atoms).index('gln'),j]=1-int(net)
        A[row+len(atoms)+4,j]=1-c.snat*int(net)
        assert A[row+len(atoms)+4,i*len(k)+k.index('pump')]==-1
        assert A[row+list(atoms).index('gln'),i*len(k)+k.index('export')]==-1
        assert c.glncap>=1.15+.25
        for g,v in [('gln',-1),('glu',1),('n',1)]:
            A[row+list(atoms).index(g),j+1]=v
    r=linprog(price,U,upper,A,y,b,method='highs-ds')
    if r.status==2:return np.inf
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<2e-6 and np.max(U@r.x-upper)<2e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape((4,len(k))).sum(axis=0)))
    incoming=m['entry'] if fuel in ('AKG','citrate','malate') else 0
    assert abs(m['pc']+m['pcc_mut']+incoming-m['malic']+r.fun*(1-net)-.4)<2e-6
    return max(0.,r.fun)

def collect(cache,tag,net,original):
    name=cache/f'{tag}_{net}.npy'
    if not name.exists():
        a=np.zeros(original.shape)
        for i,z in enumerate(grid):
            c=replace(CASES[tag],**dict(zip(axes,z)))
            for j,f in enumerate(choices):
                # If already feasible, zero import also attains the nonnegative minimum.
                if not original[i,j]:a[i,j]=minimum(c,f,net)
        np.save(name,a,allow_pickle=False)
    return np.load(name,allow_pickle=False)

if __name__=='__main__':
    cache,original=map(Path,sys.argv[1:]);cache.mkdir(exist_ok=True)
    start=time.monotonic();rows=[]
    for tag in ['pc_low','shared_low','mpc_low','mpc_off']:
        ref=np.load(original/f'{tag}-standard.npy',allow_pickle=False)[:,[arms.index(f) for f in choices]]
        for net in [False,True]:
            a=collect(cache,tag,net,ref)
            assert np.array_equal(a<1e-7,ref)
            for j,f in enumerate(choices):
                x=a[:,j]
                good=np.isfinite(x)
                new=good&~ref[:,j]
                extra=.3-x[new]*(1-net)
                stats=np.round(np.quantile(x[new],[0,.5,1]),7) if any(new) else ['NA']*3
                rows.append([tag,'net' if net else 'gross',f,len(x),sum(ref[:,j]),sum(good),sum(new),
                             sum(extra>1e-6),sum(abs(extra)<=1e-6),sum(extra< -1e-6),*stats])
            save('reentry','setting constraint fuel total no_import feasible added positive zero negative min_used median_used max_used',rows)
            print(tag,net,round(time.monotonic()-start),flush=True)
