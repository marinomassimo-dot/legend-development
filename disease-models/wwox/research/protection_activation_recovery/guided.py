"""Sensitivity of kinase RNA contrast, same public mosaic screen."""
from supply import *
from pathlib import Path


def run(cache,out):
    a,arms,depth,source,litter,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    rows=[]
    for group,mask in [('PV',inh&pv),('SST',inh&sst),('exc',exc)]:
        for label,adj in [('original',cat),('guide',np.column_stack([cat,gu>10]))]:
            ix,w,st=match(ctx&mask,5,arms,depth,adj)
            arm=arms[ix]
            data=np.column_stack([a[g][ix]*1e6/depth[ix] for g in ('Ckb','Ckmt1','Wwox')])
            means=np.stack([np.average(data[q],axis=0,weights=w[q])
                            for j in range(3) for q in [arm==j]])
            m=means[0]/means[1:].mean(0)
            obs=m[0]/m[1]
            rng=np.random.default_rng(121)
            y=shuffle(st,arm,w,data[:,:2],rng,4999)
            ratio=y[:,0]/y[:,1]
            sims=ratio[:,0]/ratio[:,1]
            assert np.isfinite(sims).all() and (sims>0).all()
            tail=(abs(np.log(sims))>=abs(np.log(obs))).sum()
            rows.append([group,label,*np.bincount(arm),len(set(litter[ix])),*m,obs,
                         *np.quantile(sims,[.025,.5,.975]),(1+tail)/5000])
    save(out/'guided.tsv','group mode W_n N_n S_n litters Ckb Ckmt1 Wwox ratio q025 q50 q975 two_tail',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
