"""Approximate centers of the displayed trace and error lines in the 4G mean inset."""
from figure import *
def run(folder):
 rows=[]
 for src in ('gr4lrg.jpg','gr4.jpg'):
    im=image(Path(folder)/src)
    sc=im.shape[1]/2126
    y=(np.arange(im.shape[0])+.5)/sc-.5-960
    x=(np.arange(im.shape[1])+.5)/sc-.5-1050
    xx=np.flatnonzero((x>760)&(x<983))
    t=(x[xx]-754)*24/234
    for cutoff in (45,75,110):
        for mode in ('mid','median'):
            for group in ('ctl','ko'):
                v=[]
                for j in xx:
                    r,g,b=im[:,j].astype(float).T
                    sel=(r-g>cutoff)&(r-b>cutoff*.5) if group=='ko' else (r-g<35)&(r<cutoff+60)&(b<cutoff+60)&(g<cutoff+60)
                    ok=sel&(y>162)&(y<365)
                    if not ok.any():continue
                    a=y[ok]
                    v.append((j,(a.min()+a.max())/2 if mode=='mid' else np.median(a)))
                baseline=171.5
                t0=np.array([(x[j]-754)*24/234 for j,val in v])
                current=(np.array([val for j,val in v])-baseline)*50/206
                if len(t0)<5:continue
                for end in (12,16,20):
                    ts=np.arange(3,end+.01,.05)
                    z=np.interp(ts,t0,current)
                    peak=z.max()
                    half=ts[z>=peak/2]
                    area=np.trapezoid(z,ts)
                    rows.append([src,cutoff,mode,group,end,peak,ts[z.argmax()],half.max()-half.min(),area,area/peak,t0.min(),t0.max(),np.diff(t0).max()])
 save('waveform.tsv','source cutoff method group end_ms peak_pA peak_ms width_ms area_fC normalized_area_ms first last max_gap',rows)
if __name__=='__main__':run(sys.argv[1])
