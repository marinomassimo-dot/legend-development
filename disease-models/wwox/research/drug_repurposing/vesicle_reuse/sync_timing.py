"""Recompute synchronous uniform scheduling on a separate workspace for event squares."""
from synchrony import contexts
import uniform as u,policy as p
from joint import *
import shutil
def run(work):
    p.work=work/'m2'
    p.work.mkdir(exist_ok=True)
    shutil.copytree(work/'inputs',p.work/'inputs',dirs_exist_ok=True)
    draws=(892713,149835)
    cases=list(contexts())[:5]
    u.compute(cases,draws,True)
    second={(k,s):u.fresh(k,s)for k in cases for s in draws}
    u.fresh.cache_clear()
    p.work=work
    def sq(k,s):
        x,w=u.fresh(k,s)
        z,f=second[k,s]
        assert np.array_equal(f,w)
        assert np.all(z[:,:12]<=x[:,:12]+1e-8)
        return z,f
    save('sync_timing.tsv',evaluate(cases,draws,sq))
def evaluate(cases,draws,sq):
    out=[]
    for k,e in itertools.product(cases,repeat=2):
        (a,w),(b,t)=[matrix(k,e,s,0,0,0,u.fresh)for s in draws]
        c,d=[matrix(k,e,s,0,0,0,sq)[0]for s in draws]
        v,m=robust(a)
        simple=np.array([1,1,1,1,1,0,.5])
        for weight in (0,.5,1.):
            left=(1-weight)*a+weight*c
            right=(1-weight)*b+weight*d
            both=np.concatenate([a,left],1)
            M=both.reshape(-1,both.shape[-1]).copy()
            M[:,-1]-=.02*M[:,-2]
            M[:,-2]=1.
            sol=linprog([0]*7+[-1],A_ub=M[:,:-1],b_ub=M[:,-1],bounds=[(0,1)]*7+[(-2,2)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9})
            assert sol.success
            for tag,policy in [('original',v),('simple',simple),('refit',sol.x[:-1])]:
                fit=min(evalrule(x,policy) for x in (a,left))
                test=min(evalrule(x,policy) for x in (b,right))
                if tag=='refit':assert abs(fit+sol.fun)<1e-7
                base,gain,cost=score(right,policy)
                out.append(dict(i=k[0],e=e[0],weight=weight,rule=tag,work=min(w,t),fit=fit,replay=test,earlyBase=base,earlyI=gain,earlyE=cost,ok=int(min(w,t)>=.98 and min(fit,test)>=0)))
    return out
if __name__=='__main__':p.trials=int(sys.argv[2]);run(Path(sys.argv[1]))
