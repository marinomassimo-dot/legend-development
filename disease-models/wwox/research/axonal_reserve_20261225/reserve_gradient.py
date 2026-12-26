"""Illustrative electrochemical bounds for SLC6A8. No inferred flux or cellular ion levels."""
from math import exp
import sys
from pathlib import Path
from pv_transfer import save


def eq(na,cl,v):
    # 2 Na+, 1 Cl-, 1 neutral creatine. Vm inside relative to outside, in mV.
    return (140/na)**2*(120/cl)*exp(-v*0.001*96485/(8.314*310))


if __name__=='__main__':
    rows=[]
    for na in [10,15,20,30]:
        for cl in [5,10,20]:
            for v in [-75,-65,-55,-45]:
                r=eq(na,cl,v)
                rows.append([na,cl,v,r,r/eq(10,5,-75),r/100,r/500])
    save(Path(sys.argv[1])/'reserve_gradient.tsv',
         'Na_in_mM Cl_in_mM Vm_mV limiting_ratio relative_to_reference margin_at_100 margin_at_500',rows)
