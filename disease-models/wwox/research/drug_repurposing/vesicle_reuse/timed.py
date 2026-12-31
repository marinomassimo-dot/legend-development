"""Re-expression of reported approximate mixed-population components, not refitting traces."""
import math
from paired_summary import save
def f(t,r,a,s):
    return -a*math.expm1(-r*t)-(1-a)*math.expm1(-s*t)
def vals(t):
    return f(t,27,.7,1.9),f(t,54,.2,2.02),f(t,6.9,1,0)
def gap(t,j):
    x=vals(t);return x[j]-x[2]
def root(j):
    lo=.001;hi=1.
    assert gap(lo,j)>0>gap(hi,j)
    for i in range(60):
        b=(hi+lo)/2
        if gap(b,j)>0:lo=b
        else:hi=b
    return (lo+hi)/2
out=[]
for ms in sorted([1,5,10,20,50,100,200,500,1000,2000,5000,1000*root(0),1000*root(1)]):
    a,b,c=vals(ms/1000)
    out.append(dict(ms=ms,glu=a,gaba=b,both=c,gluLessBoth=a-c,gabaLessBoth=b-c))
save('timed.tsv',out)
