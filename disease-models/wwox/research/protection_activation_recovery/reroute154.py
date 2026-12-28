"""Reapply all ten cortical overlap checks after conditional PV label permutation."""
from identity150 import profiles,bysource,GENES,sys,Path,save,np,match

def stratum(sel,cat,d):
    q=np.searchsorted(np.quantile(d[sel],np.arange(1,5)/5),d[sel])
    code=np.full(len(sel),-1)
    code[sel]=np.unique(np.c_[cat[sel],q],axis=0,return_inverse=True)[1].ravel()
    return code

def run(cache,aux,out):
    a,u,d,src,lit,cat,state,ctx,exc,inh,pv,ids,groups=profiles(cache,aux)
    assay=np.column_stack([a[g]*1.e6/d for g in GENES])
    masks=[groups['annotation'],groups['two'],groups['annotation']&groups['two'],ctx&exc,groups['pyr']]
    rules=[stratum(sel,m,d) for sel in masks for m in (state,state[:,[0,1,4,5]])]
    keys=set.intersection(*(set(bysource(sel,u,d,m,src,assay)[1])
                            for sel in masks for m in (state,state[:,[0,1,4,5]])))
    assert len(keys)==29
    ix,w,st=match(masks[0],5,u,d,state)
    print("PV overlap with two excitatory gates",*[int(m[ix].sum()) for m in masks[3:]])
    genes=['share_gap']+GENES
    yy=np.column_stack([masks[1],assay])
    rng=np.random.default_rng(154)
    num=19999
    total=np.zeros((num+1,3,len(genes)))
    included=np.zeros(num+1,dtype=int)
    pool=0
    for s in np.unique(src[ix]):
        idx=ix[src[ix]==s]
        # All other profiles keep original labels, including incomplete original strata.
        # An annotated PV profile can meet the transcript-only excitatory definition.
        # Recompute that rule with the same reassignment, exactly once per profile.
        fixed=True
        checks=[]
        for code in rules:
            valid=(src==s)&(code>=0)
            present=np.unique(code[valid])
            choices=[]
            free=False
            for k in present:
                var=np.flatnonzero(code[idx]==k)
                other=np.setdiff1d(np.flatnonzero(valid&(code==k)),idx)
                need=np.setdiff1d(np.arange(3),u[other])
                if not len(need):
                    free=True
                    break
                if len(var)>=len(need):choices.append((var,need))
            if not free:
                if not choices:fixed=False;break
                checks.append(choices)
        if not fixed:
            assert s not in keys
            continue
        pool+=1
        den=sum(w[idx0] for idx0 in np.flatnonzero((src[ix]==s)&(u[ix]==0)))
        weight=w[src[ix]==s]/den
        parts=[np.flatnonzero(st[src[ix]==s]==k) for k in np.unique(st[src[ix]==s])]
        for first in range(0,num+1,500):
            stop=min(num+1,first+500)
            slots=np.broadcast_to(np.arange(len(idx)),(stop-first,len(idx))).copy()
            for v in parts:
                slots[:,v]=v[rng.random((stop-first,len(v))).argsort(axis=1)]
            if first==0:slots[0]=np.arange(len(idx))
            assigned=np.empty_like(slots)
            np.put_along_axis(assigned,slots,np.broadcast_to(u[idx],slots.shape),axis=1)
            keep=np.ones(stop-first,bool)
            for checks_for_rule in checks:
                ok=np.zeros(stop-first,bool)
                for pos,need in checks_for_rule:
                    ok|=np.logical_and.reduce([(assigned[:,pos]==k).any(axis=1) for k in need])
                keep&=ok
            if first==0:assert bool(keep[0])==(s in keys)
            active=np.flatnonzero(keep)
            if not len(active):continue
            included[active+first]+=1
            for j in range(3):
                v=u[idx]==j
                vals=yy[idx[slots[active][:,v]]]
                total[active+first,j]+=np.einsum('ijk,j->ik',vals,weight[v])
    assert included[0]==29 and included.min()>0
    z=total/included[:,None,None]
    c=z[:,1:].mean(axis=1)
    stats=np.c_[included,z[:,0,0]-c[:,0],z[:,0,1:]/c[:,1:]]
    assert np.isfinite(stats).all() and abs(stats[0,1]-.235624)<1.e-6
    rows=[]
    for i,k in enumerate(['animals']+genes):
        obs=stats[0,i]
        x=stats[1:,i]
        rows.append([k,pool,obs,*np.quantile(x,[.025,.5,.975]),
                     (1+sum(x<=obs+1.e-10))/(num+1),(1+sum(x>=obs-1.e-10))/(num+1)])
    save(out/'reroute154.tsv','metric candidate_sources observed q025 median q975 lower upper',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
