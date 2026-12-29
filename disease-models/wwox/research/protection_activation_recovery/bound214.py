"""Attainable count bounds from published aggregate margins only.
No joint records assigned, no patient-level data. PMID 30356099 Results.
"""
from pathlib import Path
import sys
from itertools import product
from neuro210 import write_table
def run(out):
    n=20
    counts=[('fundus',9,19),('electrodiagnostics',5,11),('retinal_dystrophy',2,19),('optic_anomalies',10,19)]
    rows=[]
    for p,(name,a,m)in product([15,16],counts):
        # Three nonoverlapping columns: reported abnormal, tested without
        # reported abnormality, not assessed. Enumerate aggregate overlap.
        sizes=[a,m-a,n-m]
        feasible=[r for r in product(*[range(i+1)for i in sizes])if sum(r)==p]
        for j,k in enumerate(['reported','no_reported_abnormality_in_assessed','missing']):
            lo=min(x[j]for x in feasible);hi=max(x[j]for x in feasible)
            assert (lo,hi)==(max(0,p+sizes[j]-n),min(p,sizes[j]))
            rows.append([p,name,m,k,sizes[j],lo,hi])
    write_table(out/'overlap214.tsv','contact endpoint assessed margin size min_overlap max_overlap',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
