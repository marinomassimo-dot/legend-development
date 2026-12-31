"""Refine distributional relaxation by covering shared rule probabilities with closed boxes."""
from heterogeneity import *
import heapq
def frontier(M,seed,steps):
    def push(lo,hi,n):
        r=relax([M],'free',lo=lo,hi=hi)
        if isinstance(r,dict):
            assert not r['feasible']
            return
        val,error=r
        j=np.argmax(abs(error).sum((0,1)))
        heapq.heappush(q,(val,n,lo,hi,j))
    q=[];push(np.zeros(7),np.ones(7),0)
    for it in range(steps+1):
        bound,id,a,b,j=heapq.heappop(q)
        if it in (0,1,2,4,8,16,32,64,128,256,512,1024,steps):
            print(seed,it,len(q)+1,bound,flush=True)
            yield dict(seed=seed,splits=it,active=len(q)+1,lower=bound)
        if it==steps:break
        m=(a[j]+b[j])/2
        u=b.copy();u[j]=m
        w=a.copy();w[j]=m
        push(a,u,2*it+1);push(w,b,2*it+2)
if __name__=='__main__':
    p.trials=32768
    out=[]
    for seed,(a,h)in zip(draws,obtain(Path(sys.argv[1]))):out.extend(frontier(a,seed,1024))
    save('frontier.tsv',out)
