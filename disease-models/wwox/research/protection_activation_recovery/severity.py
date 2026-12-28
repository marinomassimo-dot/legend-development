"""Threshold sensitivity of a published aggregate bar plot. No inferred individual data."""
from pathlib import Path
import numpy as np
from itertools import product
from activity import save
import sys

def calc(out):
    # Manual readings on the documented, fixed page rendering. Top 55, baseline 373.
    # Top red category ends at 'severe'. Red plus yellow ends at 'combined'.
    names=['water','pyruvate','nicotinamide','pair']
    severe=np.array([250,161,138,152])
    combined=np.array([279,214,193,152])
    # Panel E medians. Top 56 and 25 microvolts, baseline 347.
    median=np.array([318,303,290,264])
    rows=[]
    for i,group in enumerate(names):
        rows.append([group,severe[i],combined[i],median[i],100*(severe[i]-55)/318,
                     100*(combined[i]-55)/318,25*(347-median[i])/291])
    save(out/'severity_readout.tsv','arm severe_end combined_end median_y severe_pct combined_pct median_uv',rows)
    results=[]
    for name,i in [('pyruvate',1),('nicotinamide',2)]:
        def diff(weight,dy):
            ds=severe[3]-severe[i]+dy[0]-dy[1]
            dc=combined[3]-combined[i]+dy[2]-dy[3]
            return 100*((1-weight)*ds+weight*dc)/318
        # Boundary uncertainty only. Independent perturbations are deliberately conservative.
        for weight in [0,.10,.25,.5,.75,1]:
            vals=[diff(weight,dy) for dy in product([-2,2],repeat=4)]
            results.append([name,weight,diff(weight,[0]*4),min(vals),max(vals)])
    save(out/'severity.tsv','reference moderate_weight pair_minus_single low high',results)

if __name__=='__main__':
    calc(Path(sys.argv[1]))
