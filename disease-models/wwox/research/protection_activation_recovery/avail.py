"""State-dependent sensitivity using group curve parameters, PMID 29468189 Fig. 2.
No individual fitting or WWOX-specific conductance estimates.
"""
import math,csv,sys
from pathlib import Path
out=Path(sys.argv[1])
out.mkdir(exist_ok=True,parents=True)
def fraction(v,v50,k):
    return 1/(1+math.exp((v-v50)/k))
with (out/'avail_curves.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('conditioning_mV no_ATP with_ATP delta_pp shift_only_delta_pp'.split())
    for v in range(-105,-54,5):
        c=fraction(v,-81.56,6.64)
        a=fraction(v,-73.70,6.16)
        shift=fraction(v,-73.70,6.64)
        w.writerow([v,*[round(d,6) for d in (c,a,100*(a-c),100*(shift-c))]])
