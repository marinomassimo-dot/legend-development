"""Reproduce VM15-B independent synthetic check, discrete durations. Empty cargo at a new ON."""
from tools_vt import write
from math import exp
import numpy as np
from renewal import comp,rv
def cargo(schedule,t,tau):
    acc=0
    for on,off in schedule:
        acc+=min(t,on);t=max(t-on-off,0)
    return 1-exp(-acc/tau)
def calc(k,tau):
    out=[]
    for mult in [1,.6]:
        if k=='independent':
            u=np.array([27,45]);v=np.array([21,45])
            p=rv(v,np.ones_like(v),mult,.1)[0]
            r=rv(u,np.ones_like(u),1,.1)[0]
            val=comp(p,r,tau,np.inf,.1,60)[1][1,-1]
        else:
            durations=[(27,21),(45,45)] if k=='positive' else [(27,45),(45,21)]
            # With only 60 s and earliest third ON at 79.2 s, two cycles suffice.
            val=np.mean([cargo([(i,mult*j),(a,mult*b)],60,tau) for i,j in durations for a,b in durations])
        out.append(val)
    return [*out,out[1]-out[0]]
rows=[]
for k in ('independent','positive','negative'):
    a=calc(k,25);b=calc(k,7)
    rows.append([k,*a,*b,int(a[-1]>=.02 and b[-1]<=.005)])
write('synthetic','association I_before I_after I_gain E_before E_after E_gain example_pass',rows)
write('bound','clock_I clock_E horizon upper_gain_ratio',[[i,e,t,e/i*exp(t*(1/e-1/i))]for i,e in [(36.3,26.5),(25,7)] for t in (10,30,60,120)])
