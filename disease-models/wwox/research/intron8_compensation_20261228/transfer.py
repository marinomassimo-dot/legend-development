"""Exploratory follow-up. Supply GSE156243 and GSE126075 gene tables or use extracted TSV."""
import sys,gzip,csv,hashlib
from statistics import geometric_mean as gm
refs={'cycle':'MKI67 PCNA MCM2 MCM5 TOP2A','precursor':'SOX2 NES PAX6 HES1','neural':'SYN1 SNAP25 SYT1','ubiquitous':'PPIA TBP HPRT1 RPLP0'}
target='TKT TALDO1 RPE RPIA RBKS PRPS1 RRM2 TYMS SLC23A2 DCK WWOX'.split()
needed=set(target+' '.join(refs.values()).split())
for tag in ['bulk','CAGE']:
 if len(sys.argv)>1:
  fn=sys.argv[1+(tag=='CAGE')]
  print(tag,hashlib.sha256(open(fn,'rb').read()).hexdigest(),file=sys.stderr)
  with gzip.open(fn,'rt') as f,open(tag+'.tsv','w') as o:
   it=csv.reader(f,delimiter='\t')
   print(*next(it),sep='\t',file=o)
   for g,*x in it:
    if g in needed: print(g,*x,sep='\t',file=o)
 with open(tag+'.tsv') as f:
  it=csv.reader(f,delimiter='\t'); head=next(it)
  if tag=='CAGE':assert head[1:]==['hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del']
  d={g:list(map(float,x)) for g,*x in it}
 for ref,rg in dict(unscaled='',**refs).items():
  if any(k not in d or min(d[k])<=0 for k in rg.split()):
   print(tag,ref,'unavailable',sep='\t')
   continue
  for g in target:
   if g not in d:continue
   a=[x/(gm(d[k][i] for k in rg.split()) if rg else 1) for i,x in enumerate(d[g])]
   if tag=='bulk':
    if ref=='unscaled':continue
    def fold(i):return gm(a[k] for k in range(4) if i!=k)/gm(a[k] for k in (4,5) if i!=k)
    loo=list(map(fold,range(6)))
    print(tag,ref,g,round(fold(None),4),round(min(loo),4),round(max(loo),4),sep='\t')
   elif a[0]*a[1]>0:print(tag,ref,g,round(a[2]/a[0],4),round(a[3]/a[1],4),sep='\t')
