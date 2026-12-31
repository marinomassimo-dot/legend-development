"""Finite discrete surrogate for the S15 source histograms. Synthetic iid null only.
Grid-search sensitivity, not replication of author software, animal inference or molecule identification.
"""
from observed import *
from math import log
def library(window,cut,weight,steps):
    d=np.arange(cut,window,3.)
    tau=np.geomspace(3,3600,steps)
    x=np.exp(-d[None,:]/tau[:,None])
    if weight:x*=window-d[None,:]
    x/=x.sum(1,keepdims=True)
    lo,hi=np.triu_indices(steps,1)
    frac=np.array([.01,.025,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.95,.975,.99])
    r=np.tile(frac,len(lo))
    a=np.repeat(lo,len(frac));b=np.repeat(hi,len(frac))
    ll=np.empty((len(a),len(d)))
    for i in range(0,len(a),2048):
        s=slice(i,i+2048)
        ll[s]=np.log(r[s,None]*x[a[s]]+(1-r[s,None])*x[b[s]])
    return d,x,tau,ll,tau[a],tau[b],r
def assess(win,data,cut,weight,steps,nboot):
    d,x,tau,ll,short,long,eta=library(win,cut,weight,steps)
    rows=[]
    for j,(k,mode,arm,w,col,vals,t,f) in enumerate(data):
        if w!=win:continue
        obs=vals[vals>=cut]
        n=len(obs)
        counts=np.bincount(np.searchsorted(d,obs),minlength=len(d))
        assert np.dot(counts,d)==obs.sum()
        one=np.log(x)@counts
        two=ll@counts
        i=one.argmax();h=two.argmax()
        improvement=max(0.,2*(two[h]-one[i]))
        crit=improvement-2*log(n)
        ns=0;seed=431090+1000*cut+200*weight+j
        rng=np.random.default_rng(seed)
        for start in range(0,nboot,100):
            pseudo=rng.multinomial(n,x[i],min(nboot-start,100)).T.astype(float)
            s=np.log(x)@pseudo
            m=ll@pseudo
            gain=np.maximum(0.,2*(m.max(0)-s.max(0)))
            ns+=int(sum(gain>=improvement-1e-8))
        rows.append([k,mode,arm,win,cut,weight,n,len(vals)-n,steps,tau[i],short[h],long[h],eta[h],int(long[h]>=3599),improvement,crit,seed,ns,nboot,(ns+1)/(nboot+1)])
    return rows
def run(path,steps,reps):
    raw=list(extract(path));rows=[]
    for cut in (3,6,12,18):
        for weight in (0,1):
            for win in (600,900):
                r=assess(win,raw,cut,weight,steps,reps)
                print(win,cut,weight,len(r),sum(q[-1]<.05 for q in r),flush=True)
                rows.extend(r)
    write('finite_'+str(steps),'arm mode period window floor_s exposure events omitted n_grid one_tau slow_shorter slow_longer conditional_short_fraction touches_cap twice_log_gain delta_BIC seed hits boot reference_tail',rows)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
