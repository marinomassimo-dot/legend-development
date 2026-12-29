"""Illustrative fold change in exp(-delta G/RT) for the indicated direction.
No flux calibration. Fixed amino acid gradients in the table.
"""
from pathlib import Path
from math import exp,log10,isclose
from itertools import product
import csv
P=Path(__file__).parent
def drives(na,dph,mv=0,k=1,gln=1,glu=1):
    voltage=exp(2*96485*mv*.001/(8.314*310))
    return (na*gln*10**dph,10**dph/(na**3*glu*k*voltage),
            -log10(na*gln),log10(na**3*glu*k*voltage))
def write(name,header,rows):
    with (P/(name+'.tsv')).open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        for row in rows:w.writerow([round(x,6) for x in row])
if __name__=='__main__':
    grid=list(product((.9,1,1.1,1.2,1.4),(-.2,-.1,0,.1,.25),(0,10),(1,1.5)))
    for r,h,v,k in grid:
        s,e,hs,he=drives(r,h,v,k)
        assert isclose(drives(r,hs,v,k)[0],1) and isclose(drives(r,he,v,k)[1],1)
        assert isclose(s*drives(1/r,-h,-v,1/k)[0],1)
        assert isclose(e*drives(1/r,-h,-v,1/k)[1],1)
    write('gradients','Na_i_o_fold d_pHi_pHo depol_mV K_o_i_fold SNAT3_out GLT1_in SNAT3_break_even GLT1_break_even',
          ((*r,*drives(*r)) for r in grid))
    write('reserve','alpha2_share alpha2_fraction_lost alpha1_needed_fold',
          ((f,d,1+f*d/(1-f)) for f,d in product((.5,.75,.9),(.1,.25,.4))))
