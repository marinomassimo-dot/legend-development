import numpy as np, math
from math import comb, log, erfc
for k in (4,5,6,8): print('unp',k,2/comb(2*k,k))
for k in (5,6,7,8): print('sign',k,2/2**k)
print('one-sided 4',1/comb(8,4))
print([round(log(1/x),3) for x in (0.74,0.8,0.85,0.9)], log(1.26), log(1.2))
for d in (1.51,1.74,1.16,1.45):
    print(d,[round(x/d,3) for x in (0.301,0.223,0.140,0.095)])
print('14/arm', 0.301/1.10, 0.223/1.10)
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
def be(n,a,paired=False):
    df=n-1 if paired else 2*n-2
    f=(lambda d:d*math.sqrt(n)) if paired else (lambda d:d*math.sqrt(n/2))
    lo,hi=0.1,4
    for _ in range(25):
        m=(lo+hi)/2
        if power(df,f(m),a)<0.8: lo=m
        else: hi=m
    return lo
for n in (6,8,10,14): print('unp',n,round(be(n,0.05),3))
print('holm8',round(be(8,0.0167),3))
print('paired8',round(be(8,0.05,True),3),round(be(8,0.0167,True),3))
# TOST power, true diff 0, n per arm 8, margin m in SD units
def tost(n,m,a=0.05):
    df=2*n-2; c=tcrit(df,a); nc=m*math.sqrt(n/2)
    # power = P(-c< ... ) with T shifted: P(T0 in (-nc'+c , nc'-c)) where T0 central scaled; use s integration
    s=np.linspace(1e-6,6,40001)
    f=np.exp(math.log(2)+(df/2)*math.log(df/2)-math.lgamma(df/2)+(df-1)*np.log(s)-df*s**2/2)
    lim=nc/s-c  # need |Z|<nc/s... T0=Z/s; need |Z/s|<nc - c ... careful
    # condition: (Z+nc)/s>c and (Z-nc)/s<-c  => |Z|< nc - c*s
    h=np.maximum(nc-c*s,0)
    p=np.array([1-erfc(x/math.sqrt(2)) for x in h])
    return np.trapezoid(f*p,s)
for m in (1.0,1.25,1.5,2.0): print('tost',m,round(tost(8,m),3))
for marg,name in ((0.223,'20'),(0.301,'26')):
    print(name,[round(tost(8,marg/sd),2) for sd in (0.10,0.15,0.20,0.30)])
    for n in (8,14,20):
        lo,hi=0.02,0.6
        for _ in range(25):
            mid=(lo+hi)/2
            if tost(n,marg/mid)>0.8: lo=mid
            else: hi=mid
        print(name,n,round(lo,3))
