"""Reconcile identical 2M prefixes, count distinct start positions in separately masked views."""
import csv
from pathlib import Path
lines=[]
for r in sorted(csv.DictReader(open('ena.tsv'),delimiter='\t'),key=lambda x:x['run_accession']):
 run=r['run_accession'];pair=[]
 for suffix in ('inside','strict'):
  inp=Path(run+'.'+suffix)
  if not inp.exists():break
  vals=inp.read_text().split();assert len(vals)==19 and vals[0]==run and int(vals[1])==2000000
  pair.append(vals)
 if len(pair)!=2:continue
 assert pair[0][:3]==pair[1][:3]
 assert all(int(x)>=int(y) for x,y in zip(pair[0][3:],pair[1][3:]))
 for name,vals in zip(('unmasked_genes','masked_genes'),pair):
  nums=list(map(int,vals[3:]))
  for i,sense in [(0,'reverse'),(8,'forward')]:
   counts=nums[i:i+4];hq=nums[i+4:i+8]
   assert all(x>=y for x,y in zip(counts,hq))
   lines.append([*vals[:3],name,sense,*counts,sum(counts),*hq,sum(hq)])
   if i==0 or sum(counts):print(run,name,sense,counts,sum(counts),hq,sum(hq))
if len(lines)==24:
 with open('inside.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(['run','prefix_reads','seq_qual_sha256','mask','orientation','q1','q2','q3','q4','total','hq1','hq2','hq3','hq4','hq_total'])
  w.writerows(lines)
