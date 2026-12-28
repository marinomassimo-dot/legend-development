"""Sensitivity to broader SST membership and leave-one-matched-group exclusions."""
from supply import weights,match,guide_meta,np,save,sys,Path


def run(cache,out):
    a,arms,depth,source,litter,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    labels=guide_meta(cache)[0]
    extra=np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels['predicted_subclass']['valCounts'])
                           if l.startswith('056 ')])
    rows=[]
    for group,mask in [('PV',pv),('SST',sst),('SST_plus',sst|extra),('SST_Chodl',extra)]:
        ix,w,_=match(ctx&inh&mask,5,arms,depth,cat)
        if len(ix)==0:
            rows.append([group,0,0,0,0,*(['NA']*7)])
            continue
        arm=arms[ix]
        data=np.column_stack([a[g][ix]*1e6/depth[ix] for g in ('Ckb','Ckmt1','Wwox')])
        def stat(valid):
            means=np.stack([np.average(data[q],axis=0,weights=w[q])
                            for j in range(3) for q in [valid&(arm==j)]])
            m=means[0]/means[1:].mean(0)
            return [*m,m[0]/m[1]]
        mix=cat[ix,2]
        om=[stat(mix!=l)[-1] for l in np.unique(mix) if np.sum((mix!=l)&(arm==0))>=5]
        rows.append([group,*np.bincount(arm),len(set(mix)),*stat(arm>=0),
                     len(om),min(om,default='NA'),max(om,default='NA')])
    save(out/'subsets.tsv','group W_n N_n S_n groups Ckb Ckmt1 Wwox ratio omissions min_ratio max_ratio',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
