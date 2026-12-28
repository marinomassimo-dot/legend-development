from collections import defaultdict
from pathlib import Path
import math,csv,statistics
root=Path(__file__).parent
rows=defaultdict(lambda:defaultdict(dict))
with (root/'libraries.tsv').open() as f:
 for g,s,a,t,k,v in list(csv.reader(f,delimiter='\t'))[1:]:
  rows[g,t][a,s][k]=float(v)
panels={'N5':'Snap25 Syp Rbfox3 Map2 Tubb3','N4':'Snap25 Syp Rbfox3 Map2','M':'Rgs5 Pdgfrb Abcc9 Kcnj8 Acta2','E':'Cldn5 Flt1 Kdr Pecam1 Esam','A':'Gja1 Aldh1l1 Aqp4','S':'Slc1a1'}
with (root/'references.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('GSE class target reference fold omit_min omit_max'.split())
 for (g,t),lib in rows.items():
  for k,ps in [('Slc1a1',['N5','N4']),('Gss',['N5','N4','S']),('Ggt1',['E','M','A']),('Ggt5',['E','M']),('Anpep',['E','M']),('Abcc1',['A'])]:
   for p in ps:
    try:
     v={s:math.log2(x[k])-statistics.mean(math.log2(x[r]) for r in panels[p].split()) for s,x in lib.items()}
     def fold(skip=None):
      means=[statistics.mean(z for s,z in v.items() if s[0]==a and s!=skip) for a in ('KO','control')]
      return 2**(means[0]-means[1])
     om=[fold(s) for s in v]
     out=[round(q,4) for q in (fold(),min(om),max(om))]
    except (ValueError, KeyError):out=['NA']*3
    w.writerow([g,t,k,p,*out])
