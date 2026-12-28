"""On shared support, distinguish two numerator effects from loss of one denominator."""
from identity150 import profiles,bysource,sys,Path,save,np
from public_features import expand

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    a.update(expand(cache,'surface156.sha256',d))
    names='Slc1a1 Arl6ip5 Rab11a Wwox Gclm'.split()
    data=np.column_stack([a[g]*1.e6/d for g in names])
    rows=[]
    for group,mask in [('pv',ctx&inh&pv),('both',groups['annotation']&groups['two'])]:
        for ref,alt in [('other',ctx&inh&~pv),('exc',ctx&exc)]:
            for depth in ['base','state']:
                meta=cat if depth=='base' else state
                ix,t=bysource(mask,u,d,meta,src,data)
                _,c=bysource(alt,u,d,meta,src,data)
                shared=sorted(set(t)&set(c))
                b=np.array([[t[s],c[s]] for s in shared])
                ll=np.array([lit[ix[src[ix]==s][0]] for s in shared])
                vals=np.unique(ll)
                assert len(vals)>=5
                def stat(m):
                    v=np.einsum('mi,ijkl->mjkl',m,b)
                    v=np.concatenate([v,v[:,:,:,1:3]/v[:,:,:,0:1],v[:,:,:,1:2]/v[:,:,:,2:3]],axis=3)
                    v=np.where(v>0,v,np.nan)
                    return v[:,:,0,:]/v[:,:,1:,:].mean(axis=2)
                pt=stat(np.ones((1,len(shared))))[0]
                omit=stat((vals[:,None]!=ll).astype(float))
                rr=omit[:,0,:]/omit[:,1,:]
                rng=np.random.default_rng(157)
                counts=rng.multinomial(len(vals),np.ones(len(vals))/len(vals),20000)
                z=stat(counts[:,np.searchsorted(vals,ll)])
                boot=z[:,0,:]/z[:,1,:]
                for i,g in enumerate(names+['Arl6ip5/Slc1a1','Rab11a/Slc1a1','Arl6ip5/Rab11a']):
                    rows.append([group,ref,depth,len(shared),len(vals),g,*pt[:,i],pt[0,i]/pt[1,i],
                                 rr[:,i].min(),rr[:,i].max(),*np.nanquantile(boot[:,i],[.025,.975]),np.isfinite(boot[:,i]).sum()])
    save(out/'matched157.tsv','pv_gate reference match animals litters readout fold_pv fold_ref relative omit_low omit_high resample_low resample_high finite',rows)
if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
