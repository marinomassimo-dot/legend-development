"""Exploratory aggregate check assuming six complete pairs in Sedlak Fig S2D.
No participant reconstruction. Standard library. Rounding envelope and point.
"""
import csv
import math
import sys
from pathlib import Path


def tail(t,df):
    # t = sqrt(df)*tan(theta). Integrate cos(theta)^(df-1) by recurrence.
    def integral(theta,k):
        if k==0:
            return theta
        if k==1:
            return math.sin(theta)
        return (math.sin(theta)*math.cos(theta)**(k-1)+(k-1)*integral(theta,k-2))/k
    return 1-integral(math.atan(t/math.sqrt(df)),df-1)/integral(math.pi/2,df-1)


def critical(prob,df):
    lo,hi=0.,20.
    for _ in range(90):
        mid=(lo+hi)/2
        if tail(mid,df)>prob:
            lo=mid
        else:
            hi=mid
    return (lo+hi)/2


assert abs(critical(.05,5)-2.570582)<.000001
assert abs(critical(.05,4)-2.776445)<.000001
out=Path(sys.argv[1])
with (out/'hippocampus.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('n change_mM p t sd_change CI_low CI_high min_positive loo_low loo_high min_loo_t max_possible_loo_p'.split())
    n=6
    for change in (.26,.27,.28):
        for p in (.0405,.041,.0415):
            t=critical(p,n-1)
            se=change/t
            half=critical(.05,n-1)*se
            low_t=math.sqrt((n-2)/n)*math.sqrt(t*t-1)
            vals=[n,change,p,t,se*math.sqrt(n),change-half,change+half,
                  math.ceil(n*t*t/(t*t+n-1)),change-se,change+se,low_t,tail(low_t,n-2)]
            w.writerow([round(x,6) for x in vals])
with (out/'reference.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('hypothetical_abs_GSH_change_pct reference_change_pct apparent_ratio_change_pct'.split())
    for delta in (-5,0,5,10,20):
        for ref in (-10,0,5,10,20):
            w.writerow([delta,ref,round(100*((100+delta)/(100+ref)-1),5)])
