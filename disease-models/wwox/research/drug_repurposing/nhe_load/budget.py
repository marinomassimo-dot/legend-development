"""Steady-cycle incremental sodium cost. Separate from kinetics and thermodynamic drive."""
import csv,math,itertools
from pathlib import Path
P=Path(__file__).parent
def burden(f,acid,capacity,atp):
    # Normalize to one glutamate offered. Acid from uptake plus fixed other load.
    na=(1+f)/2
    cost=3+na*(1+acid)
    limit=min(capacity,3*atp)
    feasible=max(0,min(1,(limit-na*acid)/(3+na)))
    return cost,cost/3,limit,feasible,max(0,cost-limit)
def drive(na,h,dv,k):
    penalty=na**3*math.exp(2*96485*dv*.001/(8.314*310))*k
    return 10**h/penalty,math.log10(penalty)
def save(name,keys,grid,calc):
    with (P/(name+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(keys.split())
        for row in itertools.product(*grid):w.writerow([*row,*[round(x,7) for x in calc(*row)]])
if __name__=='__main__':
    save('budget','f_NHE other_acid pump_Na ATP_available Na_cost ATP_needed capacity uptake_ceiling Na_unpaid',
         [[0,.5,1],[0,.5,1],[3.5,4,5],[1.2,1.35,1.7]],burden)
    save('drive','Na_ratio delta_pHi_pHo depol_mV K_ratio factor break_even',
         [[1,1.05,1.1,1.2],[0,.05,.1,.15],[0,5],[1,1.25]],drive)
