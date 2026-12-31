"""Outer bound over reserve distributions and shared actions. See heterogeneity.md."""
from synchrony import contexts
import uniform as u,policy as p
from joint import *
from paired_summary import save
draws=(892713,149835)
grid=list(contexts())[:5]
def obtain(root):
    p.work=root/'m2'
    z={(k,s):u.fresh(k,s)for k in grid for s in draws}
    u.fresh.cache_clear()
    p.work=root
    def sq(k,s):return z[k,s]
    for s in draws:
        a=np.array([matrix(k,k,s,0,0,0,u.fresh)[0]for k in grid])
        b=np.array([matrix(k,k,s,0,0,0,sq)[0]for k in grid])
        assert all(matrix(k,k,s,0,0,0,u.fresh)[1]>=.98 for k in grid)
        yield a,.5*(a+b)
def relax(value,mode,cap=None,lo=None,hi=None):
    # variables [class, size, (weight, 7 weight x probability terms)]
    # common marginal reset probability. A true common rule satisfies these constraints.
    idx=np.eye(80).reshape(2,5,8,80)
    size=np.array([k[0]for k in grid])
    total=idx.sum(1)
    delta=size@(idx[0,:,0]-idx[1,:,0])
    eq=[*total[:,0],*(total[0,1:]-total[1,1:])]
    rhs=[1,1]+[0]*7
    ub=list((idx[:,:,1:]-idx[:,:,:1]).reshape(-1,80))
    if mode=='equal':
        eq.append(delta);rhs.append(0)
    if mode=='moreE':
        eq.append(delta);rhs.append(0)
        ub.append(size**2@(idx[0,:,0]-idx[1,:,0]))
    if cap is not None:
        for i in range(2):
            for j in range(5):
                eq.extend(idx[i,j,1:]-cap[:,None]*idx[i,j,0]);rhs.extend([0]*7)
    if lo is not None:
        for i,j in itertools.product(range(2),range(5)):
            ub.extend(idx[i,j,1:]-hi[:,None]*idx[i,j,0])
            ub.extend(lo[:,None]*idx[i,j,0]-idx[i,j,1:])
    for a in value:
        for i,start,stop in [(0,0,8),(1,8,16),(0,16,26),(1,26,None)]:
            m=a[:,:,start:stop].reshape(5,-1,9)
            bound=.02*m[:,:,7]-m[:,:,8]
            rows=np.concatenate([bound[...,None],m[:,:,:7]],axis=2)
            ub.extend(np.einsum('ijk,ikl->jl',rows,idx[i]))
    z=linprog(delta,A_ub=ub,b_ub=np.zeros(len(ub)),A_eq=eq,b_eq=rhs,
              bounds=(0,1),method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9})
    if z.status==2:return dict(feasible=0,lower='NA',meanI='NA',meanE='NA')
    assert z.success and np.max(np.array(ub)@z.x)<1e-7
    if lo is not None:
        x=z.x.reshape(2,5,8)
        return z.fun,x[:,:,1:]-x[:,:,:1]*x[0,:,1:].sum(0)
    return dict(feasible=1,lower=z.fun,meanI=size@(idx[0,:,0]@z.x),meanE=size@(idx[1,:,0]@z.x))
def main():
    out=[]
    for seed,(a,h) in zip(draws,obtain(Path(sys.argv[1]))):
        for early,mode in itertools.product((0,1),('free','equal','moreE')):
            v=[a,h]if early else [a]
            for rule,x in [('relaxed',None),('simple',np.array([1,1,1,1,1,0,.5]))]:
                out.append(dict(seed=seed,early=early,mode=mode,rule=rule,**relax(v,mode,x)))
    save('mixture.tsv',out)
if __name__=='__main__':p.trials=32768;main()
