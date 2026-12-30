"""Structural identifiability exercise only. All rates and time points are invented and dimensionless."""
from common import *
from math import exp,prod,factorial
from itertools import permutations
def complete(t, rates):
    # Independent serial exponential residence times, distinct rates.
    rates=tuple(rates)
    assert min(rates)>0 and len(set(rates))==len(rates)
    return 1-sum(exp(-k*t)*prod(u/(u-k) for u in rates if u!=k) for k in rates)
def discrete(t,rates):
    # Independent check by uniformization of a serial continuous-time chain.
    if not t:return 0
    z=max(rates);n=len(rates)
    a=np.eye(n+1)
    for i,k in enumerate(rates):a[i,i]-=k/z;a[i,i+1]=k/z
    x=np.eye(n+1)[0];out=0.;p=exp(-z*t)
    for j in range(160):
        out+=p*x[-1];x=x@a;p*=z*t/(j+1)
    return out
def main():
    rows=[];sens=[];max_error=0
    tm=[0,.25,.5,1.,2.,3.,5.,8.,12.,24.]
    for j,r in enumerate(permutations((1.,.2,.5))):
        for t in tm:
            v=[complete(t,r[:k])for k in range(1,4)]
            for k,value in enumerate(v,1):
                max_error=max(max_error,abs(value-discrete(t,r[:k])))
            assert -1e-12<=v[2]<=v[1]+1e-12 and v[1]<=v[0]+1e-12 and v[0]<=1+1e-12
            assert np.isclose(v[2],complete(t,(1.,.2,.5)),rtol=0,atol=1e-12)
            rows.append([j+1,*r,t,*v])
    assert max_error<1e-12
    for t in tm:
        for slow,fast in ((.1,1.),(.2,1.),(.5,1.),(.95,1.)):
            u,p=complete(t,[slow]),complete(t,[fast])
            x,y=complete(t,[slow,fast]),complete(t,[fast,slow])
            assert abs(x-y)<1e-12
            sens.append([t,slow,fast,u,p,p-u,x,y])
    save('illustration_stages.tsv','case coat_rate pump_rate load_rate time uncoated early_gradient loaded',rows)
    save('illustration_contrast.tsv','time slow fast uncoated_slow_coat uncoated_slow_pump contrast gradient_slow_coat gradient_slow_pump',sens)
    print('Largest absolute check error',max_error)
if __name__=='__main__':main()
