"""One-term sensitivities from separate human RFK inhibition curves, not a joint rate model."""
from itertools import product
from math import isclose
import sys
import csv


def fraction(s, product, km, ki):
    return s/(s+km*(1+product/ki))


def replay():
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('scenario base_ATP test_ATP base_ADP test_ADP base_fraction test_fraction '
                    'loss_pct loss_at_5s_per_min_pct FADS2_ATP_only_loss_pct RF_over_Km '
                    'base_FMN_over_Ki delta_FMN_over_Ki RF_fraction_before RF_fraction_after '
                    'fixed_FMN_RF_multiplier'.split())
    cases = [('ATP_alone',0,0),('constant_ratio',50,25),('fixed_ADP',50,50),
             ('ADP_increase',50,200)]
    for name,d0,d in cases:
        a0,a = 1400.,700.
        initial = fraction(a0,d0,30,33)
        end = fraction(a,d,30,33)
        rel = end/initial
        # The second step has a different enzyme, isoform and assay.
        fads = fraction(a,0,8.10,1)/fraction(a0,0,8.10,1)
        for x,y in product([0.1,1.,10.],[0.,0.1,1.]):
            # Independent thought experiment on the riboflavin axis.
            dy = (1/rel-1)*(x+1+y)
            v0 = fraction(x,y,1.,1.)
            v1 = fraction(x,y+dy,1.,1.)
            assert isclose(v1/v0,rel,abs_tol=1e-14)
            # Alternative solution, vary free substrate and hold FMN fixed.
            k = rel*(1+y)/(1+y+x*(1-rel))
            assert isclose(fraction(k*x,y,1.,1.),v1,abs_tol=1e-14)
            numbers = (initial,end,100*(1-rel),100*(1-rel)/12,100*(1-fads),x,y,dy,v0,v1,k)
            writer.writerow([name,int(a0),int(a),d0,d]+[f'{z:.7f}' for z in numbers])


if __name__ == '__main__':
    replay()
