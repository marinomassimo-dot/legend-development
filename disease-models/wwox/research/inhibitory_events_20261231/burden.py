"""Sensitivity exercise only. A multiplicative history model across preparations."""
from math import ceil,log,exp,expm1
from pathlib import Path
import sys
def simulate():
    goal=27.5/57.3
    for s in [.87,.73,.73/.87]:
        # number of identical factors sufficient for a point ratio as small
        count=ceil(log(goal)/log(s))
        assert s**count<=goal<s**(count-1)
        for t in [.05,.1,.25,.5,1.0]:
            a=(1-s)*exp(.100/t)
            if a>1:continue
            yield [s,count,t,a,-log(goal)/(a*t),exp((10.3-8.4)*a*t)]
if __name__=='__main__':
    with (Path(sys.argv[1])/'burden.tsv').open('w') as f:
        print('factor_100ms','count','tau_s','loss_at_zero','extra_histories_per_s','predicted_ratio_if_rates_as_detected',sep='\t',file=f)
        for x in simulate(): print(*(round(k,6) for k in x),file=f,sep='\t')
