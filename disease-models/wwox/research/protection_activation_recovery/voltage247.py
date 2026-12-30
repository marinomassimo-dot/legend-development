"""Illustrative electrochemical bounds only. Run python3 voltage247.py OUT.
Published group summaries are never treated as coincident measurements.
Units mM, mV. Equal dissociation constants at the two interfaces.
"""
import sys

if __name__ == "__main__" and any(arg in ("-h", "--help") for arg in sys.argv[1:]):
    print(__doc__)
    raise SystemExit(0)

import csv
from itertools import product
from math import exp,log
from pathlib import Path
VT=26.7
NAO=156.3
def reversal(nai,dp,co2):
    # For 1 Na and 2 HCO3 inward, electrical free energy is -F Vm.
    # Bicarbonate_i/o = CO2_i/o * 10**(pHi - pHo).
    r=co2*10**dp
    return VT*log((nai/NAO)*r*r)

def one(nai,delta,ph,co2,basis=-83.):
    v=basis+delta
    dp=-.02+ph
    threshold=NAO*exp(v/VT)/(co2*10**dp)**2
    depol=reversal(nai,dp,co2)-basis
    margin=delta-depol
    slope=2*VT*log(10.)
    assert abs(reversal(threshold,dp,co2)-v)<1.e-10
    assert abs(reversal(nai,dp+margin/slope,co2)-v)<1.e-10
    # Verify a second calculation using separate electrochemical potentials.
    cost=VT*log(nai/NAO)+v+2*(VT*log(co2*10**dp)-v)
    assert abs(cost+margin)<1.e-10
    return [v,reversal(nai,dp,co2),margin,depol,threshold,margin/slope]

def table(path,head,rows):
    with path.open('w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(head.split())
        for row in rows:
            w.writerow([round(x,6)if isinstance(x,float)else x for x in row])

def run(out):
    rows=[];ranges=[];sens=[]
    for site,delta in [('reference',0),('nearby',5.1),('local',19.2),('stress_voltage_only',14.3)]:
        for nai in [12.1,12.9,13.9,14.2]:
            c=one(nai,delta,0,1)
            rows.append([site,delta,nai]+c)
            for label,vs,ps,cs in [('voltage',(-88,-78),(0,),(1,)),('pH',(-83,),(-.05,.05),(1,)),
                                    ('CO2',(-83,),(0,),(.9,1.1)),('corners',(-88,-78),(-.05,.05),(.9,1.1))]:
                a=[one(nai,delta,p,h,v)[2] for v,p,h in product(vs,ps,cs)]
                ranges.append([site,nai,label,min(a),max(a),
                        'in' if min(a)>0 else ('out' if max(a)<0 else 'ambiguous')])
    for n,dn,dp,basis,ratio in product([10.8,11.5,12.1],[0.,.8,1.8,2.1],[-.05,0,.05],[-88.,-83.,-78.],[.9,1.,1.1]):
        t=one(n+dn,0,dp,ratio,basis)[3]
        sens.append([n,dn,dp,basis,ratio,t,t-5.1,19.2-t,
                     'both_in' if t<5.1 else ('both_out' if t>19.2 else 'split')])
    table(out/'voltage247.tsv','scenario deltaVm Na_i Vm Erev inward_margin required_depolarization Na_i_at_reversal extra_pHi_to_reverse',rows)
    table(out/'corners247.tsv','scenario Na_i uncertainty min_margin max_margin sign',ranges)
    table(out/'switch247.tsv','Na_start delta_Na delta_pH_difference Vm_start CO2_i_over_o threshold nearby_out_margin local_in_margin sign',sens)
if __name__=='__main__': run(Path(sys.argv[1]))
