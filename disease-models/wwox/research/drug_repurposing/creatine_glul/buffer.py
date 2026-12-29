"""Glial work with a distinct PCr compartment and an explicit recharge constraint."""
from pathlib import Path
import numpy as np,csv,sys
from dataclasses import replace
from scipy.optimize import linprog
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
from repeat import CASES,periods,GRID,AXES,atoms

def setup(c):
    obj,U,v,A,y,b,k=periods(c,'base',.15,.05,True,False)
    p=len(y)//4
    atp=len(atoms)+3
    # Positive B_i represents cumulative PCr drawn at the end of interval i.
    # ATP from CK = B_i - B_(i-1). No external phosphate credit after refill.
    A=np.pad(A,((0,0),(0,4)))
    U=np.pad(U,((0,0),(0,4)))
    obj=np.r_[obj,np.zeros(4)]
    for i in range(4):
        A[p*i+atp,-4+i]=1
        if i:A[p*i+atp,-5+i]=-1
    # Preserve the original ATP, glutamine, and sodium stores and repay each cycle.
    b[-10:-7]=[(0,0)]*3
    b[-4:-1]=[(0,0)]*3
    return obj,U,v,A,y,b,k

def work(args,stock=0,mode='repay'):
    obj,U,v,A,y,orig,k=args
    b=orig.copy()
    # A complete recharge after each burst implies identical upper bounds from
    # PCr pool, discharge capacity and refill rate per quiet interval.
    b+=[(0,stock if i%2==0 or mode=='borrow' else 0) for i in range(4)]
    if mode=='flat':
        # Replace variable peak and quiet work by the same level. Other loads unchanged.
        U=np.vstack([U,np.zeros((2,len(obj)))]);v=np.r_[v,0.,0.]
        for j,i in enumerate((1,3)):
            q=len(k)*i+k.index('work')
            b[q]=(0,None)
            U[6+j,q]=-1
            U[6+j,-5]=1
    if mode=='delayed':
        # Same total glutamine delivered by end of cycle, cap each period at 1.05.
        for i in range(4):
            q=len(k)*i+k.index('export')
            g=1.05 if i%2==0 else .35
            b[q]=(g,g)
    if mode=='pump':
        # Remove Na debt allowance. No glial work reduction.
        b[-4-13+2]=(0,0)
        b[-4-13+8]=(0,0)
    r=linprog(obj,U,v,A,y,b,method='highs-ds')
    if r.status==2:return -1.
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape(4,-1).sum(axis=0)))
    assert abs(m['export']-2.8)<1e-6 and abs(m['capture']-2.5)<1e-6
    assert abs(m['pc']-m['malic']-.4)<1e-6
    if mode!='borrow':assert r.x[-1]==0
    return -r.fun
choices=dict(no=(0,'repay'),quarter=(.25,'repay'),half=(.5,'repay'),one=(1,'repay'),two=(2,'repay'),borrow=(1,'borrow'),flat0=(0,'flat'),flat1=(1,'flat'),delay0=(0,'delayed'),delay1=(1,'delayed'),pump0=(0,'pump'),pump1=(1,'pump'))
def run(tag):
    assert (GRID[::2,:-1]==GRID[1::2,:-1]).all()
    with (P/(tag+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow([*list(AXES)[:-1],*choices])
        for x in GRID[::2]:
            c=replace(CASES[tag],**dict(zip(AXES,x)))
            args=setup(c)
            w.writerow([*x[:-1],*[round(work(args,*v),7) for v in choices.values()]])
if __name__=='__main__':run(sys.argv[1])
