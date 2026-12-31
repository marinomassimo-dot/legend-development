"""Generate an auditable English figure from the reported secondary analyses."""
from pathlib import Path
import csv
from html import escape
def read(name):
    with open(name+'.tsv') as f:return list(csv.DictReader(f,delimiter='\t'))
ink='#122e46';gray='#455e70';grid='#d5dfe6';pos='#006d67';neg='#a74221';blue='#504caa'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="700" viewBox="0 0 1160 700" role="img" aria-labelledby="title desc">',
   '<title id="title">Pump pauses in WWOX research</title>',
   '<desc id="desc">Two human WWOX guide groups have lower WWOX transcripts but mixed pump module changes. In a separate hypothetical calculation, excitation can increase later despite an early decrease.</desc>']
def box(x,y,w,h,fill,rx=0):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')
def text(x,y,t,z=17,c=ink,b=400,at='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{z}" fill="{c}" font-weight="{b}" text-anchor="{at}">{escape(t)}</text>')
def line(x,y,u,v,c=grid,w=1):s.append(f'<path d="M{x} {y} L{u} {v}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def pt(x,y,c):s.append(f'<circle cx="{x}" cy="{y}" r="5" stroke="white" stroke-width="1" fill="{c}"/>')
box(0,0,1160,700,'#f3f6f7')
text(34,37,'LEGEND     /     WWOX      •      SYNAPTIC VESICLES',15,pos,700)
text(34,83,'What a shorter pump pause could change',34,ink,700)
for x,w in [(28,465),(510,622)]:box(x,112,w,485,'white',14)
text(50,150,'Measured RNA',23,ink,700)
text(50,178,'Human induced neurons, day 10',16,gray)
text(50,203,'Relative abundance vs 437 controls',16,gray)
v=read('tian_effects')
for j,(feature,t) in enumerate(zip(['WWOX','V1','V0','RAVE','ves','energy'],['WWOX','V1','V0','RAVE','Vesicle','Energy'])):
    y=278+j*41
    line(51,y+12,469,y+12)
    text(52,y,t,16,ink,700 if not j else 400)
    for k in [0,1]:
        a,=[r for r in v if r['rule']=='all'and r['guide']==f'WWOX_i{k+3}' and r['method']=='pseudobulk' and r['feature']==feature]
        value=float(a['fold'])
        text(326+125*k,y,f'{value:.2f}×',18,pos if k==0 else blue,700,'end')
        if j==0:text(326+125*k,241,'i'+str(k+3)+'   n='+a['assigned_n'],15,gray,700,'end')
text(50,538,'Only 3 of 93 targeted profiles detected',16,gray)
text(50,561,'SLC32A1. Pump timing was unmeasured.',16,gray)
text(535,150,'Modeled change in cargo',23,ink,700)
text(535,178,'Extreme assumption of distinct starting states',16,gray)
text(535,203,'Percentage points of full load after retrieval',16,gray)
series=[r for r in read('age_detail') if r['clock']=='optical'and r['tau']=='60'and r['origin']=='both' and int(r['seconds'])<=180]
X=lambda t:600+2.68*t
Y=lambda a:408-22*a
for j in [-2,0,2,4,6]:
    line(600,Y(j),1083,Y(j),gray if j==0 else grid,1.4 if j==0 else 1)
    text(585,Y(j)+5,str(j),15,gray,400,'end')
for j in range(0,181,30):text(X(j),483,str(j),14,gray,400,'middle')
for name,color,label,left in [('worstIoff',pos,'GABA proxy',607),('worstEon',neg,'Glutamate proxy',805)]:
    xx=0
    line(left,236,left+26,236,color,4);text(left+35,242,label,16,color,700)
    for a in series:
        t=int(a['seconds']);x=X(t);v=float(a[name])*100;y=Y(v)
        if xx:line(xx,yy,x,y,color,3)
        xx,yy=x,y
    for a in series:
        t=int(a['seconds']);x=X(t);v=float(a[name])*100;y=Y(v)
        pt(x,y,color)
        if t in [30,120]:text(x,y+(-15 if color==pos else 22),f'{v:+.2f}',15,color,700,'middle')
text(840,510,'Seconds since retrieval',14,gray,400,'middle')
text(535,540,'OFF 40% shorter, ON 30% or 40% shorter. Lines join',16,gray)
text(535,564,'sampled bounds across four rat series and two time origins.',16,gray)
text(36,637,'The simulation uses separate inputs. No compound effect or WWOX kinetics were measured here.',18,ink,700)
text(36,671,'VM56  •  GSE152988, pooled UMI ratios     |     VM110  •  single-slot sensitivity, inactive I and active E, loss time 60 s',15,gray)
Path('paused.svg').write_text('\n'.join(s+['</svg>'])+'\n')
