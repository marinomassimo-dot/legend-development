"""Exact-support sensitivity in the existing cohort, public aggregate results.
Usage: python3 size186.py MOSAIC OUT SCRATCH. Needs study185-main.npz.
"""
from comp186 import *

def designs(names):
    # At most three extra axes: power disappears quickly in 28 SST profiles.
    combos=[k for size in range(4) for k in itertools.combinations(range(len(names)),size)]
    title=['+'.join(names[j] for j in c) or 'base' for c in combos]
    flags=np.array([sum(2**j for j in c) for c in combos],dtype=int)
    return title,flags

def compute(t,tag,d,meta,cat,v,bits,flags,bins):
    # Each target row represents its share of a stratum. Sum weights equal
    # min(n_target,n_non,n_safe) even when several targets share a stratum.
    ok=(tag==t)|(tag<4)
    count=int(meta[:,0].max())+1
    q=np.zeros(len(d),np.int64)
    for pv in (True,False):
        use=ok&(cat==pv)
        q[use]=np.searchsorted(np.quantile(d[use],np.arange(1,bins)/bins),d[use])
    code=meta[:,0].astype(np.int64)
    for y in (meta[:,1],meta[:,2],cat,q):
        code=code*(int(y.max())+1)+y
    order=np.flatnonzero(ok)
    order=order[np.argsort(code[order])]
    ident=code[order]
    rows=np.flatnonzero(tag==t)
    begin=np.searchsorted(ident,code[rows])
    end=np.searchsorted(ident,code[rows],side='right')
    size=(len(flags),2,count)
    mass=np.zeros(size)
    num=np.zeros(size+(3,v.shape[1]))
    cells=np.zeros(size,int)
    for j,left,right in zip(rows,begin,end):
        k=order[left:right]
        arm=np.where(tag[k]==t,0,tag[k]-1)
        if not (1 in arm and 2 in arm):continue
        pos=0 if cat[j] else 1
        src=meta[j,0]
        shared=(flags[:,None]&(bits[j]^bits[k]))==0
        data=tuple(shared[:,arm==a] for a in range(3))
        ns=np.stack([m.sum(axis=1) for m in data],axis=1)
        w=ns.min(1)/ns[:,0]
        cells[:,pos,src]+=w>0
        mass[:,pos,src]+=w
        num[:,pos,src,0]+=w[:,None]*v[j]
        for a in [1,2]:
            num[:,pos,src,a]+=(w/np.maximum(ns[:,a],1))[:,None]*(data[a]@v[k[arm==a]])
    both=(mass>0).all(axis=1)
    n=both.sum(axis=1)
    nc=(cells*both[:,None,:]).sum(axis=2)
    num*=np.divide(both[:,None,:],mass,out=np.zeros_like(mass),where=mass>0)[...,None,None]
    x=num.sum(axis=2)
    with np.errstate(divide='ignore',invalid='ignore'):
        f=2*x[:,:,0]/(x[:,:,1]+x[:,:,2])
        y=f[:,0]/f[:,1]
        z=np.column_stack([n,nc,f[:,0,0],f[:,1,0],f[:,0,1]/f[:,0,2],f[:,1,1]/f[:,1,2],
                            y[:,1]/y[:,2],y[:,3],y[:,4],np.max(y[:,3:5],axis=1)])
    return z

def run(cache,out,tmp):
    start=time.monotonic()
    names,tag,d,meta,gu,cat,v,a,choices=readset(cache)
    target=names.index('Wwox')
    title,flags=designs(list(choices))
    bitfield=sum((1<<j)*m.astype(int) for j,m in enumerate(choices.values()))
    z=np.load(tmp/'study185-main.npz')
    labels=z['ids']
    n=labels[labels[:,0]==target,1:]
    ids=labels[np.all((labels[:,1:]>=.75*n)&(labels[:,1:]<=1.25*n),axis=1),0]
    ids=[target]+sorted(set(ids)-{target})
    assert len(ids)==426
    assert MARKERS[:5]==['Wwox','Ckb','Ckmt1','Kcnj11','Abcc8']
    control=np.flatnonzero(tag<4)
    header='bins axes mice pv sst w_pv w_sst ck_pv ck_sst kinase kcnj11 abcc8 max_channel background_ge3 background_ge12 k_ge12 ch_le12 joint12'
    results=[]
    for bins,label in [(5,'main'),(3,'low'),(10,'high')]:
        table=[]
        for j,t in enumerate(ids):
            ix=np.r_[np.flatnonzero(tag==t),control]
            y=compute(t,tag[ix],d[ix],meta[ix],cat[ix],v[ix,:5],bitfield[ix],flags,bins)
            if j<5 or j%50==0:
                tests=range(len(flags)) if not j else [0]
                for h in tests:
                    mm=np.c_[meta[ix],bitfield[ix]&flags[h]]
                    c=design(t,tag[ix],d[ix],mm,cat[ix],bins)
                    if c is None:
                        assert y[h,0]<3
                        continue
                    m,it=c
                    f=one(v[ix],it)
                    ss=np.array([len(m),*[np.sum(arm==0) for i,w,s,arm,k in it],
                                f[0,0],f[1,0],f[0,1]/f[0,2],f[1,1]/f[1,2],
                                f[2,1]/f[2,2],f[2,3],f[2,4],np.max(f[2,3:5])])
                    assert np.allclose(y[h],ss,equal_nan=True),(j,h,y[h],ss)
            table.append(y)
            if j%100==0:print(bins,j,round(time.monotonic()-start,1),flush=True)
        tab=np.stack(table)
        np.savez_compressed(tmp/('size186-'+label+'.npz'),v=tab,ids=ids)
        for k,r in enumerate(tab[0]):
            bg=tab[1:,k]
            ok=np.isfinite(bg).all(1)&(bg[:,7:]>0).all(1)
            use=ok&(bg[:,0]>=12)
            ge=bg[:,7]>=r[7]
            le=bg[:,10]<=r[10]
            results.append([bins,title[k],*[x if np.isfinite(x) else 'NA' for x in r],
                            sum(ok&(bg[:,0]>=3)),sum(use),sum(use&ge),sum(use&le),sum(use&ge&le)])
        save(out/'size186.tsv',header,results)
    print('done',len(results),round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
