"""Derived mixture comparison. python3 chart205.py OUTPUT.svg"""
import csv,sys,math
from pathlib import Path
from html import escape
rows=list(csv.DictReader((Path(__file__).parent/'bounds205.tsv').open(),delimiter='\t'))
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="715" viewBox="0 0 1240 715"><title>Cellular composition and the Pcca to Pccb ratio</title>']
def line(x,y,a,b,c='#d2dbdc',w=1):
    s.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"/>')
def text(x,y,t,k=17,c='#13354a',a='start',b='normal'):
    s.append(f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-family="DejaVu Sans" font-size="{k}" font-weight="{b}">{escape(t)}</text>')
def rect(x,y,w,h,c):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def dot(x,y,c):s.append(f'<circle cx="{x}" cy="{y}" r="6.8" fill="{c}" stroke="white" stroke-width="1.5"/>')

rect(0,0,1240,715,'#fafbf8')
text(42,40,'LEGEND    /    RECOVERY     •     205',15,'#21706b','start','bold')
text(42,90,'Can changes in cell proportions explain the RNA ratios?',32,'#13354a','start','bold')
text(42,127,'P17 Wwox S-KO versus control   •   complete coding estimates   •   seven cell classes',20)
def axis(q):return 280+273*math.log2(q/0.4)
green='#007567';gold='#be4a20';light='#c3d6e0'
line(43,170,84,170,light,10);text(98,176,'Twofold uncertainty per class',16)
line(411,170,452,170,green,5);text(466,176,'Fixed marker shifts',16)
dot(787,170,gold);text(805,176,'Observed ratio change',16)
for t in [.5,.75,1,1.5,2,3]:
    x=axis(t)
    line(x,222,x,565,'#53727d'if t==1 else '#e4e9e9',1.8 if t==1 else 1)
    text(x,211,str(t)+'×',15,'#4c6875','middle')
for j,(key,label)in enumerate([('S_HIP','Hippocampus'),('S_CTX','Cortex')]):
    h=247+183*j
    text(42,h,label,19,'#12354a','start','bold')
    for i,name in enumerate(['Pcca','Mccc1','Slc5a6']):
        r,=[z for z in rows if z['model']==key and z['scope']=='complete'and z['panel']=='0'and z['method']=='aggregate'and z['left']==name]
        y=h+36+44*i
        text(56,y+6,name+' / '+r['right'],17)
        for l,u,c,w in [('relaxed_min','relaxed_max',light,10),('min','max',green,5)]:
            line(axis(float(r[l])),y,axis(float(r[u])),y,c,w)
        v=float(r['fold']);dot(axis(v),y,gold)
        text(260,y+6,'%.2f'%v,17,gold,'end','bold')
line(42,593,1193,593)
text(42,626,'Bars show the most extreme changes possible in a fixed mixture model. They are not confidence intervals.',17)
text(42,657,'Class shifts are approximated from marker expression. The true cell proportions and composition effects are unknown.',17)
text(42,690,'Mouse reference GSE52564    •    Wwox GSE158681 and GSE158682    /    LEGEND quantitative reanalysis',15,'#49647a')
s.append('</svg>')
Path(sys.argv[1]).write_text('\n'.join(s)+'\n')
