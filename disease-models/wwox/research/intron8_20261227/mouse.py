import csv,gzip,json,sys,statistics
from pathlib import Path
src=Path(sys.argv[1])
m=json.load(open('mg.json'))['wgEncodeGencodeCompVM25']
def ints(s):return [int(i) for i in s.strip(',').split(',')]
iso={r['name']:r for r in m if r['name2'].lower()=='wwox'}
output=[]
for acc in ['GSE158681','GSE158682']:
 with gzip.open(next((src/acc).glob('*TPM*gz')),'rt') as f:
  d={r['Name']:r for r in csv.DictReader(f,delimiter='\t') if r['Name'] in iso}
 assert 'ENSMUST00000004756.13' in d
 for r in d.values():
  x=iso[r['Name']];a=ints(x['exonStarts']);b=ints(x['exonEnds'])
  assert sum(v-u for u,v in zip(a,b))==int(r['Length'])
  print(acc,r['Name'],a[-1],sum(float(i) for i in list(r.values())[3:]))
 for s in list(next(iter(d.values())))[3:]:
  total=sum(float(r[s]) for r in d.values())
  direct=float(d['ENSMUST00000004756.13'][s])
  extra=sum(float(r[s]) for r in d.values() if ints(iso[r['Name']]['exonStarts'])[-1]==115351637)-direct
  output.append([acc,s,direct,round(extra,6),round(total-direct-extra,6),round(total,6)])
with open('mouse.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['GEO','sample','canonical_TPM','other_ending_exon9_TPM','shorter_TPM','total_TPM']);w.writerows(output)
