"""Recheck supply and retention RNA separately. Public cortical guide screen."""
from identity150 import profiles,bysource,sys,Path,save,np
from public_features import expand

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'surface156.sha256',d))
    names='Wwox Slc1a1 Arl6ip5 Pick1 Rab11a Rab11b Arl6ip1 Rtn2 Gclm'.split()
    data=np.column_stack([a[g]*1.e6/d for g in names])
    rows=[]
    for group,mask in [('pv',ctx&inh&pv),('both',groups['annotation']&groups['two']),
                       ('other',ctx&inh&~pv),('pyr',ctx&exc)]:
        ix,tab=bysource(mask,u,d,state,src,data)
        sources=sorted(tab)
        b=np.array([tab[s] for s in sources])
        ll=np.array([lit[ix[src[ix]==s][0]] for s in sources])
        target=ix[u[ix]==0]
        def stat(sel):
            z=b[sel].mean(axis=0).T
            extra=[z[names.index('Arl6ip5')]/z[names.index(g)] for g in ['Slc1a1','Rtn2','Arl6ip1']]
            v=np.vstack([z,extra])
            assert (v>0).all()
            return np.c_[v[:,0]/v[:,1:].mean(axis=1),v[:,0]/v[:,1],v[:,0]/v[:,2]]
        result=stat(ll==ll)
        loo=np.array([stat(ll!=v)[:,0] for v in np.unique(ll)])
        for k,g in enumerate(names+['Arl6ip5/'+ref for ref in ('Slc1a1','Rtn2','Arl6ip1')]):
            rows.append([group,len(target),len(sources),len(set(ll)),g,int(a[g][target].sum()) if g in names else '-',
                         *result[k],min(loo[:,k]),max(loo[:,k])])
    save(out/'shuttle156.tsv','population target_n animals litters contrast guide_umi fold vs_non vs_safe loo_min loo_max',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
