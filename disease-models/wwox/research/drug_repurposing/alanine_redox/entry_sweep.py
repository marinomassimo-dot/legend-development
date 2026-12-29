"""Fixed substrate sensitivity at and away from the crossover. Collapse duplicate access ceilings."""
from reserve import *
def peak(c,arm,f):
    cost,U,v,A,y,b,k=solve(c,arm,raw=True)
    for j in range(4):b[j*len(k)+k.index('entry')]=(f,f)
    r=linprog(cost,U,v,A,y,b,method='highs-ds')
    if r.status==2:return np.inf
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(A@r.x-y))<1e-6 and np.max(U@r.x-v)<1e-6
    m=dict(zip(k,r.x[:4*len(k)].reshape(4,-1).sum(axis=0)))
    assert abs(m['gdh']+(0 if arm.endswith('pyr') else m['entry'])-.4)<1e-6
    return r.fun
def run():
    assert (GRID[::2,:-1]==GRID[1::2,:-1]).all()
    cs=[replace(CASES['mpc_low'],**dict(zip(AXES,x))) for x in GRID[::2]]
    with (P/'entry_grid.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('entry net_oxidation_ala net_oxidation_pyr limit n_unique ala pyr ala_only pyr_only'.split())
        for f in (0.,.1,.2,.3,.4):
            a,p=[np.array([peak(c,arm,f) for c in cs]) for arm in ['fix','fix_pyr']]
            for lim in (2.2,2.5,3.5,10):
                av=a<=lim+1e-6;pv=p<=lim+1e-6
                w.writerow([f,round(4*f-.4,2),-.4,lim,len(cs),av.sum(),pv.sum(),(av&~pv).sum(),(pv&~av).sum()])
                stream.flush()
if __name__=='__main__':run()
