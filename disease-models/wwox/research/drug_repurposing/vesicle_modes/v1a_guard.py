"""Empirical challenges around gene matching and source selection. Not causal P values."""
from v1a import *
from scipy.spatial import cKDTree
def generate(d,base,c):
    a=loadsum(d);mask=np.isin(a['group'],['WWOX','control'])
    with h5py.File(d/'tian'/'tian_2021_crispri.h5ad','r')as h:
        names=h['var/_index'][:].astype(str)
        x=mat(h['X'],tuple(h['X'].attrs['shape'][::-1]))
        y=x[:,mask].toarray().astype(float)
        eligible=set(names[x.getnnz(axis=1)>=100])
    with gzip.open(c/'v1a.tsv.gz','rt') as f:
        it=csv.reader(f,delimiter='\t');labs=next(it)[2:];t=list(it)
    b=np.array(['i1' in x for x in labs]);r=np.array([x.endswith('-Ab')for x in labs])
    h=Counter(a[1] for a in t)
    u=[z for z in t if h[z[1]]==1 and z[1]]
    g=np.array([z[1]for z in u]);q=np.array([z[2:]for z in u],float)
    ix=[i for i,k in enumerate(g)if k in eligible and k not in ('WWOX','ATP6V1A') and q[i,~r&~b].mean()>=0]
    g=g[ix];q=q[ix][:,~r];b=b[~r]
    assert len(g)==12070
    cpm=q[:,~b].mean(1);sd=q[:,~b].std(1)
    labels=np.array([np.isin(np.arange(10),v)for v in combinations(range(10),5)])
    def score(i):return (q[:,i].mean(1)-q[:,~i].mean(1))/np.maximum(np.sqrt((q[:,i].var(1,ddof=1)+q[:,~i].var(1,ddof=1))/5),1e-8)
    orders=np.array([np.argsort(score(i),kind='stable')for i in labels])
    actual=np.flatnonzero((labels==b).all(1))[0]
    m={k:i for i,k in enumerate(names)}
    x=np.log2(1+y[[m[k]for k in g]]*1e4/a['UMI'][mask])
    groups=strat(a,mask,cuts(a)['lane'])
    w=setup(x.T,groups)[0]
    n,labs,z,tr,wt,loss=next(carrier.data(base));assert n=='human_W15'
    ref=[i for i,k in enumerate(labs)if k.startswith(wt)]
    ko=[i for i,k in enumerate(labs)if k.startswith(loss)]
    assert len(ref)==2 and len(ko)==4
    org=np.array([z[k][ref+ko]if k in z and min(z[k][ref+ko])>0 else np.full(6,np.nan)for k in g])
    org=np.log2(org)
    ctr=a['group'][mask]=='control'
    return orders,actual,cpm,sd,g,x[:,ctr].mean(1),x[:,ctr].std(1),w@x.T,org
def apply(d,base,c):
    orders,i,mu,sd,g,mean,sdev,t,org=generate(d,base,c)
    combos=np.array([np.isin(np.arange(6),v)for v in combinations(range(6),2)])
    delta=np.array([org[:,~k].mean(1)-org[:,k].mean(1)for k in combos])
    row=[];random=[];detail=[]
    for size in (25,100,250):
        high=orders[:,-size:];low=orders[:,:size]
        assert set(g[np.r_[high[i],low[i]]])=={r['symbol']for r in tsv('v1a_features.tsv')if int(r['size'])==size}
        for j,(tag,x,p,v) in enumerate([('guide1',t[0],mean,sdev),('guide2',t[1],mean,sdev),('joint',t[2],mean,sdev),('org',delta[0],org[:,:2].mean(1),org[:,:2].std(1))]):
            allscores=np.nanmean(x[high],axis=1)-np.nanmean(x[low],axis=1)
            y=allscores[i]
            orgtail=None
            if tag=='org':
                z=np.nanmean(delta[:,high[i]],axis=1)-np.nanmean(delta[:,low[i]],axis=1)
                orgtail=sum(z>=y-1e-10)
            row.append([size,tag,y,sum(allscores>=y-1e-10),len(allscores),orgtail])
            keep=np.isfinite(x)
            h=high[i][keep[high[i]]];l=low[i][keep[low[i]]];tgt=np.r_[h,l]
            candidates=np.setdiff1d(np.flatnonzero(keep),tgt)
            for extend in [False,True]:
                raw=[mu,sd,p,v]+([abs(x)]if extend else [])
                features=np.stack([rankdata(k,nan_policy='omit')/np.isfinite(k).sum() for k in raw],axis=1)
                dist,idx=cKDTree(features[candidates]).query(features[tgt],k=20)
                peers=candidates[idx];rng=np.random.default_rng(5010000+j*101+size)
                sims=[];unique=[]
                for b in range(40):
                    k=peers[np.arange(len(tgt)),rng.integers(20,size=(500,len(tgt)))]
                    sims.extend(x[k[:,:len(h)]].mean(1)-x[k[:,len(h):]].mean(1))
                    unique.extend(1+(np.diff(np.sort(k,axis=1),axis=1)!=0).sum(1))
                sims=np.array(sims)
                random.append([size,tag,int(extend),len(h),len(l),len(candidates),y,np.median(dist[:,-1]),np.mean(unique),np.median(sims),np.quantile(sims,.95),len(sims),sum(sims>=y)])
                for n,k in enumerate(raw):
                    detail.append([size,tag,int(extend),n,np.mean(k[tgt]),np.mean(k[peers]),np.median(abs(features[tgt,n,None]-features[peers,n]))])
    write('v1a_controls','size group score sourceAsHigh sourceTotal organoidAsHighOf15',row)
    write('v1a_neighbours','size group magnitude up down choices score radius20 distinct median q95 draws asHigh',random)
    write('v1a_distance','size group magnitude variable selected peer medianRankGap',detail)
if __name__=='__main__':apply(*map(Path,sys.argv[1:]))
