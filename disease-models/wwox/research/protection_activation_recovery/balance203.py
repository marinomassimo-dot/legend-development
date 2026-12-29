"""Audit one-pass equivalents, not rates, pools, compartment mixing or patient exposure."""
import csv,sys
from itertools import product
from pathlib import Path
from fractions import Fraction
def grid():
    # 1 incoming odd-chain propionyl equivalent normalizes both routes.
    # c5 = share reaching the compartment via a C5 body activated by SCOT
    # remainder = direct C7. No intact free C3 assumed.
    for i,j in product(range(21),repeat=2):
        c5=Fraction(i,20)
        returned=Fraction(j,20)
        net=returned-c5
        assert -1<=net<=1 and (c5!=1 or net<=0)
        yield [float(x)for x in [c5,1-c5,returned,net,max(0,net)]]
if __name__=='__main__':
    with open(Path(sys.argv[1])/'balance203.tsv','w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('via_C5_SCOT direct_C7 returned_as_succinyl_CoA net_first_pass upper_extra_C4_from_positive_net'.split())
        w.writerows(grid())
