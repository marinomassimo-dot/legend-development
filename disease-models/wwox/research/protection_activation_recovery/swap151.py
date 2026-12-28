"""Cross inclusion, control and weighting choices at fixed cortical animal support."""
from identity150 import profiles,bysource,GENES,sys,Path,save,np

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    assay=np.column_stack([a[g]*1.e6/d for g in GENES])
    tables={}
    for name,sel in [('ann',groups['annotation']),('fast',groups['two']),('both',groups['annotation']&groups['two']),('exc',ctx&exc),('pyr',groups['pyr'])]:
        for model in ['state','coarse']:
            fine=state if model=='state' else state[:,[0,1,4,5]]
            tables[name,model]=bysource(sel,u,d,fine,src,assay)
    support=set.intersection(*(set(t[1]) for t in tables.values()))
    rows=[]
    for group in ('ann','fast','both'):
        for ref in ('exc','pyr'):
            for wt in ('state','coarse'):
                for fix in ['avail','same']:
                    ix,b=tables[group,wt]
                    _,e=tables[ref,wt]
                    keys=sorted(support if fix=='same' else set(b)&set(e))
                    sel=ix[(u[ix]==0)&np.isin(src[ix],keys)]
                    yy=np.stack([[b[s],e[s]] for s in keys])
                    ll=np.array([lit[sel[src[sel]==s][0]] for s in keys])
                    def stat(keep):
                        y=yy[keep].mean(axis=0)
                        with np.errstate(divide='ignore',invalid='ignore'):
                            ratios=y[:,0]/y[:,1:].mean(axis=1)
                            return np.vstack([ratios,ratios[0]/ratios[1]])
                    v=stat(ll==ll)
                    loo=np.stack([stat(ll!=l)[2] for l in np.unique(ll)])
                    for i,g in enumerate(GENES):
                        rows.append([group,ref,wt,fix,len(keys),len(set(ll)),len(sel),g,
                                     *v[:,i],loo[:,i].min(),loo[:,i].max()])
    assert all(np.isfinite(row[-5:]).all() for row in rows)
    save(out/'swap151.tsv','gate ref weights support animals litters guides gene fold comparator relative loo_min loo_max',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
