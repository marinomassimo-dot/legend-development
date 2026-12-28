"""Descriptive reconstruction from group parameters in PMID 21940435 Fig 2. Not individual fits."""
from statecell import save
from pathlib import Path
import math,sys

A,T,B,U=32.8,9.5,20.5,25.6
cross=math.log(A/B)/(1/T-1/U)
def exposure(a,t,h):return a*t*(1-math.exp(-h/t))
lo,hi=0.,180.
for _ in range(120):
    m=(lo+hi)/2
    if exposure(A,T,m)>exposure(B,U,m):lo=m
    else:hi=m
rows=[]
for h in sorted([0,5,cross,10,15,20,hi,30,45,60,90,120]):
    rows.append([h,A*math.exp(-h/T),B*math.exp(-h/U),exposure(A,T,h)/100,exposure(B,U,h)/100])
save(Path(sys.argv[1])/'window162.tsv','seconds control_pct deletion_pct control_integral_s deletion_integral_s',rows)
assert abs(A*math.exp(-cross/T)-B*math.exp(-cross/U))<1e-8
assert abs(exposure(A,T,hi)-exposure(B,U,hi))<1e-8
