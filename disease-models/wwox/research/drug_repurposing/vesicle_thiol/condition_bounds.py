"""Sensitivity boundaries using published values and approximate figure readings. No rates inferred in vivo."""
from tools_vt import *
import math
rows=[]
for name,base,withP in [('NMDA',1.20,1.08),('kainate',1.60,2.30)]:
 for low in [-.02,0,.02]:
    for high in [-.02,0,.02]:
        x=base+low;y=withP+high
        rows.append([name,x,y,x/y,(x-1)/(y-1)])
write('fluor_bounds','agonist glucose_relative pyruvate_relative equal_total_baseline_ratio equal_increment_baseline_ratio',rows)
write('pyr_chemistry','nominal_pyruvate_mM time_sec peroxide_remaining_fraction_if_excess_fixed',[[p,t,math.exp(-2.360*p/1000*t)] for p in [.05,.1,1,2] for t in (1,60,900)])
