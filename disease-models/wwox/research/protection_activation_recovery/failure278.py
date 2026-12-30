"""Sensitivity of second-pulse conclusions to the omitted denominator.
Group 20/10 Hz PPR from PMID 42501328 STAR Methods. Deliberately hypothetical values.
Run python3 failure278.py OUT. No sampling inference.
"""
from pathlib import Path
import sys
from interaction249 import dump
def run(out):
    rows=[]
    for gap,p,q in [(50,.73,.63),(100,.73,.67)]:
        for first in (.9,1,1.1,1.2):
            for s,t in ((1,1),(.98,.98),(.98,.85),(.85,.98)):
                # Constant response among retained trials. Omitted trials assigned zero for illustration.
                # This is NOT a valid reconstruction if the other member of the pair succeeded.
                rows.append([gap,p,q,first,s,t,p/q,(s*p)/(t*q),first*q/p,t*first*q/(s*p)])
    dump(out/'failure278.tsv','interval_ms ctrl_ppr pam_ppr first_ratio ctrl_retained pam_retained first_break_even_success first_break_even_all second_success second_all',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
