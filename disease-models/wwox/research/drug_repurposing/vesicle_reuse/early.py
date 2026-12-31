"""Timing robustness in the six favorable pairs plus uniform control."""
from priority import *
def robust2(a,b):
    v=np.concatenate([a,b],1)
    M=v.reshape(-1,v.shape[-1]).copy()
    M[:,-1]-=.02*M[:,-2]
    M[:,-2]=1.
    z=linprog([0]*7+[-1],A_ub=M[:,:-1],b_ub=M[:,-1],bounds=[(0,1)]*7+[(-2,2)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9})
    assert z.success
    rule=z.x[:-1]
    assert abs(z.fun+min(evalrule(a,rule),evalrule(b,rule)))<1e-7
    return -z.fun,rule
def bound(a,b):
    lo,hi=0.,1.
    assert robust(a)[1]>=0
    if robust2(a,b)[0]>=0:return 1.
    for _ in range(18):
        w=(lo+hi)/2
        if robust2(a,a+w*(b-a))[0]>=0:lo=w
        else:hi=w
    return lo
def run(root):
    work=root/'early'
    work.mkdir(exist_ok=True)
    shutil.copytree(root/'inputs',work/'inputs',dirs_exist_ok=True)
    def src(i):
        p.work=root/('recent'+str(i))
        u.fresh.cache_clear()
        values={(k,s):u.fresh(k,s)for k in grid for s in draws}
        return lambda k,s:values[k,s]
    original=[src(i)for i in range(3)]
    sq=[generate(work,i,True)for i in range(3)]
    for f,g in zip(original,sq):
        for k,s in itertools.product(grid,draws):
            x,w=f(k,s);z,t=g(k,s)
            assert np.array_equal(w,t) and np.all(z[:,:12]<=x[:,:12]+1e-8)
    rows=[]
    for j in range(3):
        def arrays(k,e,seed,source):
            a,x=matrix(k,k,seed,0,0,0,source[0])
            b,y=matrix(e,e,seed,0,0,0,source[j])
            a[:,8:16]=b[:,8:16];a[:,26:]=b[:,26:]
            assert min(x,y)>=.98
            return a
        for k,e in itertools.product(grid,repeat=2):
            a,b=[arrays(k,e,s,original)for s in draws]
            v,m=robust(a)
            if min(m,evalrule(b,v))<0:continue
            c,d=[arrays(k,e,s,sq)for s in draws]
            t,h=robust2(a,(a+c)/2)
            limit1=bound(a,c)
            limit2=bound(b,d)
            r=evalrule((b+d)/2,v)
            rows.append(dict(bias=j/4,nI=k[0],nE=e[0],original=m,replay=evalrule(b,v),fixedHalf=r,halfFit=t,halfTest=min(evalrule(b,h),evalrule((b+d)/2,h)),weight1=limit1,weight2=limit2))
    save('early.tsv',rows)
if __name__=='__main__':p.trials=int(sys.argv[2]);run(Path(sys.argv[1]))
