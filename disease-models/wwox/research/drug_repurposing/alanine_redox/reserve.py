"""Minimum peak respiratory NADH disposal in a four-interval envelope. No kinetic fit."""
from pathlib import Path
import numpy as np,csv,sys
from dataclasses import replace
from scipy.optimize import linprog
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
from repeat import CASES,periods,GRID,AXES,atoms

def solve(c,arm,extra=0.,capture=0.,extra_work=0.,gs_ceiling=None,raw=False):
    cost,U,v,A,y,b,k=periods(c,'alanine',.15+extra,.05,True,False)
    # Repurpose last column from common active work threshold to peak NADH turnover.
    U=U[:4]; v=v[:4]
    b[-4:-1]=[(0,0)]*3
    cost[-1]=1.
    U=np.pad(U,((0,8),(0,0)));v=np.r_[v,[0.]*4,[6.]*4]
    p=len(y)//4
    for i in range(4):
        def col(key):return i*len(k)+k.index(key)
        j=col('entry')
        U[4+i,col('nadh')]=1
        U[4+i,-1]=-1
        U[8+i,col('glucose')]=6;U[8+i,j]=3
        if gs_ceiling is not None:b[col('gs')]=(0,gs_ceiling)
        if not i%2:
            b[col('work')]=(8+extra_work,None)
            b[col('capture')]=(1+capture,1+capture)
        if arm=='base':b[j]=(0,0)
        if arm.startswith('fix'):
            b[j]=(.4,.4)
        if arm.endswith('pyr'):
            for z,h in [('ala',0),('p',1),('n',1)]:
                A[p*i+list(atoms).index(z),j]=h
        if arm.endswith('noox'):b[col('gdh')]=(0,c.gdh)
        if arm.endswith('low'):b[col('gdh')]=(-.3,c.gdh)
        if arm.endswith('nadhfree'):
            # Extreme sensitivity only. Oxidative GDH supplies an isolated matrix
            # NADP sink. No ATP credit, no other use, no reductive GDH.
            A[i*p+len(atoms)+1,col('gdh')]=0
            b[col('gdh')]=(-1,0)
    if raw:return cost,U,v,A,y,b,k
    r=linprog(cost,U,v,A,y,b,method='highs-ds')
    if r.status==2:return np.inf
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape(4,-1).sum(axis=0)))
    assert abs(m['gdh']+(0 if arm.endswith('pyr') else m['entry'])-.4-2*(extra-capture))<1e-6
    return r.fun

arms='base flex flex_pyr flex_noox flex_low fix fix_pyr fix_low fix_nadhfree'.split()
# The two original access ceilings 1.5 and 3 coincide only for fixed input.
def run():
    with (P/'peaks.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow([*AXES,*arms])
        for i,x in enumerate(GRID):
            c=replace(CASES['mpc_low'],**dict(zip(AXES,x)))
            w.writerow([*x,*[round(solve(c,a),8) for a in arms]])
            if i%256==0:stream.flush()
if __name__=='__main__':run()
