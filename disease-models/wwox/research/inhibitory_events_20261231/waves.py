"""Template response in pA after projection off constant and slope, 0.2 ms bins."""
import numpy as np
from scipy.ndimage import maximum_filter1d
from functools import lru_cache
dt=.2
def pulse(t,rise=.55,decay=10.):
 assert decay>rise
 positive=np.maximum(t,0)
 tau=rise*decay/(decay-rise)*np.log(decay/rise)
 return (np.exp(-positive/decay)-np.exp(-positive/rise))/(np.exp(-tau/decay)-np.exp(-tau/rise))
@lru_cache(None)
def kernel(decay):
 t=np.arange(-15,46)*dt
 d=pulse(t,.55,decay);x=d-d.mean();s=t-t.mean();x-=s*(s@x)/(s@s)
 return x/(x@d)
def score(a,decay=10):
 k=kernel(decay)
 x=np.asarray(a,dtype='d')
 p=np.lib.stride_tricks.sliding_window_view(x,len(k),axis=-1)@k
 pad=[(0,0)]*(x.ndim-1)+[(15,45)]
 return np.pad(p,pad,constant_values=np.nan)
def calls(q):
 # first local maximum in a tie, avoid edges
 a=np.nan_to_num(q,nan=-np.inf)
 return np.where((a==maximum_filter1d(a,21,axis=-1))&(a>np.roll(a,1,axis=-1)),a,-np.inf)
def seg(k,l):return slice(round((k+100)/dt),round((l+100)/dt))
def noise(x):
 b=x[...,seg(-80,-20)]
 v=np.median(np.abs(b-np.median(b,axis=(-1,-2),keepdims=True)),axis=(-1,-2))/.67448975
 assert np.min(v)>0
 return v
def check():
 t=np.arange(-100,585,dt);x=t-350
 examples={'flat':np.full(len(x),230.),'linear':230.-x*.20,'pulse':pulse(x-90)*10,'offset':10*pulse(x-90)+235-.21*x}
 for decay in [5,10,20,50,100]:
    examples['decay'+str(decay)]=50*pulse(x,.55,decay)
 for kind,y in examples.items():
    for k in (5,10,20):
        wave=score(y,k)[seg(410,470)];amp=float(wave.max())
        if kind in ('flat','linear'):assert np.max(abs(wave))<1e-8
        if k==10 and kind in ('pulse','offset'):assert np.allclose(wave[150],10.,atol=.000001)
        yield dict(example=kind,template=k,high=round(amp,8),low=round(float(wave.min()),8),at90=round(float(wave[150]),8))
if __name__=='__main__':
 from slots import dump
 import sys
 dump(sys.argv[1],list(check()))
