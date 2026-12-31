"""Restrict matched alternatives to an explicit covariate radius and preserve distinct genes."""
from feature_null import *
def common(d,n):
    genes,p,m,f=setup_features(d);peers=np.setdiff1d(np.arange(len(genes)),p)
    dist,ids=cKDTree(f[peers]).query(f[p],k=50)
    write('feature_radius','feature nearest tenth fiftieth',[(genes[i],a[0],a[9],a[-1])for i,a in zip(p,dist)])
    rows=[]
    for rad in (.5,1.0,2.0):
        use=dist[:,9]<=rad;keep=p[use]
        v,c=score(m[keep].sum(0))
        choices=peers[ids[use,:10]]
        scores=[];balance=[]
        rng=np.random.default_rng(6928+int(rad*100))
        for st in range(0,n,512):
            num=min(n-st,512);k=len(keep)
            picked=choices[np.arange(k),rng.integers(10,size=(num,k))]
            for i in range(30):
                order=np.argsort(rng.random(picked.shape),axis=1)
                ranked=np.take_along_axis(picked,order,axis=1)
                si=np.argsort(ranked,axis=1,kind='stable')
                sortedv=np.take_along_axis(ranked,si,axis=1)
                a,b=np.where(np.diff(sortedv,axis=1)==0)
                if not len(a):break
                ids0=order[a,si[a,b+1]]
                picked[a,ids0]=choices[ids0,rng.integers(10,size=len(ids0))]
            else:raise ValueError('duplicate resolution failed')
            scores.append(np.stack(score(m[picked].sum(1)),1))
            balance.append((f[picked]-f[keep]).mean(1))
        z,signs=np.vstack(scores).T
        rows.append([rad,n,len(keep),v,c,np.median(z),np.quantile(z,.95),(z>=v).sum(),((z>=v)&(signs>=c)).sum(),*np.vstack(balance).mean(0)])
    write('common_features','radius draws genes observed positive median q95 ge joint dmean ddet dsd ddepth dstate',rows)
if __name__=='__main__':common(Path(sys.argv[1]),int(sys.argv[2]))
