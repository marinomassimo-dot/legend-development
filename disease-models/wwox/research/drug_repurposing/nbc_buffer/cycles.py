"""Two independent stress tests. No mapping from RNA to rate or concentration."""
from pathlib import Path
from math import exp,log,isclose
from itertools import product
import csv
P=Path(__file__).parent
def table(name,head,rows):
    with (P/(name+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(head.split())
        for row in rows:w.writerow([round(x,6) if isinstance(x,float) else x for x in row])
def nbc(ni,no,phdiff,co2,voltage):
    # For equal apparent pK, carbonate system in local equilibrium, 1 sodium to 2 bicarbonate.
    b=co2*10**phdiff
    rev=1000*8.314*310/96485*log(ni/no*b*b)
    return rev,voltage-rev,'in' if voltage>rev else ('out' if voltage<rev else 'balanced')
def series(t,capacity=1,clearance=1,n=5):
    # Equal fixed acid equivalents per train. x in units of baseline first pH displacement.
    q=exp(-t*clearance/capacity)
    x=0.
    for i in range(1,n+1):
        peak=x+1/capacity
        after=peak*q
        yield i,x,peak,after
        x=after
def sweep():
    for t,b,c in product([.25,.5,1.,2.,4.],[.75,1.,1.25],[.5,.6,.75,1.,1.25]):
        for row in series(t,b,c):yield t,b,c,*row
if __name__=='__main__':
    grid=product([12,15,18],[145],[-.2,-.15,-.1],[.9,1.,1.1],[-85,-75,-65])
    table('direction','Na_i_mM Na_o_mM pHi_minus_pHo CO2_i_o Vm_mV Erev_mV inward_margin_mV direction',
          ((*x,*nbc(*x)) for x in grid))
    table('trains','gap_tau buffer_fraction clearance_fraction train before peak after_gap',sweep())
