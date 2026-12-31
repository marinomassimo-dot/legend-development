"""Alternative objective for numerical boundaries. Maximize smallest common slack in cargo units."""
import policy as p
from policy import *
def robust(A):
    a=A.reshape(-1,A.shape[-1]).copy();n=a.shape[-1]-2
    a[:,-1]-=.02*a[:,-2]
    a[:,-2]=1.
    z=linprog([0]*n+[-1],A_ub=a[:,:-1],b_ub=a[:,-1],bounds=[(0,1)]*n+[(-2,2)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9})
    assert z.success,z.message
    v=z.x[:-1];b,i,e=score(A,v)
    assert abs(min(b-.1,i-.02,.005-e)+z.fun)<1e-7
    return v,-z.fun
def evalrule(A,v):
    b,i,e=score(A,v)
    return min(b-.1,i-.02,.005-e)
def run(name,extra=None):
    rows=[];sets=list(settings())
    for i,k in enumerate(sets):
        for j,e in enumerate(sets):
            if k[3:]!=e[3:]:continue
            for z,h in itertools.product((0,1),repeat=2):
                keeps=[]
                for split in (0,1):
                    a,w0=matrix(k,e,seeds[0],h,z,split);b,w1=matrix(k,e,seeds[1],h,z,split)
                    if min(w0,w1)<.98:continue
                    rev,_=matrix(e,k,seeds[1],h,z,split)
                    keys=dict(i=i,e=j,matched=int(i==j),clock=z,oracle=h,split=split,lag=k[4],block=k[5],bg=k[3])
                    v,slack=robust(a);keeps.append(slack);rep=evalrule(b,v)
                    check=evalrule(rev,v)
                    r=dict(**keys,fit=slack,replay=rep,swap=check,ok=int(min(slack,rep)>=0),policy=','.join(f'{x:.10g}'for x in v))
                    if extra:r.update(extra(k,e,z,h,split,a,b,v))
                    rows.append(r)
                assert not keeps or keeps[1]>=keeps[0]-1e-7
    save(name,rows)
if __name__=='__main__':
    p.work=Path(sys.argv[1]);p.trials=int(sys.argv[2]);run('joint.tsv')
