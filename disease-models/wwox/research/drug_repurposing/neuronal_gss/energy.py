"""One-substrate sensitivity. No conversion of RNA fold to kinetic capacity."""
import csv
from pathlib import Path
out=Path(__file__).parent
ref=1.4
with (out/'atp.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('Km_mM ATP_mM capacity_vs_ref relative_rate'.split())
 for km in [.012,.025,.1,.5]:
  for atp in [1.4,.7,.35,.1,.05,.025,.01]:
   for capacity in [1,.75,.5]:
    r=capacity*atp/(km+atp)/(ref/(km+ref))
    w.writerow([km,atp,capacity,r])
