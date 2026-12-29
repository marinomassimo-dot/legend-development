"""Descriptive reassignment within exact strata, one comparison arm at a time.
Run python3 shuffle185.py CACHE OUT SCRATCH. No treatment-effect probabilities.
"""
from match185 import *
def batches(items,v,control,rng,draws=50000):
    # Within each original stratum keep the third arm fixed, and permute target
    # status against either control. Preserve the observed group counts.
    prepared=[]
    for ix,w,s,a,src in items:
        strata=[]
        fixed=w[a==3-control]@v[ix[a==3-control]]
        for k in np.unique(s):
            m=(s==k)&((a==0)|(a==control))
            p=ix[m]
            n=sum(m&(a==0))
            wt=w[(s==k)&(a==0)][0]
            wc=w[(s==k)&(a==control)][0]
            assert n>0 and n<len(p)
            strata.append((v[p],n,wt,wc))
        prepared.append((fixed,strata))
    for start in range(0,draws,256):
        r=min(draws-start,256)
        vals=[]
        for fixed,strata in prepared:
            x=np.zeros((r,len(MARKERS)))
            c=x.copy()+fixed
            for y,n,wt,wc in strata:
                h=len(y)
                if n==1:z=y[rng.integers(h,size=r)]
                else:
                    indices=np.argpartition(rng.random((r,h)),n-1,axis=1)[:,:n]
                    z=y[indices].sum(axis=1)
                x+=wt*z
                c+=wc*(y.sum(axis=0)-z)
            with np.errstate(divide='ignore',invalid='ignore'):
                vals.append(2*x/c)
        with np.errstate(divide='ignore',invalid='ignore'):
            yield np.stack([*vals,vals[0]/vals[1]],axis=1)
def run(cache,out,tmp):
    start=time.monotonic()
    names,tag,d,metadata,gu,cat,v=read(cache)
    target=names.index('Wwox')
    rows=[];joint=[]
    for mode,bins,meta in [('main',5,metadata),('low',3,metadata),('high',10,metadata),('guide',5,np.c_[metadata,gu>10])]:
        mice,items=design(target,tag,d,meta,cat,bins)
        est=one(v,items)
        check(est,mode)
        obs=contrasts(est)
        for ctrl in [1,2]:
            rng=np.random.default_rng(2026122900+len(joint))
            raw=np.concatenate(list(batches(items,v,ctrl,rng)))
            sim=contrasts(raw)
            for i,typ in enumerate(['PV','SST','interaction']):
                for j,g in enumerate(RESULTS):
                    t=obs[i,j]
                    w=sim[:,i,j]
                    w=w[(w>0)&np.isfinite(w)]
                    rows.append([mode,ctrl,typ,g,t,len(w),sum(w<=t),sum(w>=t),*np.quantile(w,[.025,.5,.975])])
            z=sim[:,2]
            k=z[:,RESULTS.index('kinase')]
            h=z[:,RESULTS.index('channel_high')]
            t=obs[2,RESULTS.index('kinase')]
            b=obs[2,RESULTS.index('channel_high')]
            ok=(k>0)&np.isfinite(k+h)&(z[:,RESULTS.index('channel_low')]>0)
            # Selection sensitivity. Ask how often ANY two markers show at least
            # this log spread and ANY two are both this low. Do not equate this
            # broad search with a biological set of interchangeable pairs.
            k0=z[:,:len(MARKERS)]
            finite=np.isfinite(k0)&(k0>0)
            lo=np.where(finite,k0,np.inf).min(axis=1)
            hi=np.where(finite,k0,0.).max(axis=1)
            ge=(hi/lo>=t)
            le=((k0<=b)&finite).sum(axis=1)>=2
            joint.append([mode,ctrl,len(k),sum(ok),sum((k>=t)&ok),sum((h<=b)&ok),sum((k>=t)&(h<=b)&ok),
                          sum(ge),sum(le),sum(ge&le)])
            print(mode,ctrl,round(time.monotonic()-start,1),joint[-1],flush=True)
    save(out/'shuffle185.tsv','setting control class metric value eligible le ge low median high',rows)
    save(out/'flex185.tsv','setting control draws eligible kinase_ge channel_le joint any_spread any_low any_joint',joint)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
