"""Conditional permutations on the prior three-arm overlap. Descriptive only."""
from position import load_arms,expand,match,np,save,sys,Path
from supply import shuffle

def run(cache,out):
    gs,_,arm,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(expand(cache,'redoxpanel.sha256',d))
    a['Wwox']=x[:,gs.index('Wwox')]
    indicators=dict(expand(cache,'position.sha256',d))
    meta=np.c_[cat,(indicators['Dcx']+indicators['Sox11'])>0,indicators['Calb1']>0]
    y=np.stack([a[g]*1e6/d for g in a],axis=1)
    names=list(a)
    rows=[]
    rng=np.random.default_rng(148)
    def ratio(value):
        return np.concatenate([value,(value[...,names.index('Gsr')]/value[...,names.index('Gss')])[...,None]],axis=-1)
    for group,mask in [('pv',ctx&inh&pv),('hip',hip&exc)]:
        ix,w,st=match(mask,5,arm,d,meta)
        u=arm[ix]
        def obs(keep):
            means=np.stack([np.average(y[ix[q]],axis=0,weights=w[q]) for k in range(3) for q in [keep&(u==k)]])
            return ratio(means[0])/ratio(np.vstack([means[1:],means[1:].mean(0)]))
        with np.errstate(divide='ignore',invalid='ignore'):
            v=obs(u>=0)
            loo=np.stack([obs(lit[ix]!=l)[2] for l in np.unique(lit[ix])])
            null=ratio(np.concatenate([shuffle(st,u,w,y[ix],rng,num) for num in [1000]*4+[999]]))
            delta=np.abs(np.log2(null[:,0]/null[:,1]))
            ref=np.abs(np.log2(v[2]))
        for i,g in enumerate(names+['Gsr/Gss']):
            ok=np.isfinite(delta[:,i])
            test=ok.all() and np.isfinite(ref[i]) and np.isfinite(loo[:,i]).all()
            tail=(1+(delta[:,i]>=ref[i]-1.e-12).sum())/5000 if test else 1.
            rows.append([group,len(np.unique(src[ix])),len(np.unique(lit[ix])),g,*v[:,i],loo[:,i].min(),loo[:,i].max(),int(ok.sum()),int(test),tail])
    high=0.
    for j,k in enumerate(sorted(range(len(rows)),key=lambda i:rows[i][-1])):
        high=max(high,min(1.,rows[k][-1]*(len(rows)-j)))
        rows[k].append(high)
    save(out/'rdnull.tsv','group sources litters metric vs_non vs_safe vs_pool min_litter max_litter finite_draws valid raw_tail holm',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
