"""Numerical spot photometry on one public TIRF field. No image or individual trace redistributed."""
from tools_vt import *
import numpy as np,tifffile
from scipy import ndimage as nd
from scipy.spatial import cKDTree
def shifts(stack):
    def fft(x):
        y=x[12:-12,12:-12].astype(float)
        return np.fft.rfft2(y-nd.gaussian_filter(y,4))
    ref=fft(stack[:40].mean(0)).conj()
    off=[]
    for im in stack:
        c=np.fft.fftshift(np.fft.irfft2(ref*fft(im)).real)[238:251,238:251]
        i,j=np.unravel_index(c.argmax(),c.shape)
        assert i*j>0 and max(i,j)<12
        def frac(u,v,w):return .5*(u-w)/(u+w-2*v)
        off.append([i-6+frac(*c[i-1:i+2,j]),j-6+frac(*c[i,j-1:j+2])])
    return np.array(off)
def find(img):
    s=nd.gaussian_filter(img,.68)-nd.gaussian_filter(img,2.4)
    i,j=np.where((s==nd.maximum_filter(s,5))&(s>20))
    ok=(i>10)&(j>10)&(i<501)&(j<501)
    xy=np.array([i[ok],j[ok]]).T
    dist=cKDTree(xy).query(xy,k=2)[0][:,1]
    return xy,s[tuple(xy.T)],dist
def phot(stack,offset,xy):
    # Mean in 3x3 square minus local square perimeter, at positions defined in first baseline.
    def take(frame,ij):
        return nd.map_coordinates(frame,ij.T,order=1,prefilter=False)
    y=[];z=[];raw=[]
    for v,shift in zip(stack,offset):
        x=v.astype(float)
        center=nd.uniform_filter(x,3)
        outer=(nd.uniform_filter(x,9)*81-nd.uniform_filter(x,5)*25)/56.
        raw.append(take(center,xy+shift))
        y.append(raw[-1]-take(outer,xy+shift))
        z.append(take(center-outer,xy))
    return np.array(y).T,np.array(z).T,np.array(raw).T
def prep(d):
    f=d/'kinetics.tif'
    assert sha(f)=='40ea221a6b41100d9c40d57378669f61c9cea1e1cd24f08952f9793320b8044a'
    st=tifffile.memmap(f,mode='r')
    assert st.shape==(600,512,512)
    sh=shifts(st);u=np.arange(600)
    write('movie_shift','frame seconds dy dx zeros p50',[(k,k*3,*sh[k],(v==0).sum(),np.median(v))for k,v in enumerate(st)])
    # Time-average for alternative detection only. Sample the global projection with offsets.
    idx=np.indices((512,512)).reshape(2,-1).T
    allmean=sum(nd.map_coordinates(im.astype(float),(idx+q).T,order=1,prefilter=False) for im,q in zip(st,sh))/len(st)
    a,b,c=find(st[:40].mean(0))
    x,y,z=find(allmean.reshape((512,512)))
    both=np.vstack([a,x]);pre=np.arange(len(both))<len(a)
    out=dict(drift=sh,pre=pre,prom=np.r_[b,y],dist=np.r_[c,z],xy=both)
    out['local'],out['static'],out['raw']=phot(st,sh,both)
    # First 40 frames used for detection and baseline, 40:100 held out.
    for mode in ('local','static','raw'):
        m=out[mode][:,:40]
        out['avg_'+mode]=m.mean(1);out['sd_'+mode]=m.std(1,ddof=1)
    np.savez(d/'field.npz',**out)
    return out
def get(d):
    with np.load(d/'field.npz')as f:return dict(f)
def pick(a):
    s=a['avg_local']/a['sd_local']
    out={}
    for name,q in [('pre',a['pre']),('full',~a['pre'])]:
        for rule,d,v in [('all',0,0),('wide',4,2),('main',6,3),('strict',8,5)]:
            out[name+'_'+rule]=q&(a['dist']>=d)&(s>=v)
    return out
def norm(a,mode):return (a[mode]-a['avg_'+mode][:,None])/a['sd_'+mode][:,None]
def assess(a):
    report=[]
    for spec,m in pick(a).items():
        for mode in ('local','static','raw'):
            x=norm(a,mode)[m]
            f=nd.uniform_filter1d(x,5,axis=1)
            for tag,l,h in [('null',44,97),('start',104,157),('late',244,297),('after',304,357),('end',544,597)]:
                t=f[:,l:h]
                report.append([spec,mode,tag,len(x),np.median(x[:,l:h]),np.quantile(t.max(1),.95),*(np.sum(t.max(1)>=i)for i in [3,4,5,6]),(t.max(1)<=-3).sum(),(t.min(1)<=-4).sum(),np.quantile(t.mean(0),.9)])
    write('movie_quality','gate readout interval spots medZ q95peak above3 above4 above5 above6 below3_all below4_any q90mean',report)
if __name__=='__main__':assess(prep(Path(sys.argv[1])))
