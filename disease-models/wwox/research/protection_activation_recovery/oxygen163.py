"""Descriptive scale check for Fig. 4 and Table 3 of PMID 27874832. No claims of additivity."""
from pathlib import Path
import sys
from statecell import save
rows=[]
for label,a,b,pair in [('celecoxib_SC560',67.26,19.42,95.80),('acetaminophen_nifedipine',99.88,78.82,100.)]:
    capped=min(a+b,100)
    independent=100-(100-a)*(100-b)/100
    rows.append([label,a,b,pair,100-max(a,b),pair-max(a,b),capped,pair-capped,independent,pair-independent])
save(Path(sys.argv[1])/'oxygen163.tsv','contrast a b pair room_above_best gap_to_best capped_sum gap_to_capped proportional gap_to_proportional',rows)
