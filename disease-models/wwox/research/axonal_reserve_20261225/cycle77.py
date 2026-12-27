"""Aggregate design sensitivity only, no reconstruction of individual measurements."""
from pathlib import Path
import sys
from pv_transfer import save
out=Path(sys.argv[1])
# PMID 34638900, Fig 2A-B. Absolute contrasts between reported means on a control scale.
pairs=[(5,50,25,36),(10,100,90,72),(10,300,90,28),(10,1000,90,39)]
save(out/'cycle77_increment.tsv','SFN_uM NAC_uM single_control_scaled combined_control_scaled difference_points',[[s,n,a,b,b-a] for s,n,a,b in pairs])
# PMID 34792559, trial flow and counts. Without assuming why observations are absent,
# the median rank can shift as far as the number missing in the ordered observed set.
rows=[]
for arm,randomized,received,complete,median in [('NAM_pyruvate',29,22,21,15),('placebo',13,12,11,7)]:
    assert randomized%2==1 and complete%2==1
    r=(randomized+1)//2
    missing=randomized-complete
    rows.append([arm,randomized,received,complete,median,complete/randomized,(complete+1)//2,r,max(1,r-missing),min(complete,r)])
save(out/'cycle77_medians.tsv','arm randomized received complete reported_complete_median completion complete_rank randomized_rank observed_index_low observed_index_high',rows)
