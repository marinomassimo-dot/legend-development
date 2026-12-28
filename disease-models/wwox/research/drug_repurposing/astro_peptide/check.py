"""Check the reported contrasts and a hypothetical routing calculation."""
import csv
from pathlib import Path
from fractions import Fraction as Q
def table(name):
 with Path(__file__).with_name(name+'.tsv').open() as f:
  return list(csv.DictReader(f,delimiter='\t'))
rows={(r['gate'],r['gene']):r for r in table('matched')}
for key,v in [('state',2.00714),('astro',1.49827),('alt',1.95182),('full',1.84791),('ttr',2.14285),('zero',1.01603)]:
 r=rows[key,'Slc15a2']
 assert abs(float(r['cpmK'])/float(r['cpmC'])-v)<.0001
assert all(float(rows[k,'Slc7a11']['ratio'])<.6 for k,g in rows if g=='Slc15a2')
assert [int(r['targeted_nuclei']) for r in table('coverage')]==[0,11]
assert {r['GSE']:round(float(r['ratio']),3) for r in table('tissue') if r['label']=='Slc15a2' and r['class']=='total'}=={'158681':.520,'158682':.679,'156243':.983}
def usable(p,a,b):
 return (1-p)*a+p*b
# Conditional examples only, no RNA-to-flux mapping.
for y in [Q(1,5),Q(1,2),Q(4,5)]:
 before,after=[usable(p,Q(1,2),y) for p in (Q(1,4),Q(1,2))]
 assert (after-before)==(y-Q(1,2))/4
 print('glial yield, original and changed yield',float(y),float(before),float(after))
print('Checked')
