"""Illustrative Slc1a2 electrochemical limits. No kinetic parameters, no Wwox estimates."""
from pathlib import Path
from math import log,exp
from itertools import product
from interaction249 import dump
import sys
def stop(T,dV,di,do,Na=1.,K=1.,glut=1.):
    # Ratios of activity ratios: Na_i/o, K_o/i and glutamate_i.
    # Reaction cost measured in RT, comparing conditions at fixed glutamate_o.
    vt=8.314462618*(T+273.15)/96.48533212
    a=Na**3 * K * glut * 10**(do-di)*exp(2*dV/vt)
    c=3*(log(Na)+dV/vt)+log(10)*(do-di)+dV/vt+(log(glut)-dV/vt)+(log(K)-dV/vt)
    assert abs(log(a)-c)<1e-10
    return [a,dV-vt/2*c,di+c/log(10),Na*exp(-c/3)]
def make(out):
    rows=[]
    for src,dv,do in [('bath',8.5,-.4),('local',11.2,-.4),('small',2,-.05)]:
        for t,di,na in product([23,35],[0,-.05,-.10,-.15],[1,1.05,1.10]):
            rows.append([src,t,dv,di,do,na,*stop(t,dv,di,do,na)])
    dump(out/'acid263.tsv','case temp_C dV_mV dpHi dpHo Nai_o_ratio equilibrium_factor dV_equal_mV dpHi_equal Nai_o_equal',rows)
    rows=[]
    # Separate contrasts. No simultaneous peak pairing in the source.
    for src,h1,h2,n1,n2 in [('genetic',-.33,-.45,21.9,16.2),('drug',-.48,-.60,33.8,22.1)]:
        for rest,db,dv,external in product([12.1,10,16],[0,-2,2],[0,-5,5],[0,.05,-.05]):
            na=(rest+n1)/(rest+db+n2)
            v=stop(35,dv,h1-h2,external,na)
            rows.append([src,rest,db,dv,external,na,*v,(rest+n1)/v[-1]-n2-rest])
    dump(out/'cancel263.tsv','comparison baseline_mM other_offset_mM dV_mV dpHo Nai_o_ratio equilibrium_factor dV_equal_mV dpHi_equal Nai_o_equal other_offset_equal_mM',rows)
if __name__=='__main__':make(Path(sys.argv[1]))
