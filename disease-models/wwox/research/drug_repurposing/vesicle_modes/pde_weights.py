"""What relative per-transcript gain would be needed to overcome dilution? Not an occupancy estimate."""
from tools_vt import *
import numpy as np
def summarize():
    z=load('pde_wwox.tsv','mode site weight feature')
    rows=[]
    for (mode,site,wt,f),p in z.items():
        if f!='Pde3a':continue
        v=z[mode,site,wt,'Pde3b']
        for ref in ('','_NT','_ST'):
            a,b,c,d=[float(r[tag+ref]) for r in (p,v) for tag in ('I','E')]
            # For positive a-b use k > (d-c)/(a-b) as the break-even condition.
            def ratio(k):return (k*a+c)/(k*b+d)if k*b+d>0 else None
            rows.append([mode,site,wt,ref.lstrip('_')or 'Wwox',a,b,c,d,*[ratio(q)for q in (1,.912/.416,1.13/.054)],(d-c)/(a-b)if a>b and d>=c else None])
    write('pde_weight','mode site weight arm A_I A_E B_I B_E equal biochemical_limit docking_scenario crossover_if_A_up_B_down',rows)
if __name__=='__main__':summarize()
