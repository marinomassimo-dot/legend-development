"""Upper sensitivity for constant accessible compound in a well mixed volume.
No entry inference or administration model. See recovery71.md for source limits.
"""
import math
import sys
from pathlib import Path
from pv_transfer import save
rows=[]
for molecule,source,temp,k,levels in [
        ('NAC','PMID34208683_table1_Aruoma',37,.16,[9.26,10.1]),
        ('NAC','PMID34208683_table1_Winterbourn',25,.85,[9.26,10.1]),
        ('pyruvate','PMID31862934_fig3',37,2.36,[10.1])]:
    for level in levels:
        rate=k*level/1e6
        for t in (1,10,60,600,3600):
            rows.append([molecule,source,temp,k,level,t,100*(-math.expm1(-rate*t)),math.log(2)/rate/3600])
save(Path(sys.argv[1])/'cycle71_kinetics.tsv','molecule source celsius k_M_inv_s_inv assumed_free_micromolar seconds peroxide_fraction_percent half_hours',rows)
