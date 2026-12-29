"""Reconcile both research orders against the same immutable input version without editing them."""
from pathlib import Path
import csv,hashlib,json,sys
P=Path(__file__).parent
root=P.parent.parent/'resilience_combinations'
version='2026-12-29.63.json'
a,b=root/version,root/'delivery'/version
m=json.load(a.open());d=json.load(b.open())['rows']
look={row['id']:row for row in d}
assert {row['id'] for row in m}==set(look) and len(look)==len(m)==len(d)==73
reasons=['RNA and conditional co-detection do not demonstrate functional reserve.',
         'Cross-model state and selection do not establish WWOX-specific rescue.',
         'Finite buffer and faster supply are hypothetical perturbations. No measured incremental recovery.']
if len(sys.argv)>1:reasons.extend(sys.argv[1:])
with (P/'paired.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('cycle input_utc id mechanism delivery delta_mechanism delta_delivery test_order exposure_reason'.split())
    for i,reason in enumerate(reasons,1):
        for row in m:
            k=row['id'];display=look[k]
            assert row['rank']==display['base_rank']
            active={'creatine','pyruvate'}&set(k.split('-'))
            why=reason if active else 'No direct new observation of this combination.'
            delivery='Local loading and usable supply remain unverified.' if active else 'No additional exposure measurement.'
            w.writerow(['P'+str(i),'2026-12-29T08:20:42Z',k,row['rank'],display['rank'],0,0,why,delivery])
for p in (a,b):print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
