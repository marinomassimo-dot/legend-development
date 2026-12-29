"""Static current-balance checks, not a reconstruction of living cells.
python3 boundary252.py OUT. No dataset fitting or transients inferred.
"""
from math import log,exp,isclose
from pathlib import Path
import sys
from ph242 import save
# Apparent extracellular K affinities measured at -80 mV in rat pumps in oocytes,
# PMID 24482245 Fig. 6. Glial α2β2 is a separate sensitivity reference only.
PUMPS={'a1b1':.25,'a3b1':.55,'a2b1':.91,'a2b2_glial_only':3.6}
def scale(k,km):return k/(k+km)
def run(out):
    rows=[];roots=[]
    for temp in (32,37):
        c=1000*8.314462618*(temp+273.15)/96485.33212
        for base in [2.5,3.5,4.5]:
            for delta in [.1,.3,.7,1.0]:
                high=base+delta
                for cell,km in PUMPS.items():
                    shift=scale(high,km)-scale(base,km)
                    assert isclose(shift,km*delta/((base+km)*(high+km)))
                    for f in [.1,.25,.5,.75,1.0]:
                        passive=f*c*log(high/base)
                        limit=passive/shift
                        for pump in [0,5,20,50]:
                            dv=passive-pump*shift
                            rows.append([temp,base,delta,cell,km,f,pump,passive,shift,dv,limit,
                                        int(dv>0),int(dv>=1.5)])
                        # Purely illustrative, sustained outward offset independent of external K.
                        for h in [.5,1.5,3.0]:
                            roots.append([temp,base,cell,km,f,h,base*(exp(h/(c*f))-1),
                                base*f*c/km*(1+km/base)**2])
            # Report local derivative boundary below as well as exact finite interval above.
    save(out/'boundary252.tsv','temp_C Klow_mM deltaK_mM pump Khalf_mM K_fraction Imax_over_G_mV passive_mV occupancy_change high_minus_low_mV balance_mV higher_K_depolarizes mask_1p5mV',rows)
    # Omit repeated derivatives and pure reversal roots, invariant across finite increments.
    roots=sorted(set(tuple(z)for z in roots))
    save(out/'threshold252.tsv','temp_C base_mM pump Khalf_mM K_fraction outward_offset_mV pure_K_increment_mM local_balance_mV',roots)

if __name__=='__main__':run(Path(sys.argv[1]))
