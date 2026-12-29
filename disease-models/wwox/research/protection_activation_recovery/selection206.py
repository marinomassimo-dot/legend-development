"""An algebraic counterexample to identifying transition of individual surviving neurons.
Public counts PMID 27516453 Fig 5. No reconstruction of individual statuses.
"""
from pathlib import Path
import sys,csv
def run(p):
    rows=[]
    f,t=8/21,11/14
    for s in [1,1.5,2,2.5,3,3.5,4]:
        mature=t*s/f
        other=(1-t)*s/(1-f)
        # no conversion. Both subgroups must have survival probabilities <=1
        limit=1/(max(f,t*s)+max(1-f,(1-t)*s))
        total=0.25
        m=0.6
        vals=[total*f/m,total*(1-f)/(1-m),total*t*s/m,total*(1-t)*s/(1-m)]
        rows.append([s,f,t,mature,other,limit,*vals,int(max(vals)<=1)])
    with (p/'selection206.tsv').open('w')as h:
        w=csv.writer(h,delimiter='\t',lineterminator='\n')
        w.writerow('survival_change f0 f1 mature_ratio other_ratio highest_baseline_survival control_mature control_other exposed_mature exposed_other example_feasible'.split())
        w.writerows(rows)
if __name__=='__main__':run(Path(sys.argv[1]))
