"""Small two-site sensitivity analysis and separate kinetic example for window264.md.
Run python3 spread264.py OUT. No currents or clinical predictions are fitted here.
"""
from pathlib import Path
from math import exp, log, isclose
import sys
from interaction249 import dump
from profile264 import joint

def run(out):
    base,ki=12.1,146
    vt=25.35
    stop=1e6*(base/156.3)**3*(2.5/ki)*10**.03*exp(-166/vt)
    scenarios=[]
    for n in (1,3,7):
        for load in (1,4,10,20):
            for f in (0,.25,.5,.75,1):
                # Donor has one unit volume, receiver n. Each exchanged sodium
                # is accompanied by opposite potassium movement at fixed volume.
                move=f*n*load/(1+n)
                dn=(load-move,move/n)
                assert isclose(sum((dn[0],n*dn[1])),load)
                costs=[]
                for i in dn:
                    a=1+i/base;k=ki/(ki-i)
                    costs.append(joint(a,k,1,0,0)[-1])
                raw=(1+load/base)**3*ki/(ki-load)
                threshold='NA' if not f else (costs[1]-1)/(raw-costs[0]+costs[1]-1)
                mean=(costs[0]+n*costs[1])/(1+n)
                assert mean<=(raw+n)/(1+n)+1e-8
                scenarios.append([n,load,f,*dn,*costs,mean,threshold,stop,mean*stop])
    dump(out/'share264.tsv','receiver_volume excess_mM fraction dNa_donor dNa_receiver stop_D stop_R mean break_even_donor_weight base_nM mean_stop_nM',scenarios)
    rates=[]
    for t in (0,.001,.01,.1,1,10,100):
        ratio=lambda v,k:v*(1+t)/(k+t)
        rates.append([t,ratio(.16,.19),ratio(.155,.195),ratio(.165,.185)])
    dump(out/'rate264.tsv','substrate_over_Km relative_rate round_low round_high',rates)
    # Dimensionless sign examples. Non-stoichiometric leaks excluded.
    rows=[]
    for m in (2,3):
        for d in (-.1,-.15):
            for q in (.95,1,1.05):
                a,k=1.1,1.4
                lo=vt*(log(a)+m*(log(q)+d*log(10)))/(m-1)
                hi=vt*(-3*log(a)-log(k)+d*log(10))/2
                cost=a**(3*m-1)*k**(m-1)*q**(2*m)*10**((m+1)*d)
                assert isclose(2*(lo-hi)*(m-1)/vt,log(cost))
                rows.append([m,d,q,lo,hi,hi-lo,cost])
    dump(out/'stoich264.tsv','n_bicarb d q lower_mV upper_mV width_mV cost',rows)

if __name__=='__main__':run(Path(sys.argv[1]))
