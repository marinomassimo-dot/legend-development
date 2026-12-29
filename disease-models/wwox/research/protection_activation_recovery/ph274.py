"""Read the published MEDIAN curves in Fig 6 A-D, PMID 37034992.
Usage: python3 ph274.py article.pdf > ph274.tsv (PyMuPDF, NumPy, Pillow).
This is a plot sensitivity study. No reconstruction of individual measurements.
"""
import hashlib,io,sys,csv,itertools
from pathlib import Path
import numpy as np
from PIL import Image
import pymupdf

def pixels(pdf):
    assert hashlib.sha256(Path(pdf).read_bytes()).hexdigest()=='7b93f5c617bf12eb3b7a8003f99894475f6e51d98a10cb8e5e4a518abfb3a932'
    d=pymupdf.open(pdf)
    jpg=d.extract_image(d[8].get_images()[0][0])['image']
    assert hashlib.sha256(jpg).hexdigest()=='811e5f86dd8257623f919aecf92c9e755efe918fbed30ad9c7cdd44c91179488'
    a=np.asarray(Image.open(io.BytesIO(jpg)).convert('RGB'),dtype=float)
    assert a.shape==(1964,1993,3)
    return a

# upper,lower ordinates read on 195 pixels. x=0 and 800% located by ticks.
rows=[('Py',257,7.5,6.9,15,-5),('PV',740,7.8,7.0,60,5),
      ('SST',1223,7.6,7.1,30,5),('VIP',1706,7.5,6.9,70,-10)]

def traces(a,i,ph=True,frac=.63):
    name,y,phi,plo,chi,clo=rows[i]
    high,low=(phi,plo) if ph else (chi,clo)
    xzero=1623.8 if ph else 1181.0
    x=np.arange(int(xzero)-30,int(xzero)+275)
    z=a[y+3:y+192,x,:]
    # Signed color split. Exclude pastel IQR and JPEG edges.
    score=(z[:,:,2]-z[:,:,0], z[:,:,1]-z[:,:,0], z[:,:,0]-z[:,:,1], z[:,:,0]-z[:,:,2])[i]
    cut=np.median(score.max(0))*frac
    w=np.where(score>cut,score,0)
    assert np.all(w.sum(0)>0),(name,ph,frac)
    pos=(w*np.arange(3,192)[:,None]).sum(0)/w.sum(0)
    return (x-xzero)/(278/8),high-(high-low)*pos/195

def summarize(t,v,ph=True,win=5,start=-.8,end=-.15):
    smooth=np.median(np.lib.stride_tricks.sliding_window_view(v,win),axis=1)
    t=t[win//2:-(win//2)]
    base=np.median(smooth[(t>=start)&(t<=end)])
    loss=(base-smooth)*(1 if ph else -1)
    idx=np.argmax(np.where((t>=0)&(t<=4),loss,-np.inf))
    worst=smooth[idx]
    def half():
        if loss[idx]<(0.02 if ph else .8):return np.nan
        for j in np.flatnonzero((t>t[idx])&(t<7.4)):
            if np.all(loss[j:j+18]<=loss[idx]*.5):return t[j]
        return np.nan
    return base,worst,loss[idx],t[idx],half(),*(np.median(smooth[abs(t-q)<.12])for q in (1,2,3,4,6))

def run(pdf):
    a=pixels(pdf)
    h=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    h.writerow('cell signal color_fraction window_px base_start base_end baseline extreme magnitude extreme_t half_t t1 t2 t3 t4 t6'.split())
    for i,ph,f in itertools.product(range(4),(True,False),(.63,.5,.75)):
        t,v=traces(a,i,ph,f)
        for window,(start,end) in itertools.product((5,3,9),[(-.8,-.15),(-.7,-.35),(-.4,-.08)]):
            vals=summarize(t,v,ph,window,start,end)
            h.writerow([rows[i][0], 'pH' if ph else 'Cl_mM', f,window,start,end,
                        *['NA' if np.isnan(q) else round(float(q),4)for q in vals]])
if __name__=='__main__':run(sys.argv[1])
