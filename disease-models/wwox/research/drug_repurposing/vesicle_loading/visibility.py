"""Illustrative sIPSC visibility stress test, 1-kHz signals. No animal or event estimation."""
from common import *
import itertools,sys,time
from functools import lru_cache
settings=list(itertools.product([4,8,12,16,24,32],[1,2,4,8],[.25,.5,.75],[25,40,55,70],[1,3,6],[0,.5]))
@lru_cache(None)
def kernel(n):
    t=np.arange(64)
    wave=np.exp(-t/4.5)-np.exp(-t/.6)
    wave/=wave.max()
    h=np.fft.rfft(wave,n)
    hz=np.fft.rfftfreq(n,1e-3)
    # Pass 15 to 150 Hz, cosine transitions to the reported stopbands.
    band=np.sin(np.clip((hz-5)/10,0,1)*np.pi/2)**2*np.cos(np.clip((hz-150)/50,0,1)*np.pi/2)**2
    return h,band
def generate(p,n,seed,length=8192):
    rate,mean,spread,peak,noise,disp=p
    rng=np.random.default_rng(seed)
    hit=rng.random((n,length))<rate/1000
    i,j=np.where(hit)
    total=1+rng.poisson(mean-1,len(j))
    # One shared latent event gain and heterogeneous unit contributions.
    cell=np.exp(disp*rng.standard_normal(n)-.5*disp**2)
    gain=np.exp(spread*rng.standard_normal(len(j))-.5*spread**2)*cell[i]*peak/mean
    offset=np.repeat(np.arange(len(j)),total)
    ves=rng.gamma(6,1/6,len(offset))
    u=rng.random(len(offset))
    q=np.bincount(offset,weights=ves,minlength=len(j))
    e=rng.random(len(j))
    white=rng.standard_normal((n,length))*noise
    return hit,q,e,offset,ves,u,gain,white
def signals(g,mode='ctl',f=1,sat=0):
    hit,q,e,offset,ves,u,gain,white=g
    x=np.zeros_like(white)
    if mode=='drop':v=q*(e<f)
    elif mode=='sites':v=np.bincount(offset,weights=ves*(u<f),minlength=len(q))
    elif mode=='cargo':v=q*f
    else:v=q
    # Relative occupancy model. At sat=0 the gain is linear.
    val=gain*v
    if sat:val=val*(1+50/sat)/(1+val/sat)
    if mode=='target':val*=f
    x[hit]=val
    h,band=kernel(x.shape[1])
    freq=np.fft.rfft(x,axis=1)*h+np.fft.rfft(white,axis=1)
    raw=np.fft.irfft(freq,axis=1)
    filt=np.fft.irfft(freq*band,axis=1)
    return raw,filt
def detect(raw,filt,fixed=None,window=5,times=False):
    sd=filt.std(axis=1)
    cuts=4*sd if fixed is None else fixed
    ok=(filt>cuts[:,None])&(filt>=np.roll(filt,-1,axis=1))&(filt>np.roll(filt,1,axis=1))
    ok[:,:64]=False;ok[:,-64:]=False
    i,j=np.where(ok)
    if window>1:
        z=np.arange(-window,window+1)
        keep=filt[i,j]>=filt[i[:,None],j[:,None]+z].max(1)
        i,j=i[keep],j[keep]
    base=raw[i[:,None],j[:,None]+np.arange(-12,-2)].mean(1)
    amp=raw[i[:,None],j[:,None]+np.arange(-1,3)].max(1)-base
    if times:
        good=amp>0
        return cuts,amp[good],(i[good]*raw.shape[1]+j[good])
    amp=amp[amp>0]
    return cuts,amp
def metric(amp,n,length):
    if not len(amp):return np.zeros(7)
    return np.r_[len(amp)/n/((length-128)/1000),np.mean(amp),np.quantile(amp,[.1,.25,.5,.75,.9])]
def score(z):
    ctl=np.array([10.3,57.3,20.828,31.768,47.054,68.79,93.678])
    q=np.log(np.maximum(z,.01)/ctl)
    return np.sqrt(np.mean(q[[1,3,4,5]]**2)),np.sqrt(np.mean(q[[0,1,3,4,5]]**2))
def scout(path,n):
    t=time.monotonic();rows=[]
    for i,p in enumerate(settings):
        g=generate(p,n,350000+i)
        raw,flt=signals(g)
        cut,y=detect(raw,flt)
        if i%100==0:
            _,z=detect(raw*.5,flt*.5)
            assert np.array_equal(y*.5,z)
            assert np.allclose(signals(g,'target',.5)[0],signals(g,'cargo',.5)[0])
        m=metric(y,*raw.shape)
        rows.append([i,*p,len(y),*m,*score(m)])
        if i%250==0:print(i,len(settings),round(time.monotonic()-t,1),flush=True)
    save(path/'scout.tsv','id rate sites spread height noise hetero n_events rate_obs mean q10 q25 q50 q75 q90 amplitude joint',rows)
if __name__=='__main__':scout(Path(sys.argv[1]),int(sys.argv[2]))
