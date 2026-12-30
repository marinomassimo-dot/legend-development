"""Descriptive reconstruction of early *mean* CA1 volley deficits. No individual trajectory or rate estimate."""
from pathlib import Path
import math,sys,hashlib,csv
import pymupdf
def get(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='cbe11aaff3d36deb8cc1a06efe971330e038882f02168058359e3bc0f5e00c4a'
    with pymupdf.open(path) as pdf: paths=pdf[2].get_drawings()
    marks=[];ticks=[];caps=[]
    for item in paths:
        r=item['rect']
        x=(r.x0+r.x1)/2;y=(r.y0+r.y1)/2
        if abs(r.x1-354.46)<.01 and 1.6<r.width<1.8 and r.height<.01 and 365<y<426:ticks.append(y)
        if not (355<x<381 and 357<y<424):continue
        if item['type']=='s' and 3.3<r.width<3.5 and r.height<.01:caps.append((x,y))
        if item['type']=='fs' and 5.49<r.width<5.53 and r.y0<413:
            label='control' if item['fill'][0]<.2 else 'exposed' if item['fill'][0]>.98 else None
            if label:marks.append((label,x,y,caps))
            caps=[]
    ticks.sort()
    scale=(ticks[3]-ticks[0])/15
    assert abs(ticks[0]-365.676)<.005 and abs(scale-2.995)<.01
    assert len(marks)==6
    for i,(label,x,y,caps) in enumerate(sorted(marks)):
        t=[1,3,5][i%3]
        distances=[abs(a-y) for b,a in caps if abs(b-x)<.09 and abs(a-y)<11]
        assert len(distances)==2
        yield label,t,(y-ticks[0])/scale,sum(distances)/len(distances)/scale
def main(path,out):
    # Existence example chosen after inspecting the plotted observations. Only test +1, +3, +5 s.
    approx=list(get(path))
    with (out/'early.tsv').open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write(['group','seconds','plotted_loss','bar_length','example_loss','absolute_residual_in_bar_lengths'])
        for name,t,a,e in approx:
            total,slow=(67,2.4) if name=='control' else (77,17.5)
            b=(total-slow)*math.exp(-t/.42)+slow*math.exp(-t/3.2)
            write([name,t,*[round(x,4) for x in (a,e,b,abs(b-a)/e)]])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
