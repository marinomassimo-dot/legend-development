"""Public mosaic. Within-profile co-detection with exact conditional count support.
python3 overlap250.py CACHE OUT
"""
import sys
import numpy as np
from pathlib import Path
from math import comb
from balance227 import support
from oxidant248 import load
from interaction249 import dump
def distribution(n,x,y):
    # random overlap of sets of size x and y within n profiles
    lo=max(0,x+y-n);hi=min(x,y)
    p=np.asarray([comb(x,j)*comb(n-x,y-j)/comb(n,y)for j in range(lo,hi+1)])
    assert abs(p.sum()-1)<1e-10
    return lo,p
def run(cache,out):
    gs,a,d,z,s,lit,c,m=load(cache)
    k=z[:,gs.index('Kcnq5')]>0
    table=[]
    for label,genes in [('Gpx1',['Gpx1']),('Gss',['Gss']),('synthesis',['Gclc','Gclm','Gss']),('Kcnq2',['Kcnq2'])]:
        y=z[:,[gs.index(t)for t in genes]].sum(1)>0
        for bins in [5,1,10]:
            sets=support(m['ctxPV'],c,a,d,bins)
            for scheme in ['within','pooled']:
                for arm in [0,1,2]:
                    pop=[b[arm]for b in sets]
                    ids=np.concatenate(pop)
                    if scheme=='pooled':pop=[ids]
                    p=np.ones(1)
                    mean=0; base=0; movable=0
                    for idx in pop:
                        n=len(idx);r=int(k[idx].sum());t=int(y[idx].sum())
                        lo,pdf=distribution(n,r,t)
                        p=np.convolve(p,pdf)
                        base+=lo
                        mean+=r*t/n
                        if len(pdf)>1:movable+=n
                    n=len(ids); r=k[ids].sum();t=y[ids].sum()
                    v=(k[ids]&y[ids]).sum()
                    assert base<=v<base+len(p) and abs(p.sum()-1)<1e-8
                    assert abs(mean-base-(np.arange(len(p))@p))<1e-7
                    order=base+np.searchsorted(p.cumsum(),[.025,.975])
                    table.append([label,bins,scheme,arm,n,len(set(s[ids])),r,t,v,r-v,t-v,n-r-t+v,mean,base,base+len(p)-1,
                        movable,*order,p[:v-base+1].sum(),p[v-base:].sum()])
    dump(out/'overlap250.tsv','endpoint bins scheme arm n mice K_detect other_detect both only_K only_other neither expected low high free_profiles q025 q975 lower_mass upper_mass',table)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
