"""Timing vs late response. SCRATCH FEATURES REL OUT, same public M1 cache. One BLAS thread."""
from drive381 import *
def main(q,features,rel,out):
    r=sorted([u for u in subset(q,'exon',100,joint=True)if (rel/(u['asset']+'.json')).exists()],key=lambda u:u['asset'])
    r=[k for k in r if all(str(j)in json.load(open(q/'wavecache374'/(k['asset']+'.json')))['records']for j in (500,600,800))]
    m,g=np.unique(col(r,'mouse'),return_inverse=True)
    assert (len(r),len(m))==(227,94)
    w=np.array([np.bincount(v,minlength=len(m)) for v in np.random.default_rng(384120).integers(len(m),size=(4000,len(m)))])
    for u in r:
        z=json.load(open(rel/(u['asset']+'.json')))
        s=json.load(open(features/(u['asset']+'.json')))
        assert z['digest']==s['digest']
        u['spikes']=z['features'];u['old']=s['features']
    rows=[]
    for p in (500,600,800):
        for d in (0,1,2):
            z=[np.array(t['spikes'][str(p)][d])for t in r]
            a=np.array([t['old'][str(p)][d]for t in r])
            y=(a[:,-1]>=3).astype(float)
            tm=a[:,1]
            t=np.array([v[0]if len(v) else 999 for v in z])
            eligible=a[:,0]>0
            assert np.allclose(t[eligible],tm[eligible])
            for sel in (10,100):
                keep=(t<sel)&eligible
                for origin,span in [('none',0),('command',50),('first',50),('command',100),('first',100)]:
                    delay=np.zeros_like(t)if origin!='first'else t
                    n=np.array([(v<b+span-1e-8).sum()for v,b in zip(z,delay)])
                    if origin=='command'and span==100:assert np.all(n==a[:,0])
                    i,j=np.where(keep[:,None]&keep&(g[:,None]!=g)&(n[:,None]==n)&(t[:,None]+1e-8<t))
                    obs=np.unique(np.r_[i,j])
                    def group(h):
                        return np.bincount(g[i]*len(m)+g[j],h,minlength=len(m)**2).reshape(len(m),-1)
                    # Ordered comparisons. W counts mice with replacement, self pairs excluded.
                    def calc(x):return ((w@group(x))*w).sum(1)
                    v=y[i]-y[j];den=calc(np.ones(len(i)))
                    valid=den>0;dist=calc(v)[valid]/den[valid]
                    rows.append([p,d,sel,origin,span,keep.sum(),len(obs),len(np.unique(g[obs])),len(i),int(sum(v>0)),int(sum(v<0)),v.mean(),*np.quantile(dist,[.025,.975]),len(dist),int(sum(dist<0)),(t[j]-t[i]).mean(),(a[i,0]-a[j,0]).mean(),(a[i,3]-a[j,3]).mean(),(a[i,-1]-a[j,-1]).mean()])
    dump(out/'direction384.tsv','pA detector max_ms origin window responders used mice pairs earlier_only later_only difference lo hi valid below_zero delay early_count early_half final_count',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
