"""Diagnostic scenarios, not measurements. Arbitrary reference drives, no biological parameter fit."""
from slots import dump,Path,sys
import math
def run(out):
    x=[]
    rt=8.314462618*(273.15+34)/96485.33212*1000
    for name,q in [('control',.87),('dual',.73),('relative',.73/.87)]:
        for v in (10,30,50,70):
            for g in (1,.95,.9,.8):
                # conditioned / unconditioned current = effective conductance ratio * remaining drive ratio
                delta=v*(1-q/g)
                f=math.exp(delta/rt)
                u=(f-1)*10
                x.append(dict(case=name,ratio=round(q,7),drive_mV=v,conductance_ratio=g,shift_mV=round(delta,5),ideal_Cl_fold=round(f,6),ideal_dCl_at10_mM=round(u,5),net_pC_if100_um3=round(u*96485.33212*1e-6*100,5)))
                assert abs(g*(1-delta/v)-q)<1e-10
    dump(out/'required.tsv',x)
    y=[]
    for r in (.8,1,1.1,.87/.73,1.3):
        y.append(dict(test_reference=round(r,8),conditioned=round(.73*r,8),control_conditioned=.87,difference=round(.73*r-.87,8)))
    dump(out/'intercept.tsv',y)
if __name__=='__main__':run(Path(sys.argv[1]))
