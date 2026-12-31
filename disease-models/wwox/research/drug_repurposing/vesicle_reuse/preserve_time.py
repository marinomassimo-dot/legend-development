"""Timing comparison on the prior 15 s pure OFF settings."""
from preserve import *
def main(root):
    p.work=root/'preserve2';p.work.mkdir(exist_ok=True)
    shutil.copytree(root/'inputs',p.work/'inputs',dirs_exist_ok=True)
    grid=list(contexts())[:5]
    draws=(892713,149835)
    u.compute(grid,draws,squared=True,preserve=True)
    second={(k,s):u.fresh(k,s)for k in grid for s in draws}
    u.fresh.cache_clear();p.work=root/'preserve'
    def sq(k,s):
        x,w=u.fresh(k,s)
        z,t=second[k,s]
        assert np.array_equal(w,t) and np.all(z[:,:12]<=x[:,:12]+1e-8)
        return z,t
    rows=[]
    for k,e in itertools.product(grid,repeat=2):
        for split in (0,1):
            (a,w),(b,t)=[matrix(k,e,s,0,0,split,u.fresh)for s in draws]
            c,d=[matrix(k,e,s,0,0,split,sq)[0]for s in draws]
            for label,idx in [('both',slice(None)),('0.8',slice(16,None,2)),('0.6',slice(17,None,2))]:
                def pick(v):
                    if label=='both':return v
                    return np.concatenate([v[:,:16],v[:,idx]],1)
                A,B,C,D=map(pick,(a,b,c,d))
                def margin(z,v):
                    return (z[:,:,-1]-.02*z[:,:,-2]-z[:,:,:-2]@v).min()
                prior,orig=solve(A)
                for weight in [0,.5,1.]:
                    first=np.concatenate([A,A+weight*(C-A)],1)
                    test=np.concatenate([B,B+weight*(D-B)],1)
                    v,f=solve(first)
                    assert abs(margin(first,v)-f)<1e-7
                    r=margin(test,v)
                    fixed=min(margin(M,prior)for M in [first,test])
                    rows.append(dict(i=k[0],e=e[0],split=split,action=label,weight=weight,work=min(w,t),fit=f,replay=r,ok=int(min(w,t)>=.98 and min(f,r)>=0),fixed=fixed))
    save('preserve_time.tsv',rows)
if __name__=='__main__':p.trials=int(sys.argv[2]);main(Path(sys.argv[1]))
