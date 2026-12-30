"""Sensitivity only. No inference of release fractions from pores, currents or quantum dots."""
from fractions import Fraction as F
from common import save
rows=[]
for b in [F(0),F(1,4),F(1,2),F(2,3)]:
 for relative_current in [F(275,573),F(4,5)]:
    # Let all non-transient events empty. A transient event releases r of stored amount.
    # Require the same r in both groups. Only the fraction t of transient events changes.
    max_r=relative_current*(1-b)/(1-b*relative_current)
    for r in [F(0),F(1,5),F(1,4),F(1,2),F(4,5)]:
        reference=1-b*(1-r)
        required=(1-relative_current*reference)/(1-r)
        assert 1-required*(1-r)==relative_current*reference
        assert (required<=1)==(r<=max_r)
        rows.append([float(b),float(relative_current),float(max_r),float(r),float(required),int(required<=1),float(r/reference)])
save('discharge.tsv','ref_transient target_ratio max_fraction_released fraction_released required_transient feasible minimum_ratio',rows)
