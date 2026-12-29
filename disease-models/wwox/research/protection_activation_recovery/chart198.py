"""Derived figure drawn only from the public threshold analysis. Run in dossier directory.
python3 chart198.py OUTPUT.svg
"""
import csv,sys
from pathlib import Path
from html import escape
src=Path(__file__).parent
rows=list(csv.DictReader((src/'threshold198.tsv').open(),delimiter='\t'))
marks=[r for r in rows if r['scale']=='baseline'and r['seconds']=='60'and float(r['fraction'])<=.60]
def cell(key,p):
    return next(r for r in marks if r['model']==key and abs(float(r['fraction'])-p/100)<1e-8)
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1150" height="646" viewBox="0 0 1150 646"><title>Measured recovery order depends on model</title>']
def line(x,y,a,b,c='#d2dbdc',w=1):
    s.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"/>')
def text(x,y,t,k=17,c='#13354a',a='start',b='normal'):
    s.append(f'<text x="{x}" y="{y}" fill="{c}" text-anchor="{a}" font-family="DejaVu Sans" font-size="{k}" font-weight="{b}">{escape(t)}</text>')
def rect(x,y,w,h,c):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def dot(x,y,c):s.append(f'<circle cx="{x}" cy="{y}" r="6.8" fill="{c}" stroke="white" stroke-width="1.5"/>')
rect(0,0,1150,646,'#fbfaf6')
text(42,36,'LEGEND    /    RECOVERY     •     198',15,'#21706b','start','bold')
text(42,84,'Which signal recovers first?',34,'#163750','start','bold')
text(42,118,'Mouse optic nerve after glucose restoration. Time to a sustained fraction of each baseline.',20)
ca='#2558a3';at='#b34322'
dot(53,155,at);text(69,161,'Relative ATP sensor',17,at)
dot(288,155,ca);text(305,161,'Compound action potential area',17,ca)
for i,(key,label)in enumerate([('control','Control'),('null','Plp-null')]):
    x=42+i*558
    text(x,211,label,23,'#163750','start','bold')
    u=lambda v:x+60+float(v)*24
    for v in range(0,17,4):
        line(u(v),235,u(v),460)
        text(u(v),483,str(v),16,'#446078','middle')
    for j,p in enumerate([20,30,40,50,60]):
        r=cell(key,p);y=255+j*46
        if p==50:rect(x-6,y-19,504,38,'#e5ede8')
        text(x,y+6,str(p)+'%',16)
        l,h=u(r['ATP']),u(r['CAP'])
        line(l,y,h,y,'#677f86',2.4)
        dot(l,y,at);dot(h,y,ca)
        if p==50:
            for a,k,c in [(l,'ATP',at),(h,'CAP',ca)]:
                text(a+(11 if a==max(l,h)else -11),y+6,'%.2f'%float(r[k]),16,c,'start'if a==max(l,h)else'end','bold')
    text(x+252,515,'Minutes after glucose restoration',16,'#446078','middle')
line(42,542,1108,542)
text(42,575,'First crossing of the group mean sustained for 60 s. Separate series with different sample counts.',17)
text(42,601,'Lower baseline ATP in Plp-null. The time difference cannot identify causality or transfer to WOREE.',17)
text(42,628,'Source   •   PMID 33196637, S1 Data, Fig. 4A and E    /    LEGEND reanalysis of reported time points',15,'#49647a')
s.append('</svg>')
Path(sys.argv[1]).write_text('\n'.join(s)+'\n')
