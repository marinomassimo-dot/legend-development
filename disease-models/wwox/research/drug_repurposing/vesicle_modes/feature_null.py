"""Same 20 contrasts reused. External expression-matching excludes all WWOX and reference rows."""
from split_ref import *
from scipy.spatial import cKDTree
def setup_features(d):
    t=d/'tian';a=loadsum(d)
    ctrl=a['group']=='control';w=a['group']=='WWOX'
    other=~(ctrl|w)
    with h5py.File(t/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
    sub=x[:,ctrl]
    q=(sub.getnnz(1)>=40)&~np.isin(names,list(set(a['group'])))
    selected=names[q];panel=np.flatnonzero(np.isin(selected,measures(a)));assert len(panel)==86
    controls=sub[q].toarray()*1e6/a['UMI'][ctrl][None,:]
    scale=np.std(controls,1,ddof=1)
    now=ctrl|w;y=x[q][:,now].toarray()*1e6/a['UMI'][now][None,:]/scale[:,None]
    def val(labels):
        pick=np.isin(a['guide'][now],labels);lane=a['lane'][now]
        return np.mean([y[:,pick&(lane==i)].mean(1)for i in range(1,5)],0)
    labs=sorted(set(a['guide'][ctrl]))
    z1=val(['WWOX_i3']);z2=val(['WWOX_i4'])
    s=np.stack([[z1-val(j),z2-val(list(set(labs)-set(j)))]for j in combinations(labs,3)])
    # Sufficient statistics for cosine, selection covariates in separate profiles.
    m=np.stack([s[:,0]*s[:,1],s[:,0]**2,s[:,1]**2],2).transpose(1,0,2)
    a0=x[q][:,other].tocsr()
    u=a['UMI'][other];det=a0.getnnz(1)/len(u)
    state=np.log1p(a['struct'][other]*1e4/u)-np.log1p(a['early'][other]*1e4/u)
    mu=(a0@(1e6/u))/len(u);ss=a0.power(2)@((1e6/u)**2)/len(u)
    sd=np.sqrt(np.maximum(0,ss-mu**2))
    def corr(b):
        return (a0@((b-b.mean())/b.std()*1e6/u))/len(u)/sd
    f=np.stack([np.log(mu),np.arcsin(np.sqrt(det)),np.log(sd),corr(np.log(u)),corr(state)],1)
    assert np.isfinite(f).all()
    return selected,panel,m,(f-f.mean(0))/f.std(0)
def score(v):
    c=v[...,0]/np.sqrt(v[...,1]*v[...,2])
    return np.median(c,axis=-1),np.sum(c>0,axis=-1)
def collect(d,n):
    genes,p,m,f=setup_features(d);base=m[p].sum(0)
    v,k=score(base)
    assert abs(v-.09758984283)<1e-8 and k==20
    groups=dict(modules)
    groups.update(Pump=' '.join(g for g in genes[p]if g.startswith('ATP6')),signal='HCN1 HCN2 HCN3 HCN4 PRKACA PRKAR1A ADCY1 ADCY5 PDE4B PDE4D',selected='HCN1 ATP6V1A',earlytests=' '.join(modules.get(h,h)for h in initial[1:]))
    omit=[]
    for h,u in list(groups.items())+[(g,g)for g in genes[p]]:
        ids=p[np.isin(genes[p],u.split())]
        if len(ids)==0:continue
        z,c=score(base-m[ids].sum(0));one,nn=score(m[ids].sum(0))
        omit.append([h,len(ids),z,c,one,nn])
    write('feature_omit','omit n remaining positive alone positive_alone',omit)
    peer=np.setdiff1d(np.arange(len(genes)),p)
    rows=[];cal=[]
    for size in [2,5]:
        rng=np.random.default_rng(4113+size)
        dist,ind=cKDTree(f[peer,:size]).query(f[p,:size],k=50)
        pool=peer[ind]
        scores=[];dif=[];tries=0
        for start in range(0,n,512):
            count=min(n-start,512)
            choice=pool[np.arange(len(p)),rng.integers(50,size=(count,len(p)))]
            # Resolve duplicate selections in random order so panel index does not set priority.
            for j in range(30):
                order=np.argsort(rng.random(choice.shape),axis=1)
                ranked=np.take_along_axis(choice,order,axis=1)
                si=np.argsort(ranked,axis=1,kind='stable')
                sortedv=np.take_along_axis(ranked,si,axis=1)
                a,b=np.where(np.diff(sortedv,axis=1)==0)
                if not len(a):break
                ids=order[a,si[a,b+1]]
                choice[a,ids]=pool[ids,rng.integers(50,size=len(ids))]
                tries+=len(a)
            else:raise ValueError('duplicate resolution failed')
            d1,d2=score(m[choice].sum(1));scores.append(np.stack([d1,d2],1))
            dif.append(np.mean(f[choice]-f[p],axis=1))
        z,r=np.vstack(scores).T
        dev=np.vstack(dif)
        rows.append([size,n,len(p),len(peer),len(np.unique(pool)),v,k,np.median(z),np.quantile(z,.95),(z>=v).sum(),((z>=v)&(r>=k)).sum(),(r>=k).sum(),np.median(dist),np.max(dist),tries])
        for name,val in zip(['mean','det','sd','depth','state'],dev.T):
            cal.append([size,name,val.mean(),np.quantile(abs(val),.95)])
        print(size,rows[-1],flush=True)
    write('feature_null','dimensions draws panel possible used observed positive median q95 ge joint sign median_distance max_distance repeats',rows)
    write('feature_balance','dimensions covariate mean standardized_abs95',cal)
if __name__=='__main__':collect(Path(sys.argv[1]),int(sys.argv[2]))
