"""Extra net export vs recycling under matched demand. Post hoc."""
from reserve import *
from scipy.linalg import block_diag
def common(c,arm):
    l=solve(c,arm,raw=True)
    r=solve(c,'fix_pyr' if arm=='fix' else 'fix',raw=True)
    obj,U,v,A,y,b,k=l
    _,V,t,M,z,h,_=r
    a=block_diag(A,M)
    rows=np.zeros((8,a.shape[1]))
    for i in range(4):
        for j,g in enumerate(('work','glucose')):
            col=len(k)*i+k.index(g)
            rows[2*i+j,col]=1
            rows[2*i+j,col+len(b)]=-1
    a=np.vstack([a,rows])
    rr=linprog(np.r_[obj,0*obj],block_diag(U,V),np.r_[v,t],a,np.r_[y,z,np.zeros(8)],b+h,method='highs-ds')
    if rr.status==2:return np.inf
    if not rr.success:raise RuntimeError(rr.message)
    assert np.max(abs(a@rr.x-np.r_[y,z,np.zeros(8)]))<1e-6
    return rr.fun
def run():
 d=np.genfromtxt(P/'peaks.tsv',names=True,delimiter='\t')
 with (P/'demand.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('row glucose_matched_ala glucose_matched_pyr atp net recycled net_low recycled_low ceiling ceiling_net ceiling_recycled'.split())
    for i,x in enumerate(GRID):
        if not np.isfinite(d['fix'][i]): continue
        c=replace(CASES['mpc_low'],**dict(zip(AXES,x)))
        vals=[common(c,a) for a in ('fix','fix_pyr')] if np.isfinite(d['fix_pyr'][i]) else [np.inf]*2
        vals+=[solve(c,'fix',extra_work=.1)]
        vals+=[solve(c,arm,extra=.1,capture=u) for arm in ['fix','fix_low'] for u in [0,.1]]
        vals+=[solve(c,'fix',extra=e,capture=u,gs_ceiling=.95) for e,u in [(0,0),(.1,0),(.1,.1)]]
        w.writerow([i,*np.round(vals,8)])
if __name__=='__main__':run()
