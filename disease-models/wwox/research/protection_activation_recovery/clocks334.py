"""Illustrations only. Python>=3.10, run from root with one output directory."""
import csv,math,sys
from pathlib import Path
C,M,A=29.35,22.64,1.24
def shape(t):return A*math.exp(-t*(1/M-1/C))
def area(t0,t1,tau):return tau*(math.exp(-t0/tau)-math.exp(-t1/tau))
def q(l,r):return A*area(l,r,M)/area(l,r,C)
def exact(a,b):return math.log(b/a)/(1/a-1/b)
def gap(t,a,b):return math.exp(-t/b)-math.exp(-t/a)
def run(out):
    cross=math.log(A)/(1/M-1/C)
    assert abs(shape(cross)-1)<1e-12
    early=q(0,10);late=q(40,math.inf)
    for l,r,target in [(0,10,early),(40,1200,late)]:
        def mid(t):return math.fsum(math.exp(-(l+(i+.5)*(r-l)/100000)/t)for i in range(100000))
        assert abs(A*mid(M)/mid(C)-target)<1e-7
    a,b=2.17,4.89
    u=exact(a,b);v=exact(1.3,13.3)
    for x,y,z in [(a,b,u),(1.3,13.3,v)]:
        assert abs(max(gap(i*.001,x,y) for i in range(50001))-gap(z,x,y))<1e-7
    with open(out/'clocks334.tsv','w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n')
        wr.writerow('depletion gap_s crossing_ms early_charge late_tail total_charge release_fast release_slow release_ratio second_peak second_early second_tail second_total'.split())
        for d in (.25,.5,.75,1.):
            for t in (0.25,1,2,u,v,5,10,20):
                fast=1-d*math.exp(-t/a);slow=1-d*math.exp(-t/b)
                ratio=slow/fast
                line=[d,t,cross,early,late,q(0,math.inf),fast,slow,ratio,A*ratio,early*ratio,late*ratio,q(0,math.inf)*ratio]
                wr.writerow([format(z,'.9g') for z in line])
    for a,b in [(2.17,4.89),(1.3,13.3)]:
        print(exact(a,b),gap(exact(a,b),a,b))
if __name__=='__main__':run(Path(sys.argv[1]))
