"""Diagnostic digitization of published aggregate quantiles. No source artwork in repository."""
from common import *
import subprocess,sys
def image(path):
    wh=subprocess.check_output(['identify','-format','%w %h',str(path)]).decode().split()
    return np.frombuffer(subprocess.check_output(['convert',str(path),'-depth','8','rgb:-']),np.uint8).reshape(int(wh[1]),int(wh[0]),3).astype(float)
def position(im,threshold,frq=False):
    scale=im.shape[1]/2126
    yy,xx=np.indices(im.shape[:2])
    x=(xx+.5)/scale-.5-1090
    y=(yy+.5)/scale-.5-1490
    # Ticks independently read at high resolution, centers within one pixel.
    value=(x-611)*40/245 if frq else (428-x)*150/314
    prob=(434.5-y)/414.5 if frq else 1-(440-y)/412
    sel=(prob>=.025)&(prob<=.975)
    if frq:sel&=(x>617)&(x<912)&~((x>665)&(x<701)&(y<94)&(y>60))
    else:sel&=(x>127)&(x<420)&~((x>226)&(x<282)&(y<299)&(y>253))
    r,g,b=im[sel].T
    red=(r-g>threshold)&(r-b>threshold*.5)
    black=(r<threshold+50)&(g<threshold+50)&(b<threshold+50)&(r-g<35)
    out=[]
    for use in [black,red]:
        # Choose the black cluster farthest from the red curve if red dashes contain dark pixels.
        a=np.array([v for v in np.unique(prob[sel][use])])
        p=prob[sel][use];z=value[sel][use]
        def point(i):
            vals=z[p==i]
            if use is black:vals=vals[vals>vals.max()-(6 if not frq else 3)]
            return np.median(vals)
        pts=np.array([point(i) for i in a])
        out.append([a,pts])
    return out
def qpair(im,threshold,frq,q):
    pos=position(im,threshold,frq)
    return np.array([np.interp(q,a,b,left=np.nan,right=np.nan) for a,b in pos])
def main(folder):
    rows=[];fits=[]
    for src,h,tt in [('gr4lrg.jpg','526b8122a3dc301d2c30757f7b3c6f7a081497e90675e011052ccd856e6b3de0',[75,45,110]),('gr4.jpg','384ee6a8f13cc04a1f60bd243abecf7d90065ebeb5d5dbc4f7bddd3aec99f1b5',[75,45,110])]:
        path=Path(folder)/src
        assert digest(path)==h
        im=image(path)
        # Work only in a bounded crop while preserving absolute coordinate system.
        for t in tt:
            for f in (False,True):
                q=np.arange(1,20)/20
                a,b=qpair(im,t,f,q)
                for i,x,y in zip(q,a,b):
                    rows.append([src,t,'frequency_Hz' if f else 'magnitude_pA',i,x,y,y/x])
                if f:continue
                q=q[1:-1]
                a,b=a[1:-1],b[1:-1]
                slope=a@b/(a@a)
                err=b-slope*a
                for pixels in [2,4,6]:
                    eps=pixels/412
                    delta=pixels*150/314
                    al,bl=qpair(im,t,False,q-eps)-delta
                    ah,bh=qpair(im,t,False,q+eps)+delta
                    low=bl/ah;high=bh/al
                    fits.append([src,t,pixels,slope,np.sqrt(np.mean(err**2)),max(abs(err)),max(low),min(high),q[low.argmax()],q[high.argmin()]])
    save('quantiles.tsv','source threshold endpoint quantile control ko ko_over_control',rows)
    save('fits.tsv','source threshold pixels scale rms_pA max_abs_pA lower upper q_lower q_upper',fits)
if __name__=='__main__':main(sys.argv[1])
