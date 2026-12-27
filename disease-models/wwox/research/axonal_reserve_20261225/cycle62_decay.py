"""Illustrative overlap null, not a reconstruction of individual IPSCs. PMID 41671086 Fig. 4P–U."""
from math import exp
from pathlib import Path
import sys
from pv_transfer import save

def peak(frequency, tau, pulses):
    rho=exp(-1000/(frequency*tau))
    x=1.
    for p in pulses:
        x=p+rho*x
    return x
rows=[]
for tc,td in [(34,43),(32,45),(36,41),(34,34)]:
    for s in [0,-.08,.08]:
        # Four equally spaced increments around one fitted mean, constrained by the reference fifth peak.
        v=[s*(j-1.5) for j in range(4)]
        b=(1.22-peak(40,tc,v))/(peak(40,tc,[1]*4)-peak(40,tc,[0]*4))
        pulses=[b+x for x in v]
        assert min(pulses)>0 and abs(peak(40,tc,pulses)-1.22)<1e-8
        for hz in [20,40,100]:
            a,c=[peak(hz,t,pulses) for t in (tc,td)]
            rows.append([tc,td,s,hz,*pulses,a,c,c-a,(c-a)/.32 if hz==40 else 'NA'])
save(Path(sys.argv[1])/'cycle62_decay.tsv','control_ms shifted_ms step hz add2 add3 add4 add5 peak5_control peak5_shifted delta frac_of_approx_40hz_gap',rows)
