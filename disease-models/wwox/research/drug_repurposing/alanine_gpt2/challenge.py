"""Re-solve four periods at fixed input loads. No expression-to-flux scaling."""
from pathlib import Path
import sys,csv,time
from dataclasses import replace
import numpy as np
from scipy.optimize import linprog
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
from repeat import CASES,periods,GRID,AXES,atoms

def feasible(c,condition):
    f='base' if condition.startswith('background') else 'alanine'
    if condition=='limited':c=replace(c,carbon=c.carbon*.25)
    cost,U,v,A,y,b,k=periods(c,f,.15,.05,True,False)
    b[-4:-1]=[(0,0)]*3
    b[-1]=(8,8)
    n=len(k)
    for i in range(4):
        def idx(x):return i*n+k.index(x)
        if condition.endswith('no_forward'):b[idx('gpt2')]=(0,0)
        if condition=='reverse_only':b[idx('gpt2')]=(-c.alanine,0)
        if condition=='no_gpt1':b[idx('gpt1')]=(0,0)
        if condition.endswith('no_oxidation'):b[idx('gdh')]=(0,c.gdh)
        if condition=='no_ammonia_out':b[idx('ammonia')]=(0,c.nitrogen)
        if condition=='no_N_in':b[idx('ammonia')]=(-3,0)
        if condition in ('carbon','carbon_no_oxidation'):
            row=np.zeros_like(cost)
            row[idx('glucose')]=6
            row[idx('entry')]=3
            U=np.vstack([U,row]);v=np.r_[v,6.]
        if condition=='no_matrix_exit':
            # All GDH assigned to matrix. Net glutamate cannot leave it directly.
            row=np.zeros_like(cost)
            row[idx('gdh')]=row[idx('gpt2')]=1
            U=np.vstack([U,row]);v=np.r_[v,0.]
        if condition in ('extra_drain','extra_capture') and not i%2:
            if condition=='extra_drain':y[i*(len(y)//4)+list(atoms).index('glu')]+=.1
            else:b[idx('capture')]=(1.1,1.1)
    r=linprog(0*cost,U,v,A,y,b,method='highs-ds')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    m=dict(zip(k,r.x[:4*n].reshape(4,n).sum(0)))
    delta={'extra_drain':.2,'extra_capture':-.2}.get(condition,0)
    assert abs(m['entry']+m['gdh']-.4-delta)<1e-6
    assert abs(m['entry']+m['ammonia']-3.2-delta)<1e-6
    return True

labels='background forward carbon carbon_no_oxidation background_no_forward background_no_oxidation no_forward reverse_only no_gpt1 limited no_oxidation no_ammonia_out no_N_in no_matrix_exit extra_drain extra_capture'.split()
def run():
    start=time.monotonic()
    with (P/('conditional_'+sys.argv[1]+'.tsv')).open('w') as fout:
        w=csv.writer(fout,delimiter='\t',lineterminator='\n')
        w.writerow('capacity constraint settings feasible gain_vs_background retained_gain lost_gain new_vs_forward'.split())
        for tag in [sys.argv[1]]:
            cs=[replace(CASES[tag],**dict(zip(AXES,x))) for x in GRID]
            out={}
            for name in labels:
                a=out[name]=np.array([feasible(c,name) for c in cs])
                base=out['background'];forward=out.get('forward',base)
                extra=forward&~base
                if name in ('forward','carbon'):assert not (base&~a).any()
                if name in ('no_forward','no_gpt1','limited','no_oxidation','no_ammonia_out','no_N_in','no_matrix_exit','carbon','carbon_no_oxidation'):assert not (a&~forward).any()
                w.writerow([tag,name,len(cs),a.sum(),(a&~base).sum(),(a&extra).sum(),(~a&extra).sum(),(a&~forward).sum()])
                fout.flush();print(tag,name,a.sum(),round(time.monotonic()-start),flush=True)
if __name__=='__main__':run()
