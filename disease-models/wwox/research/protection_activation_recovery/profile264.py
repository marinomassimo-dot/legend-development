"""Numerical readout of public example traces, Figs 2 and 3 of PMID 38067105.
CC BY 4.0, source and limitations in window264.md. No raw image is distributed.
python3 profile264.py FOLDER OUT. Requires poppler (pdfimages) and NumPy.
"""
from pathlib import Path
import numpy as np
import sys,tempfile,subprocess,hashlib,urllib.request
from interaction249 import dump
from itertools import product

PDF='https://pmc-oa-opendata.s3.amazonaws.com/PMC10705779.1/PMC10705779.1.pdf'
SHA='6ca2175faa70006b8d94ad39b5586d9f29177774aee9167175ca8934a87a46c7'
def load(folder):
    folder.mkdir(exist_ok=True,parents=True)
    file=folder/'study264.pdf'
    if not file.exists():urllib.request.urlretrieve(PDF,file)
    assert hashlib.sha256(file.read_bytes()).hexdigest()==SHA
    panels=[]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['pdfimages','-f','9','-l','11',str(file),tmp+'/fig'],check=True)
        for i,shape in enumerate([(2403,3032),(1893,3032)]):
            with open(tmp+'/fig-%03d.ppm'%i,'rb')as f:
                assert f.readline().strip()==b'P6'
                w,h=map(int,f.readline().split());assert int(f.readline())==255 and (h,w)==shape
                panels.append(np.frombuffer(f.read(),np.uint8).reshape(h,w,3).astype(np.int16))
    return panels

# x start, red time band width (2 min), bar length (5 min), baseline y,
# vertical units per pixel, y bounds. Hand calibrated on native raster.
axes={
 'ph_drug':(203,54,141,380.5,.1/120,315,1102),
 'na_drug':(1714,55,142,1036,5/92,307,1103),
 'ph_genetic':(161,54,141,1668,.1/174,1594,2396),
 'na_genetic':(1724,52,148,2346,5/165,1594,2398),
 'voltage':(90,63,172,480.5,5/98,208,745),
 'outside':(1690,65,176,480.5,.05/120,278,815),
 'potassium':(93,64,172,1614,.2/99,1180,1810),
 'sodium':(1696,63,176,1615,1/98,1504,1806)}
def channel(panel,key,active,window=2,variant=0):
    x,width,bar,base,factor,lo,hi=axes[key]
    span=round((bar/300)*480)+6
    # Stay within the displayed voltage recording.
    crop=panel[lo:hi,x-16:x+span]
    r,g,b=crop.transpose(2,0,1)
    if active and key.startswith('ph'):
        mask=(b-r>60+variant)&(b-g>24)&(b>135)
    elif active:
        mask=(g-b>55+variant)&(g-r>16)&(g>120)
    elif '_'in key:
        mask=(np.maximum.reduce([r,g,b])<188+variant)&(np.abs(b-g)<35)&(np.abs(g-r)<40)
    else:
        mask=np.maximum.reduce([r,g,b])<133+variant
    yy,xx=np.where(mask);xx=xx-16;yy=yy+lo
    keep=np.abs(yy-base)>4
    if not active:
        # Dashed baseline can otherwise overwhelm an oblique segment.
        keep |= (np.maximum.reduce([r,g,b])[yy-lo,xx+16] < (50 if '_' not in key else 33))
    else:keep=np.ones(len(xx),bool)
    # Summaries on a local pixel band. Avoid inventing signal when curves overlap.
    pos=np.arange(0,span-3)
    y=[];quality=[]
    for j in pos:
        ok=(np.abs(xx-j)<=window)&keep
        yc=yy[ok]
        if len(yc)<3:
            y.append(np.nan);quality.append(0)
        else:
            y.append((base-np.median(yc))*factor);quality.append(len(yc))
    return np.array(y),np.array(quality)
def series(panels,variant=0,window=2):
    a={}
    for key in axes:
        for alt in ([False,True]if '_'in key else [False]):
            name=key+('_block'if alt else '')
            a[name]=channel(panels[int('_'not in key)],key,alt,window,variant)[0]
    return a
def read(a,key,sec,scale='bar'):
    x,width,bar,*other=axes[key.replace('_block','')]
    j=round(sec*(bar/300 if scale=='bar'else width/120))
    if j<0 or j>=len(a[key]):return np.nan
    return a[key][j]

def joint(a,k,g,d,dv,q=1.,vt=25.35):
    # Current Na_i/o, K_o/i, glutamate_i/o and CO2_i/o activity ratios vs baseline.
    ln=np.log
    lo=vt*(ln(a)+2*ln(q)+2*ln(10)*d)
    hi=-vt*(3*ln(a)+ln(k)+ln(g)-ln(10)*d)/2
    penalty=a**5*k*g*q**4*10**(3*d)
    assert np.isclose(2*(lo-hi)/vt,ln(penalty))
    return [lo,hi,hi-lo,dv-lo,hi-dv,penalty, np.exp(2*(dv-hi)/vt)]
def point(a,key,t,scale='bar',lag=0,vt=25.35):
    v,po,k,na=[read(a,s,t,scale)for s in ('voltage','outside','potassium','sodium')]
    pi,ni=[read(a,s+'_'+key,t+lag,scale)for s in ('ph','na')]
    vals=np.array([v,po,k,na,pi,ni])
    if not np.isfinite(vals).all():return None
    r=((12.1+ni)/12.1)/(1+na/156.3)
    K=(2.5+k)/2.5
    return [*vals,*joint(r,K,1,pi-po,v,vt=vt)]
def tables(panels,out):
    base=series(panels)
    keys=list(base)
    raw=[[t]+[read(base,k,t)for k in keys]for t in range(0,461,10)]
    dump(out/'panel264.tsv','seconds '+' '.join(keys),raw)
    h='dV dpHo dKo dNao dpHi dNai NBC_gain_above EAAT_gain_below width NBC_gain EAAT_gain joint_cost stop_factor'
    rows=[];sens=[];cases=[]
    for key in ['genetic','drug']:
        for t in range(30,451,30):
            y=point(base,key,t)
            if y:rows.append([key,t]+y)
        # Window position, thresholding, bar versus width and +/-30s timing mismatch.
        scenarios=[series(panels,v,w) for v,w in [(0,2),(-12,1),(12,3)]]
        for t in range(30,421,30):
            checks=[point(a,key,t,sc,lag,vt)for a,sc,lag,vt in product(scenarios,['band','bar'],[-30,0,30],[25.35,26.7])]
            ys=np.array([r for r in checks if r is not None])
            if not len(ys):continue
            sens.append([key,t,len(checks),len(ys),*np.min(ys[:,8:11],0),*np.max(ys[:,8:11],0)])
    dump(out/'joint264.tsv','context seconds '+h,rows)
    dump(out/'bounds264.tsv','context seconds requested available width_min NBC_min EAAT_min width_max NBC_max EAAT_max',sens)
    for na,k,d in [(1.1,1.4,-.1),(1.1,1.4,-.15),(1,1,0),(1.5,1.4,-.2)]:
        for g,q in product([1.,.1],[1,.95,1.05]):
            cases.append([na,k,d,g,q,*joint(na,k,g,d,0,q)])
    dump(out/'sign264.tsv','a k d g q '+' '.join(h.split()[6:]),cases)
if __name__=='__main__':tables(load(Path(sys.argv[1])),Path(sys.argv[2]))
