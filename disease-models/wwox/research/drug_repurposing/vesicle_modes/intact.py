"""Unclustered exact U tails, assuming no ties. No extension of independent n to cultures."""
from tools_vt import *
from math import comb
from functools import lru_cache
@lru_cache(None)
def cdf(i,j,x):
    if x<0:return 0
    if i*j<=x:return comb(i+j,i)
    return cdf(i-1,j,x-j)+cdf(i,j-1,x)
rows=[]
for ep,i,j,u in [('EPSC',24,19,55),('mini_amp',17,16,72)]:
    rows.append([ep,i,j,u,1-u/(i*j),min(1,2*cdf(i,j,u)/comb(i+j,i))])
write('intact_rank','endpoint expressing control reportedU largerFraction noTiesTwoSided',rows)
