"""Descriptive sensitivity only. Opposite corners do not estimate probability."""
from itertools import product
from statecell import save
from pathlib import Path
import math,sys

rows=[]
for i,j,k,l in product([-1,1],repeat=4):
    a,t,b,u=32.8+i*3.9,9.5+j*1.8,20.5+k*3.2,25.6+l*5.5
    cross=math.log(a/b)/(1/t-1/u)
    ratio60=b*u*(1-math.exp(-60/u))/(a*t*(1-math.exp(-60/t)))
    rows.append([a,t,b,u,cross,ratio60,b*u/(a*t)])
save(Path(sys.argv[1])/'interval162.tsv','amplitude_WT tau_WT amplitude_KO tau_KO crossover relative_area60 relative_area_infinite',rows)
