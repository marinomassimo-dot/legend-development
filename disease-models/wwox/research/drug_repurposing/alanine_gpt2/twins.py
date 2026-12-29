"""One LP per setting. Require shared fluxes between the two histories."""
from exchange import *
from scipy.linalg import block_diag
def joint(c):
    U,v,A,y,b,k=fixed(c,0,.4,True)
    R,s,M,z,h,l=fixed(c,.1,.4,True)
    assert l==k and len(b)==len(h)
    eq=block_diag(A,M)
    extra=np.zeros((9,eq.shape[1]))
    for i in range(4):
        for j,g in enumerate(('work','glucose','gpt2')):
            row=2*i+j if j<2 else 8
            col=len(k)*i+k.index(g)
            extra[row,col]=1
            extra[row,col+len(b)]=-1
    eq=np.vstack((eq,extra));rhs=np.r_[y,z,np.zeros(9)]
    ub=block_diag(U,R);upper=np.r_[v,s]
    r=linprog(np.zeros(eq.shape[1]),ub,upper,eq,rhs,b+h,method='highs-ds')
    if r.status==2:return False
    if not r.success:raise RuntimeError(r.message)
    assert np.max(abs(eq@r.x-rhs))<1e-6 and np.max(ub@r.x-upper)<1e-6
    return True
if __name__=='__main__':
    ok=[joint(replace(CASES['mpc_low'],**dict(zip(AXES,x)))) for x in GRID]
    with (P/'twins.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow([*AXES,'both'])
        w.writerows([*x,int(t)] for x,t in zip(GRID,ok))
    print(sum(ok))
