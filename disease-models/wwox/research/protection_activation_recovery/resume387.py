"""Descriptive audit after seeing point contrasts. SCRATCH REL OUT. Reuse 384/374.
Classify terminal low excursion separately from a missing response under one rule."""
from drive381 import *
def main(q,rel,out):
    r=sorted([u for u in subset(q,'exon',100,joint=True)if (rel/(u['asset']+'.json')).exists()],key=lambda u:u['asset'])
    r=[k for k in r if all(str(j)in json.load(open(q/'wavecache374'/(k['asset']+'.json')))['records']for j in (500,600,800))]
    m,g=np.unique(col(r,'mouse'),return_inverse=True)
    assert (len(r),len(m))==(227,94)
    log=[]
    for p in (500,600,800):
        info=[]
        for t in r:
            z=json.load(open(rel/(t['asset']+'.json')))
            s=json.load(open(q/'wavecache374'/(t['asset']+'.json')))
            assert z['digest']==s['digest']
            f=s['records'][str(p)]['500']
            a=np.array([np.histogram(h,bins=np.arange(7)*100)[0]for h in z['features'][str(p)]])
            assert (a[:,-1]==f[:3]).all()
            info.append((a,f))
        a=np.array([x for x,v in info]);v=np.array([v for x,v in info])
        for d in (0,1,2):
            c=a[:,d,:]
            for k in (3,4):
                gap=(c[:,:k].sum(1)>0)&(c[:,k]==0)
                final=c[:,5]
                clock='silent'+str(k)
                for name,keep in [('all',gap),('unanimous',gap&np.all(a[:,:,k]==0,axis=1)),('persistent',gap&(final==0)),('resumed',gap&(final>0))]:
                    if not keep.any():continue
                    f=v[keep];h=final[keep]
                    log.append([p,d,clock,name,len(f),len(set(g[keep])),sum(h>0),sum(h>=3),sum(np.all(f[:,:3]==0,1)),sum(f[:,4]<10),sum(f[:,6]>-40),*np.quantile(f[:,6],[.1,.5,.9]),np.median(f[:,4])])
    dump(out/'resume387.tsv','pA detector gap subset cells mice any three silent3 max_prom_lt10 median_gt_neg40 v10 v50 v90 prom50',log)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
