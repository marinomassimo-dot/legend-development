"""Instantaneous upper bound at clamped ions. All concentrations mM. No RNA to protein conversion."""
from pathlib import Path
import numpy as np,csv,itertools
P=Path(__file__).parent
iso=dict(a1b1=(11.,2.63,.25),a1b2=(6.2,1.79,.67),a2b1=(10.6,2.39,.91),a2b2=(6.8,1.55,3.6))
def atp(a,k):
    return a/(a+k)
def ion(pair,n,k,h=1.5):
    m,b,w=iso[pair]
    return 1/(1+(m/n)**b)/(1+(w/k)**h)
def run():
    with (P/'ceiling.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('kATP reference_ATP ATP_cap minimum_capacity capacity ATP_required max_fraction'.split())
        for km,a,b,f in itertools.product([.05,.25,1.02,2.71],[.7,1.,1.3,1.5],[1.,1.3,1.5,2.,np.inf],[.4,.6,.75,.9,1.]):
            base=atp(a,km)
            bound=1 if np.isinf(b) else atp(b,km)
            req=base*km/(f-base) if f>base else np.inf
            w.writerow(np.round([km,a,b,base/bound,f,req,f*bound/base],6))
    with (P/'pairing.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('pair K_Hill Na_rest Na_increment K_increment rest fraction increment fractional_change'.split())
        for pair,h,na,dn,dk in itertools.product(iso,[1.,1.5,2.],[6.,9.,12.,16.,20.],[0.,2.,5.,10.],[0.,2.,5.,8.]):
            r=ion(pair,na,3.,h)
            a=ion(pair,na+dn,3.+dk,h)
            w.writerow([pair,h,na,dn,dk,*np.round([r,a,a-r,a/r-1],6)])
if __name__=='__main__':run()
