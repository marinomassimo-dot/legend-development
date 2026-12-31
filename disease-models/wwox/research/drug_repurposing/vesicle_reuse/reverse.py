"""Post hoc exchange of which ON lifetime is favored in policy choice. Reuse fixed histories."""
from preserve import *
from paired_summary import read
from functools import lru_cache
def arrays(root):
    def folder(name):
        @lru_cache(maxsize=24)
        def get(k,s):
            p.work=root/name;u.fresh.cache_clear()
            return u.fresh(k,s)
        return get
    sources=[folder(x)for x in ['fixed','fixed2','jointFixed','jointFixed2']]
    @lru_cache(maxsize=12)
    def one(k,e,s):
        a,b,c,d=[matrix(k,e,s,0,0,0,f)for f in sources]
        assert min(r[1] for r in (a,b,c,d))>=.98
        q={}
        for on,j,x,y in [(1,1,a,b),(.7,0,c,d),(.6,1,c,d)]:
            v=np.concatenate([x[0],.5*(x[0]+y[0])],1)
            q[on]=np.concatenate([v[:,i:i+16] if block==0 else v[:,i+16+j:i+50:2] for i in [0,50]for block in [0,1]],1)
            assert x[0].shape[1]==50 and q[on].shape[1]==66
        return q
    return one
def main(root):
    arr=arrays(root)
    grid=[k for k in list(contexts())[:5] if k[0]in (18,48,64)]
    rows=[]
    seeds=[int(r['seed'])for r in read('fixed.tsv')if r['i']=='48']
    def margin(a,v):return np.min(a[:,:,-1]-.02*a[:,:,-2]-a[:,:,:-2]@v)
    for k in grid[1:]:
        data=[arr(k,grid[0],s)for s in seeds]
        for j,s in enumerate(seeds):
            fit=data[j]
            for origin in [1,.7,.6,'all']:
                A=fit[origin] if origin!='all'else np.concatenate(list(fit.values()),1)
                v,m=solve(A)
                assert abs(margin(A,v)-m)<1e-7
                for target in [1,.7,.6]:
                    held=[margin(d[target],v)for i,d in enumerate(data) if i!=j]
                    rows.append(dict(i=k[0],seed=s,fitOn=origin,target=target,margin=m,own=margin(fit[target],v),passOnOther=sum(x>=0 for x in held),worst=min(held),best=max(held)))
    save('reverse.tsv',rows)
if __name__=='__main__':p.trials=32768;main(Path(sys.argv[1]))
