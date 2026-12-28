"""State and latency checks in aggregate. Same DANDI sample as evoked.py."""
from trajectory import *
from evoked import axis


def window(f,state,k,part,mode):
    t=f['start']
    g=f['condition']==state
    x=t[g]
    where=(t-min(x))/(max(x)-min(x))
    if mode=='stationary':g&=~f['running']
    elif mode=='pre':g&=f['pre']==0
    return np.flatnonzero(g&f['valid']&(f['current']==k)&
                          ((where<1/part) if part>0 else (where>=1+1/part)))


def time_ref(d,out):
    rows=[]
    for mode in ('stationary','pre','all'):
        for part in (3,2,4):
            res=[]
            for f in d:
                pair=pick(f,mode,'recovery')
                if pair is None:continue
                k=f['current'][pair[0][0]]
                idx=[window(f,s,k,v,mode) for s,v in [('awake',part),('awake',-part),('recovery',-part)]]
                n=min(map(len,idx))//2*2
                if n<10:continue
                res.append([n,*np.concatenate([metric(f['ep'][even(x,n)])[1:] for x in idx])])
            n,a,b,c,e,h,j=np.array(res).T
            for ref,x,y in [('first',a,b),('last',c,e)]:
                ok=(x>0)&(y>0)
                q=j[ok]/y[ok]-h[ok]/x[ok]
                rows.append([mode,part,ref,len(n),int(sum(n)),*map(np.median,(x,h,y,j,h-x,j-y)),
                             sum(h<x),sum(j<y),sum(ok),sum(q<0),np.median(q) if len(q) else 'NA'])
    save(out/'localref.tsv','mask divisions reference mice trials_each early_ref early_test late_ref late_test diff_early diff_late lower_early lower_late usable lower_late_fraction median_gap',rows)


def projections(f,a,b):
    # Independent awake template. Within each test trial, use one channel set to choose a lag.
    trials=f['ep'].astype(float)
    cols=np.arange(trials.shape[1])
    offsets=np.arange(-40,41,4)
    start=(axis>=120)&(axis<240)
    ind=np.flatnonzero(start)
    proj=[]
    for col in (0,1):
        for fold in (0,1):
            template=trials[a[fold::2]].mean(0)[:,start]
            test=np.concatenate([a[1-fold::2],b[1-fold::2]])
            y=trials[test]
            metric_rows=[]
            for base in (0,-420):
                for flag in (col,1-col):
                    sel=cols%2==flag
                    x=template[sel]
                    x=x-x.mean(0)
                    assert np.sum(x*x)>0
                    # Spatial mean of x is zero at each time point.
                    v=y[:,sel]
                    table=np.stack([np.einsum('tij,ij->t',v[:,:,ind+(lag+base)//2],x) for lag in offsets],axis=1)
                    if flag==col:
                        choice=table.argmax(1)
                    else:
                        table/=np.sum(x*x)
                        metric_rows.extend([table[:,len(offsets)//2],table[np.arange(len(test)),choice]])
            proj.append(np.array(metric_rows).reshape(4,2,-1).mean(2))
    return np.mean(proj,0)


def timing(d,out):
    rows=[]
    for test in ('isoflurane','recovery'):
        for mode in ('stationary','pre','all'):
            pairs=[(f,pick(f,mode,test)) for f in d]
            res=[projections(f,*p) for f,p in pairs if p is not None]
            x=np.stack(res)
            a,b,c,e=x.transpose(1,0,2)
            correction=(b-a)-(e-c)
            for i,s in enumerate(['awake',test]):
                rows.append([test,mode,s,len(res),*map(np.median,(a[:,i],b[:,i],b[:,i]-a[:,i],
                    c[:,i],e[:,i],e[:,i]-c[:,i],correction[:,i])),sum(correction[:,i]>0),
                    sum((b-e)[:,1]<(b-e)[:,0])])
    save(out/'align.tsv','pair mask state mice fixed aligned gain sham_fixed sham_aligned sham_gain adjusted positive lower_test_after_sham',rows)


if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    d=list(samples(cache))
    time_ref(d,out)
    timing(d,out)
