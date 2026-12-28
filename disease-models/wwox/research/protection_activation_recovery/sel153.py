"""What can selecting animals with at least one fast-marker target manufacture?
A partial, conditional diagnostic, not a reconstruction of perturbation assignment.
"""
from identity150 import profiles,bysource,GENES,sys,Path,save,np,match

def cohort(cache,aux):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    assay=np.column_stack([a[g]*1.e6/d for g in GENES])
    masks=[groups['annotation'],groups['two'],groups['annotation']&groups['two'],ctx&exc,groups['pyr']]
    keys=sorted(set.intersection(*(set(bysource(sel,u,d,m,src,assay)[1])
                            for sel in masks for m in (state,state[:,[0,1,4,5]]))))
    assert len(keys)==29
    ix,w,st=match(masks[0],5,u,d,state)
    keep=np.isin(src[ix],keys)
    ix,w,st=ix[keep],w[keep],st[keep]
    for s in keys:
        for j in range(3):
            use=(src[ix]==s)&(u[ix]==j)
            w[use]/=w[use].sum()
    assert np.allclose(np.bincount(u[ix],weights=w),len(keys))
    return np.column_stack([masks[1][ix],assay[ix]]),u[ix],w,st,src[ix],ids[ix]

def test(data,u,w,st,src,mode,rng,n):
    total=np.zeros((n,3,data.shape[1]))
    actual=np.zeros_like(total[0])
    accepted=0
    attempted=0
    for s in np.unique(src):
        obs=(src==s)
        for j in range(3):
            inds=obs&(u==j)
            actual[j]+=w[inds]@data[inds]
        assert w[obs&(u==0)]@data[obs&(u==0),0]>0
        parts=[]
        for k in np.unique(st[obs]):
            idx=np.flatnonzero(st==k)
            assert np.all(src[idx]==s)
            if mode=='exact':
                parts.extend([v for b in [0,1] if len(v:=idx[data[idx,0]==b])])
            else:parts.append(idx)
        used=0
        while used<n:
            length=min(512,n-used if mode!='any' else 512)
            z=np.zeros((length,3,data.shape[1]))
            for ids in parts:
                draws=rng.random((length,len(ids))).argsort(axis=1)
                for j in range(3):
                    pos=np.flatnonzero(u[ids]==j)
                    if len(pos):z[:,j]+=w[ids[pos[0]]]*data[ids[draws[:,pos]]].sum(axis=1)
            attempted+=length
            if mode=='any':z=z[z[:,0,0]>0]
            accepted+=len(z)
            take=min(len(z),n-used)
            total[used:used+take]+=z[:take]
            used+=take
            if attempted>n*3000:raise ValueError('sparse')
    def stats(x):
        c=x[...,1:,:].mean(-2)
        return np.concatenate([x[...,0,:1]-c[...,:1],x[...,0,1:]/c[...,1:]],axis=-1)
    return stats(actual),stats(total),accepted/attempted

def run(cache,aux,out):
    data,u,w,st,src,ids=cohort(cache,aux)
    rows=[]
    for j,mode in enumerate(('free','any','exact')):
        obs,null,frac=test(data,u,w,st,src,mode,np.random.default_rng(1530+j),19999)
        obs[0]/=29
        null[:,0]/=29
        assert np.isfinite(null).all()
        for i,k in enumerate(['share_gap']+GENES):
            a=null[:,i]
            lo,mid,hi=np.quantile(a,[.025,.5,.975])
            lower=(1+(a<=obs[i]+1.e-10).sum())/(len(a)+1)
            higher=(1+(a>=obs[i]-1.e-10).sum())/(len(a)+1)
            rows.append([mode,k,obs[i],lo,mid,hi,lower,higher,frac])
    save(out/'sel153.tsv','condition metric estimate q025 q50 q975 lower_tail upper_tail accepted',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
