"""Public M1 as off387. SCRATCH OFF REL OUT. Subsequent stronger file index is not elapsed time."""
from drive381 import *
def load(q,off,rel):
    r=sorted([u for u in subset(q,'exon',100,joint=True)if (rel/(u['asset']+'.json')).exists()],key=lambda u:u['asset'])
    r=[k for k in r if all(str(j)in json.load(open(q/'wavecache374'/(k['asset']+'.json')))['records']for j in (500,600,800))]
    m,g=np.unique(col(r,'mouse'),return_inverse=True)
    assert (len(r),len(m))==(227,94)
    for i,t in enumerate(r):
        z=json.load(open(rel/(t['asset']+'.json')))
        s=json.load(open(off/(t['asset']+'.json')))
        assert z['digest']==s['digest']
        t['series']=s['features']
        for p in (500,600,800):
            k=str(p)
            if t['series'][k]['valid']:assert z['features'][k]==t['series'][k]['series']
    return r,g
def report(q,off,rel,out):
    r,g=load(q,off,rel)
    log=[]
    for p in (500,600,800):
        for d in [1,0,2]:
            ix=[i for i,t in enumerate(r)if t['series'][str(p)]['valid']]
            vals=[]
            for i in ix:
                t=r[i]['series'][str(p)]
                s=np.array(t['series'][d])
                if not (s<400).any():continue
                gap=not np.any((s>=400)&(s<500))
                early=sum(s<100);late=sum(s>=500)
                curve=np.array(t['curve'])
                valid=(abs(curve)<=5)
                idx=np.where(valid[1:]&valid[:-1])[0]
                u=r[i]['series'].get(str(p+20),{})
                eligible=u.get('valid',False) and u['meta'][1]==t['meta'][1]+1 and abs(u['pre']-t['pre'])<=5
                follow=np.asarray(u['series'][d])if eligible else None
                vals.append([g[i],gap,early,late,t['window'][4][0],t['window'][5][0],t['meta'][0],t['post'],((idx[0]+2)*10 if len(idx)else np.nan),curve[-2:].mean(),curve.min()<-5,eligible,sum(follow<100)if eligible else np.nan,sum(follow>=500)if eligible else np.nan])
            y=np.array(vals,float)
            for mode,cond in [('all',np.ones(len(y),bool)),('quiet',y[:,1]>0),('active',y[:,1]==0),('late_silent',y[:,3]==0),('late_active',y[:,3]>=3)]:
                x=y[cond]
                if not len(x):continue
                h=x[x[:,11]==1]
                log.append([p,d,mode,len(ix),len(x),len(np.unique(x[:,0])),*np.median(x[:,2:6],axis=0),sum(x[:,4]>-40),sum(x[:,6]),sum(x[:,7]>0),sum(np.isfinite(x[:,8])),sum(x[:,8]<=50),np.nanmedian(x[:,8]),np.median(x[:,9]),sum(abs(x[:,9])<=5),sum(x[:,10]),len(h),sum(h[:,12]>=1),sum(h[:,12]>=3),sum(h[:,13]>=3)])
    dump(out/'offset387.tsv','pA detector type valid cells mice early late gapV endV gap_high clocks off_spike return20 by50 median_ms end_delta close undershoot subsequent next_response next_three next_late',log)
if __name__=='__main__':report(*map(Path,sys.argv[1:]))
