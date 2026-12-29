"""Finite stock versus sustainable support under two matched bouts. See model.md."""
from dataclasses import replace
from itertools import product
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import block_diag
from network import Case, matrix, atoms, fuels, save
import time,sys
# The active vs quieter schedule is imposed, never inferred from expression.
LOAD=(1,.25,1,.25)
STORES=('gln','atp','na')
def periods(c,fuel,increment,gsh,redox,fade,stock=True,bank=0):
    sysmat=[];rhs=[];ubs=[];upper=[];allbounds=[]
    for i,load in enumerate(LOAD):
        on=(i%2==0)
        period=replace(c,mut=min(c.mut,.025) if fade and i>=2 else c.mut)
        k,M,b,R=matrix(period,fuel)
        m=list(atoms)+['rc','rm','qh','atp','na']
        if 'scl' in k:m.append('scot')
        # Oxidative PPP with full recycling. One glucose plus ATP -> 6 CO2 + 12 NADPH.
        # Unused cytosolic IDH NADPH can be dissipated, never counted again as mitochondrial energy.
        M=np.pad(M,((0,1),(0,2)))
        k+=['ppp','oxidant'];m+=['nadph']
        b+=[(0,None),(0,None)]
        M[m.index('nadph'),k.index('cyt_idh')]=1
        for met,value in [('glc',-1),('co2',6),('nadph',12),('atp',-1)]:
            M[m.index(met),k.index('ppp')]=value
        M[m.index('nadph'),k.index('oxidant')]=-1
        b[k.index('capture')]=(load,load)
        output=load+(increment if on else 0)
        if output>c.glncap:return
        b[k.index('export')]=(output,output)
        b[k.index('work')]=(0 if on else 2,None)
        y=np.zeros(len(m))
        if on:
            y[m.index('glu')]=gsh
            y[m.index('atp')]=2*gsh
        y[m.index('nadph')]=(.25 if on else .05) if redox else 0
        sysmat.append(M);rhs.extend(y);allbounds.extend(b)
        ubs.append(np.pad(R,(0,2))[None,:]);upper.append(c.respiration)
    n=len(k);p=len(m);T=len(LOAD)
    A=np.pad(block_diag(*sysmat),((0,0),(0,3*T+1)))
    U=np.pad(block_diag(*ubs),((0,T//2),(0,3*T+1)))
    for i in range(T):
        # d is depletion of the initial store for glutamine and ATP, and excess sodium for Na.
        # Balance at i is production + d(i)-d(i-1) = demand for the two stores.
        for j,s in enumerate(STORES):
            row=p*i+m.index(s)
            col=n*T+3*i+j
            sign=-1 if s=='na' else 1
            A[row,col]=sign
            if i:A[row,col-3]=-sign
            allbounds.append((-bank if j==0 else 0,(.25,1,.5)[j] if stock else 0))
        if i%2==0:
            U[T+i//2,i*n+k.index('work')]=-1
            U[T+i//2,-1]=1
            upper.append(0)
    allbounds.append((0,None))
    cost=np.zeros(len(allbounds));cost[-1]=-1
    return cost,U,upper,A,np.array(rhs),allbounds,k

def supports(c,fuel,increment=.15,gsh=.05,redox=True,fade=False,stock=True):
    args=periods(c,fuel,increment,gsh,redox,fade,stock)
    if args is None:return (np.nan,np.nan)
    cost,U,upper,A,y,b,k=args
    scores=[]
    for full in [False,True]:
        if full:
            b[-4:-1]=[(0,0)]*3
        r=linprog(cost,U,upper,A,y,b,method='highs')
        if r.status==2:
            if not full:return np.nan,np.nan
            scores.append(np.nan)
            break
        if not r.success:raise RuntimeError(r.message)
        assert np.max(abs(A@r.x-y))<2e-6 and np.max(U@r.x-upper)<2e-6
        # New five-carbon skeletons must leave as glutamine, drain or glutathione, net of stores.
        v=np.reshape(r.x[:4*len(k)],(4,len(k)))
        total=dict(zip(k,v.sum(axis=0)))
        supply=total['pc']+total['pcc_mut']-total['malic']
        if fuel in ('AKG','citrate','malate'):supply+=total['entry']
        assert abs(supply+r.x[-4]-2*(increment+gsh)-4*c.residual)<2e-6
        scores.append(-r.fun)
    assert np.isnan(scores[1]) or scores[0]+1e-6>=scores[1]
    return tuple(scores)

# Each perturbation sets a cap, not a required usage.
CASES={'intact':Case(mut=.25),'mpc_low':Case(mpc=.25,mut=.25),'mpc_off':Case(mpc=0,mut=.25),
       'pc_low':Case(pc=.05,mut=.25),'pc_off':Case(pc=0,mut=.25),
       'shared_low':Case(pc=.05,pcc=.025,mut=.25)}
ARMS=tuple(fuels)
AXES=dict(respiration=(4.,10.),coupling=(.7,1.),sodium=(3.,5.),snat=(0.,1.),
          shunt=(0.,1.),malic=(0.,1.),dic=(.05,1.),exchange=(.05,1.),nitrogen=(1.,3.),
          transfer=(.25,2.),carbon=(1.5,3.))
GRID=np.array(list(product(*AXES.values())))
DEMAND={'extra':(.15,.05,True),'pure_cycle':(0.,0.,False),
        'extra_no_thiol':(.15,0.,False),'cycle_thiol':(0.,.05,True)}
def simulate(cache,scenario,mode):
    c=CASES[scenario]
    path=cache/(scenario+'_'+mode+'.npy')
    shape=(len(GRID),len(ARMS)+2,2)
    if path.exists():
        a=np.load(path,allow_pickle=False)
        assert a.shape==shape
        return a
    a=np.full(shape,np.nan)
    for i,caps in enumerate(GRID):
        case=replace(c,**dict(zip(AXES,caps)))
        for j,fuel in enumerate(ARMS+('C7','propionate')):
            a[i,j]=supports(case,fuel,*DEMAND[mode],fade=j>=len(ARMS))
        if i%256==255:print(mode,scenario,i+1,round(time.monotonic()-start),flush=True)
    np.save(path,a,allow_pickle=False)
    return a
def describe(a,scenario,mode):
    names=ARMS+('C7_fade','propionate_fade')
    eps=1e-6
    f=np.isfinite(a)
    for j,fuel in enumerate(names):
        assert np.all(f[:,j]|~f[:,0])
        assert np.all((a[:,j]>=a[:,0]-eps)|~f[:,0])
        assert np.all(f[:,j,0]|~f[:,j,1])
        comparators=[0]
        if fuel in ('C7','C7_fade'):comparators+=[2]
        if fuel.endswith('_fade'):comparators+=[names.index(fuel.split('_')[0])]
        for comp in comparators:
            for tag,mask in [('all',np.ones(len(a),bool))]+[
                (ax+'='+str(bound),GRID[:,i]==bound)
                for i,(ax,val) in enumerate(AXES.items()) for bound in val]:
                values=[int(mask.sum())]
                for h in [0,1]:
                    x=a[:,j,h];y=a[:,comp,h]
                    ok=np.isfinite(x);ref=np.isfinite(y)
                    lead=(x>=8-eps)&~(y>=8-eps)
                    trail=~(x>=8-eps)&(y>=8-eps)
                    for e in [ok,ref,ok&~ref,ref&~ok,x>y+eps,x<y-eps,x>=8-eps,lead,trail]:
                        values.append(int((mask&e).sum()))
                values.append(int((mask&(a[:,j,0]>=8-eps)&~(a[:,j,1]>=8-eps)).sum()))
                yield [mode,scenario,fuel,names[comp],tag,*values]
if __name__=='__main__':
    cache=Path(sys.argv[1])
    cache.mkdir(exist_ok=True)
    start=time.monotonic()
    fields='feasible reference new lost greater less meets8 gain8 lose8'.split()
    cols='demand capacity fuel vs subset corners '+' '.join(label+'_'+fld for label in ('draw','paid') for fld in fields)+' unpaid8'
    for mode in (sys.argv[2:] or DEMAND):
        rows=[]
        for scenario in CASES:
            a=simulate(cache,scenario,mode)
            rows.extend(describe(a,scenario,mode))
        save('repeat_'+mode,cols,rows)
