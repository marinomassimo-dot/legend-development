"""Mouse visual and motor cortex. VIS SCRATCH LOW OUT. Use a single BLAS thread."""
from read385 import *
from drive381 import subset
def m1(q,b):
    rows=sorted([u for u in subset(q,'exon',100,joint=True)if (b/(u['asset']+'.json')).exists()],key=lambda u:u['asset'])
    r=[k for k in rows if all(str(j)in json.load(open(q/'wavecache374'/(k['asset']+'.json')))['records']for j in (500,600,800))]
    m,g=np.unique([u['mouse']for u in r],return_inverse=True)
    assert (len(r),len(m))==(227,94)
    z=[{int(p):np.array(v)for p,v in json.load(open(b/(t['asset']+'.json')))['features'].items()}for t in r]
    return z,g
def run(vis,q,b,out):
    base=load(vis)
    assert len(base)==362
    scores=[];rows=[]
    for src,(data,g)in [('VIS',(base,np.arange(len(base)))),('M1',m1(q,b))]:
        size=g.max()+1
        gen=np.random.default_rng(385572)
        w=np.array([np.bincount(v,minlength=size)for v in gen.integers(size,size=(4000,size))],float)
        for d in (0,1,2):
            for delay in (10,100):
                for late in range(2,4 if src=='VIS'else 3):
                    for lock in (0,1):
                        panel=[]
                        for p in range(300,401,20):
                            ids=np.array([k for k,v in enumerate(data) if p in v])
                            a=np.stack([data[k][p][d]for k in ids])
                            t,c,y=a[:,0],a[:,1],a[:,late]
                            gg=g[ids]
                            keep=t<delay
                            eligible=keep.sum()>=30 and min(sum(keep&(y>=3)),sum(keep&(y<3)))>=10
                            i,j=np.where(keep[:,None]&keep&(gg[:,None]!=gg)&(t[:,None]+1e-8<t)&((c[:,None]==c)if lock else True))
                            involved=np.unique(np.r_[i,j])
                            v=(y[i]>=3).astype(float)-(y[j]>=3).astype(float)
                            delta=y[i]-y[j]
                            entry=[src,p,d,delay,500+(late==3)*400,lock,int(eligible),len(ids),int(sum(keep)),int(sum(keep&(y>=3))),len(involved),len(np.unique(gg[involved])),len(i)]
                            if not len(i):
                                rows.append([*entry]+['NA']*6+[0])
                                continue
                            ids2,h=np.unique(gg[involved],return_inverse=True)
                            weights=w[:,ids2]
                            mapping=np.searchsorted(ids2,gg)
                            def means(z):
                                n=len(ids2)
                                m=np.bincount(mapping[i]*n+mapping[j],z,minlength=n*n).reshape(n,n)
                                return ((weights@m)*weights).sum(1)
                            den=means(np.ones(len(i)))
                            den[den==0]=np.nan
                            bb=means(v)/den;aa=means(delta)/den
                            rows.append([*entry,v.mean(),*np.nanquantile(bb,[.025,.975]),delta.mean(),*np.nanquantile(aa,[.025,.975]),int(np.isfinite(bb).sum())])
                            panel.append([v.mean(),delta.mean(),bb,aa,int(eligible)])
                        if not panel:continue
                        for metric,j in [('pass',0),('events',1)]:
                            point=np.array([v[j]for v in panel]);draw=np.array([v[j+2]for v in panel]).mean(0)
                            draw=draw[np.isfinite(draw)]
                            ci=np.quantile(draw,[.025,.975])if len(draw)else ['NA','NA']
                            scores.append([src,d,delay,500+(late==3)*400,lock,metric,len(panel),sum(v[4]for v in panel),point.mean(),min(point),max(point),*ci,len(draw),sum(draw<0)])
    dump(out/'bydrive385.tsv','source pA detector onset late fixed_count eligible n first sustained used mice pairs diff low high diff_count lc hc valid',rows)
    dump(out/'transfer385.tsv','source detector onset late fixed_count outcome levels eligible diff min max low high valid below_zero',scores)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
