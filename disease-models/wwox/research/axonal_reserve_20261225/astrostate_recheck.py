from pathlib import Path
import gzip,numpy as np,sys
from collections import Counter
import csv
get=lambda a,s:next(Path('files/geo/GSE158684').glob('*_'+a+'_filtered_'+s+'*'))
genes='Wwox Slc7a11 Atp1a2 Slc1a2 Gclc Nfe2l2 Aqp4 Aldh1l1 Slc1a3 Glul Slc17a7 Camk2a Satb2 Rbfox3 Gad1 Gad2 Slc32a1 Sox10 Olig2 Mog Plp1'.split()
obs=[]
for a in ('ctrl','ko'):
 with gzip.open(get(a,'features'),'rt') as f:ref={i+1:s.split('\t')[1] for i,s in enumerate(f)}
 with gzip.open(get(a,'matrix'),'rb') as f:
  x,n,tot=map(int,next(l for l in f if not l.startswith(b'%')).split())
  c=[Counter() for i in range(n)]
  for line in f:
   g,j,u=map(int,line.split())
   c[j-1]['n']+=u
   if ref[g] in genes:c[j-1][ref[g]]+=u
 for y in c:
  s=lambda z:sum(y[g]>0 for g in z)
  if y['n']>=500 and s(genes[6:10])>=2 and max(s(genes[10:14]),s(genes[14:17]),s(genes[17:]))<2:
   obs.append((a,y))
qs=np.percentile([y['n'] for _,y in obs],list(range(10,100,10)))
from collections import defaultdict
groups=defaultdict(lambda:{'ctrl':[],'ko':[]})
for t,y in obs:
 key=(sum(y['n']>=q for q in qs),tuple(y[g]>0 for g in genes[6:10]))
 groups[key][t].append(y)
rows=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
for g in genes[:6]:
 vals=[]
 for a in ('ctrl','ko'):
  num=den=0
  for k,v in groups.items():
   w=min(len(v['ctrl']),len(v['ko']))
   if w>0:
    num+=w*np.mean([y[g]/y['n'] for y in v[a]])
    den+=w
  vals.append(num/den)
 ratio=vals[1]/vals[0]
 check=next(float(r['ratio']) for r in rows if r['gene']==g.upper() and r['gate']=='exact')
 assert abs(ratio-check)<.000001,(g,ratio,check)
 print(g,den,ratio)
