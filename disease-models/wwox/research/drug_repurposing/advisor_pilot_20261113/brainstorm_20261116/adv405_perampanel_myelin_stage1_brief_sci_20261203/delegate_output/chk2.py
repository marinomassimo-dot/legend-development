import numpy as np, math
from math import erfc
def sf_central(df,t):
    x=np.linspace(t,t+400,400001)
    pdf=math.gamma((df+1)/2)/(math.sqrt(df*math.pi)*math.gamma(df/2))*(1+x**2/df)**(-(df+1)/2)
    return np.trapezoid(pdf,x)
def tcrit(df,a):
    lo,hi=0,60
    for _ in range(40):
        mid=(lo+hi)/2
        if sf_central(df,mid)>a: lo=mid
        else: hi=mid
    return lo
def nct_sf(df,nc,c):
    s=np.linspace(1e-6,6,40001)
    f=np.exp(math.log(2)+(df/2)*math.log(df/2)-math.lgamma(df/2)+(df-1)*np.log(s)-df*s**2/2)
    sf=0.5*np.array([erfc((c*si-nc)/math.sqrt(2)) for si in s])
    return np.trapezoid(f*sf,s)
def power(df,nc,a2):
    c=tcrit(df,a2/2); return nct_sf(df,nc,c)+(1-nct_sf(df,nc,-c))
for alpha in (0.0167,0.05):
    lo,hi=0.1,4
    for _ in range(25):
        m=(lo+hi)/2
        if power(21,m*2,alpha)<0.8: lo=m
        else: hi=m
    print('pooled df21 alpha',alpha,round(lo,3))
