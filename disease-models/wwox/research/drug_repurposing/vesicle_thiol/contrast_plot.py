"""Write an annotated RNA contrast chart to stdout from the four published analysis tables."""
import csv, math, html, sys
from pathlib import Path
src = Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
def get(name, col, **where):
    with (src/f'shaft_{name}.tsv').open() as fh:
        value, = [float(r[col]) for r in csv.DictReader(fh, delimiter='\t')
                  if all(r[k]==str(v) for k,v in where.items())]
    return value
def tissue(region,model):
    return get('paths','ratio',group=region,mode=model,feature='F_D')
def young(method):
    return get('young','change',floor=500,gate='state',feature='F_D',method=method,**{'class':'exc'})
def pv(state,method,column):
    return get('cells','W_over_'+column,subset='PV',depth=5,state=state,method=method,feature='Atp6v1f_Atp6v1d')
rows=[
    ('Human organoids · week 15','Reads / gene summaries',
     *[get('ratio','ratio',group=g,num='ATP6V1F',den='ATP6V1D') for g in ['raw_reads','human_W15']]),
    *[(title,'Length filter / all transcripts',*[tissue(r,m) for m in ['length','all']])
      for r,title in [('Syn_H','P17 mouse · hippocampus'),('Syn_C','P17 mouse · cortex')]],
    ('P17 · excitatory nuclei','Pooled counts / mean CPM', young('aggregate'),young('mean_cpm')),
    *[('Cortical PV · vs '+label,'Matched mass / litter + state',pv(0,'mass',control),pv(1,'litter',control))
       for control,label in [('NT','non-targeting'),('ST','safe-targeting')]]]
print('''<svg xmlns="http://www.w3.org/2000/svg" width="984" height="548" viewBox="0 0 984 548" role="img" aria-labelledby="title desc">
<title id="title">Relative F to D transcript abundance across neural systems</title>
<desc id="desc">The lower tissue ratios do not recur consistently in matched nuclei or cortical PV profiles. The two estimates on each row share samples.</desc>
<rect width="984" height="548" fill="#fafbfa"/>
<g font-family="DejaVu Sans, sans-serif">''')
def text(x,y,s,size=14,color='#162f40',weight=400,anchor='start'):
    print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{weight}">{html.escape(s)}</text>')
def line(x,y,x2,y2,c,w):
    print(f'<line x1="{x:.2f}" x2="{x2:.2f}" y1="{y}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')
a,b='#006d67','#984713'
def x(v): return 340+390*math.log(v/.5,2)
text(24,36,'A lower tissue F/D ratio does not reliably transfer to PV cells',25,weight=700)
text(24,64,'ATP6V1F / ATP6V1D RNA   ·   loss or guide label relative to control   ·   log scale',16)
for v in (.50,.60,.70,.80,.90,1,1.10):
    line(x(v),112,x(v),462,'#435f65' if v==1 else '#d3dfdc',2 if v==1 else 1)
    text(x(v),101,f'{v:.2f}',13,anchor='middle')
text(864,101,'First',14,a,700,'middle')
text(936,101,'Second',14,b,700,'middle')
for i,(title,methods,r,s) in enumerate(rows):
    y=140+i*58
    text(24,y-3,title,16,weight=700)
    text(24,y+17,methods,14,'#435f65')
    line(x(r),y-6,x(s),y+6,'#a8b7b6',2)
    print(f'<circle cx="{x(r):.2f}" cy="{y-6}" r="6" fill="{a}"/><rect x="{x(s)-5.5:.2f}" y="{y+0.5}" width="11" height="11" fill="{b}"/>')
    text(864,y+5,f'{r:.3f}',15,a,700,'middle')
    text(936,y+5,f'{s:.3f}',15,b,700,'middle')
line(24,468,960,468,'#a8b7b6',1)
text(24,496,'Circle and square follow the order of methods under each label. Each pair uses the same material.',15)
text(24,523,'Lines show sensitivity to analysis choices. No confidence intervals, pump activity or drug effects are shown.',14,'#435f65')
print('</g></svg>')
