import math, os, sys
from fractions import Fraction
out=[]
P=out.append
# A
def B(V,Mg): return 1/(1+(Mg/3.57)*math.exp(-0.062*V))
Vs=[-79.25,-75.51,-73.62,-60,-50,-40,-30]
P("## Table A (Mg=1.3)\n\n| V mV | B | fold over B(-73.62) | fold over B(-79.25) |\n|---|---|---|---|")
for V in Vs:
    P(f"| {V} | {B(V,1.3):.5f} | {B(V,1.3)/B(-73.62,1.3):.4f} | {B(V,1.3)/B(-79.25,1.3):.4f} |")
P("\n| Mg | B(-73.62)/B(-79.25) | B(-50)/B(-73.62) | B(-40)/B(-73.62) |\n|---|---|---|---|")
for Mg in (1.0,2.0):
    P(f"| {Mg} | {B(-73.62,Mg)/B(-79.25,Mg):.4f} | {B(-50,Mg)/B(-73.62,Mg):.4f} | {B(-40,Mg)/B(-73.62,Mg):.4f} |")
# B
def betacf(a,b,x):
    qab=a+b;qap=a+1;qam=a-1;c=1;d=1-qab*x/qap
    d=1/d if abs(d)>1e-300 else 1e300;h=d
    for m in range(1,500):
        m2=2*m
        aa=m*(b-m)*x/((qam+m2)*(a+m2));d=1+aa*d;d=1/d if abs(d)>1e-300 else 1e300
        c=1+aa/c;h*=d*c
        aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2));d=1+aa*d;d=1/d if abs(d)>1e-300 else 1e300
        c=1+aa/c;de=d*c;h*=de
        if abs(de-1)<1e-15:break
    return h
def ibeta(a,b,x):
    if x<=0:return 0.0
    if x>=1:return 1.0
    bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x))
    if x<(a+1)/(a+b+2):return bt*betacf(a,b,x)/a
    return 1-bt*betacf(b,a,1-x)/b
def tcdf(t,df):
    x=df/(df+t*t);p=0.5*ibeta(df/2,0.5,x)
    return 1-p if t>0 else p
def tq(p,df):
    lo,hi=0.0,1000.0
    for _ in range(200):
        mid=(lo+hi)/2
        if tcdf(mid,df)<p:lo=mid
        else:hi=mid
    return (lo+hi)/2
assert abs(tq(0.975,4)-2.776445)<1e-5
SD=3.9*math.sqrt(5)
P(f"\n## Table B (SD = {SD:.4f})\n\n| h | n exact t | t at n | n normal |\n|---|---|---|---|")
for h in (3,5,10):
    n=2
    while tq(0.975,n-1)*SD/math.sqrt(n)>h:n+=1
    P(f"| {h} | {n} | {tq(0.975,n-1):.4f} | {math.ceil((1.96*SD/h)**2)} |")
# C
def cdf(k,n,q):
    return sum(math.comb(n,i)*q**i*(1-q)**(n-i) for i in range(0,k+1))
def cond(n,q1,q2,mirror):
    k=(4*n)//10
    if not mirror:
        return cdf(k,n,q1)<=0.05 and cdf(k,n,q2)>=0.80
    return 1-cdf(k,n,q2)<=0.05 and 1-cdf(k,n,q1)>=0.80
def smallest(q1,q2,mirror):
    N=400
    ok=[cond(n,q1,q2,mirror) for n in range(1,N+10)]
    for n in range(1,N+1):
        if all(ok[n-1:n+10]):return n
    return None
for mirror,name in ((False,"C main (reject E1)"),(True,"C mirror (reject E2)")):
    P(f"\n## Table {name}: smallest n; rows q1, cols q2\n\n| q1\\q2 | 0.00 | 0.10 | 0.20 |\n|---|---|---|---|")
    for q1 in (0.6,0.7,0.8):
        P(f"| {q1} | "+" | ".join(str(smallest(q1,q2,mirror)) for q2 in (0.0,0.1,0.2))+" |")
# D
r=Fraction(36,42)
P("\n## Table D\n\n| nb | slices/arm | arms | total slices | animals (1.75/animal) | animals (1 slice per arm per animal) |\n|---|---|---|---|---|---|")
for nb in (9,13):
    s=math.ceil(Fraction(nb)/r)
    for a in (3,4,5,7,9):
        t=a*s
        P(f"| {nb} | {s} | {a} | {t} | {math.ceil(Fraction(t)/Fraction(7,4))} | {s} |")
here=os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here,"RESULT_BLIND_RECOMPUTE.md"),"w").write("# ADV-382 blind recompute\n\n"+"\n".join(out)+"""

## Assumptions
- Table B: SD=3.9*sqrt(5); t quantile via regularized incomplete beta + bisection (checked t(0.975,4)=2.7764); n starts at 2.
- Table C: floor(0.40 n) computed in integers as (4n)//10; n searched 1..400 (+9 window); None = not found. q2=0 gives P(k<=f)=1.
- Table D: exact fractions for ceilings.

I did not read the repository.
""")
print("\n".join(out))
