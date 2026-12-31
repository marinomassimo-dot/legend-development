"""Finite signed matching pursuit in score space. A diagnostic comparator."""
from detect import *
from waves import dt,kernel
from describe import summary
from collections import defaultdict
from functools import lru_cache
@lru_cache(None)
def response():
    lag=np.arange(-100,901)
    return pulse((lag[:,None]+np.arange(-15,46))*dt)@kernel(10)
def clean(x,th):
    assert x.ndim==2 and np.isfinite(x).all()
    z=x.copy()
    events=np.zeros(z.shape,dtype='i1')
    active=np.ones(z.shape,dtype=bool)
    rows=np.arange(len(x))
    k=response()
    assert x.shape[1]<=900
    for _ in range((x.shape[1]+10)//11):
        pick=np.argmax(np.where(active[rows],np.abs(z[rows]),-np.inf),axis=1)
        keep=active[rows,pick]&(np.abs(z[rows,pick])>th[rows])
        rows=rows[keep];pick=pick[keep]
        if len(rows)==0:break
        amp=z[rows,pick].copy()
        events[rows,pick]=np.sign(amp)
        lags=np.arange(z.shape[1])[None,:]-pick[:,None]
        z[rows]-=k[np.maximum(lags+100,0)]*amp[:,None]
        active[rows]&=np.abs(lags)>10
    assert not np.any(active & (np.abs(z)>th[:,None]))
    return events
def check():
    t=np.arange(-100,585,dt)
    signal=score(pulse(t-420))
    r=response()
    assert abs(r[100]-1)<1e-8 and r[0]==0
    assert np.allclose(signal[seg(400,570)],r[:850])
    for m in (-1,1):
        a=clean(m*signal[None,seg(400,570)],np.array([.02]))
        assert (a!=0).sum()==1 and a[0,100]==m
def clip(q,sd,lo,hi):
    u=q[...,seg(lo-10,hi+10)]
    n=u.shape[-1]
    th=np.broadcast_to(sd,u.shape[:-1]).ravel()*4
    m=clean(u.reshape(-1,n),th).reshape(u.shape)
    return m[...,50:-50]
def evaluate(s,p,sd):
    out={}
    for key,source,l,h in [('base',s,-80,-20),('gap',s,410,470),('far',s,490,550),('first',s,.4,6),('last',s,350.4,356),('recover',p,.4,6)]:
        a=clip(source,sd,l,h)
        for tag,sign in [('pos',1),('neg',-1)]:
            v=(a==sign).sum(axis=-1)
            out[tag,key]=np.minimum(v,1) if key in ['first','last','recover'] else v
    for tag in ['pos','neg']:
        for k in ['gap','far']:out[tag,k+'_adj']=out[tag,k]-out[tag,'base']
    return out
def observed(out):
    data=[];g=defaultdict(list)
    for meta,a,b in recordings(False):
        if not meta['primary']:continue
        s,p,sd=estimate(a,b,10)
        for (sign,key),v in evaluate(s,p,sd).items():
            m=contrasts(v.mean(axis=0))
            data.append(dict(**meta,sign=sign,window=key,**dict(zip(names,np.round(m,8)))))
            for k,val in zip(names,m):g[meta['hold'],sign,key,k].append(val)
    dump(out/'clean.tsv',data)
    dump(out/'clean_summary.tsv',[dict(hold=h,sign=t,window=w,route=r,**summary(x))for (h,t,w,r),x in g.items()])
def simulate(meta,a,b):
    s,p,sd=estimate(a,b,10);n=len(a);i=seg(420,420).start
    x=np.lib.stride_tricks.sliding_window_view(s[:,0,:],201,axis=-1)[:,i-50:i-50+101:5].reshape(-1,201)
    t=np.arange(-50,151)*dt
    assert len(x)==21*n
    th=np.full(len(x),sd[0]*4)
    baseline=clean(x,th)
    for rise,decay in [(.55,10),(.25,5),(1.5,20)]:
        fulltime=np.arange(a.shape[-1])*dt-100
        for delay in [-1,0,2,3,5,8,12,20]:
            z=pulse(fulltime-420,rise,decay)
            if delay>=0:z+=pulse(fulltime-420-delay,rise,decay)
            v=score(z,10)[i-50:i+151]
            end=max(delay,0)
            zone=(t>=-6.01)&(t<=end+6.01)
            near1=np.abs(t)<1.61;near2=np.abs(t-end)<1.61;union=near1|near2
            def two(m):
                return m[:,near1].any(axis=1)&m[:,near2].any(axis=1)&(m[:,union].sum(axis=1)>=2)
            for mag in (3,5,8,12,20):
                for sign in (-1,1):
                    q=clean(x+sign*mag*v,th)
                    pos=(q==sign);old=(baseline==sign)
                    gain=two(pos)&(pos[:,union].sum(axis=1)-old[:,union].sum(axis=1)>=2)
                    diff=lambda s:((q[:,zone]==s).sum()-(baseline[:,zone]==s).sum())/len(q)
                    hit=(pos[:,near1].any(axis=1)&~old[:,near1].any(axis=1))
                    yield dict(pair=meta['pair'],n=n,jobs=len(q),sign=sign,rise=rise,decay=decay,delay=delay,amp=mag,new=round(hit.mean(),8),strict=round(gain.mean(),8),same=round(diff(sign),8),opposite=round(diff(-sign),8))
def run(out):
    check();observed(out)
    data=[];g=defaultdict(list)
    for meta,a,b in recordings(False):
        if not meta['primary']or meta['hold']!=-55:continue
        for r in simulate(meta,a,b):
            data.append(r)
            for k in ['new','strict','same','opposite']:g[r['sign'],r['rise'],r['delay'],r['amp'],k].append(r[k])
        print(meta['pair'],flush=True)
    dump(out/'clean_jobs.tsv',data)
    dump(out/'clean_jobs_summary.tsv',[dict(sign=s,rise=r,delay=d,amp=m,key=k,**summary(x))for (s,r,d,m,k),x in g.items()])
if __name__=='__main__':run(Path(sys.argv[1]))
