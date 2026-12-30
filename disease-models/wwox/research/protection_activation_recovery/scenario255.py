"""Reassignment and accounting sensitivity after initial bounds, no individual linkage.
python3 scenario255.py SOURCE_DIR OUT (same input and hash as wake255.py).
"""
import numpy as np
from pathlib import Path
import sys
from ph242 import save
from wake255 import read

def measures(out,m):
    stab=[];slopes=[]
    for i in (0,1):
        for k in ('C','D'):
            nums=m[k][i]
            mins=m['wake_pct'][i]*1.2
            # Worst single-record deletion per arm, allowing any missing linkage.
            n=len(nums)-1
            q=np.r_[nums.sum()-nums]
            lo=np.sort(mins)[:n].sum()
            hi=np.sort(mins)[-n:].sum()
            stab.append([2.5+i,k,n,lo/q.max(),hi/q.min(),(q.min()-n)/hi,
                         q.max()/lo,(q.min()-n)/(120*n-lo),q.max()/(120*n-hi)])
    for c,ctrlRate,ctrlAmp,midRate,midAmp,txRate,txAmp in (
        (5,.44,.92,.42,.92,.42,.91),
        (15,.87,2.56,.70,2.52,.65,2.49),
        (30,1.42,5.99,.80,5.94,.90,5.76)):
        for label,r,a in [('ambiguous_middle',midRate,midAmp),('NA_plus_TTX',txRate,txAmp)]:
            # S3 heading NA, intervening rows labelled 5-HT. Keep ambiguity explicit.
            slopes.append([c,label,ctrlRate,ctrlAmp,r,a,r/ctrlRate,a/ctrlAmp,
                           (a/r)/(ctrlAmp/ctrlRate),a/ctrlAmp-r/ctrlRate])
    save(out/'omit255.tsv','mM count remaining min_per_segment_lo min_per_segment_hi exits_lo exits_hi entries_lo entries_hi',stab)
    save(out/'slope255.tsv','pulse_mM arm control_rate control_amp rate amp rate_ratio amp_ratio implied_duration_ratio amp_ratio_minus_break_even',slopes)
    # Extracellular amount V*C. These scenarios are not assignments of agonist or genotype.
    results=[]
    for r in (.18,.22,.26):
        for k in (3.,3.5,4.,5.):
            results.append([r,k,r*k,r*k-.22*3.5,100*(r*k/(.22*3.5)-1)])
    save(out/'amount255.tsv','volume final_K_mM final_amount_mmol_per_litre_tissue delta_from_0.22_at_3.5 pct_change',results)
if __name__=='__main__':measures(Path(sys.argv[2]),read(Path(sys.argv[1])))
