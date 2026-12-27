"""Illustrative material balance. No fitted or imputed WWOX fluxes."""
import csv
from fractions import Fraction as Q
with open(__file__.replace('stress.py','stress.tsv'),'w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('scenario arm initial_GSH_pairs available_NADPH GSR_capacity recovered_per_gap supported_bouts minimum_initial_for_5'.split())
 for label,P,Vb,Rg in [('co_limit',90,85,200),('NADPH_limit',60,85,200),('B2_no_effect',90,70,200),('no_added_GSH',90,85,150),('full_refill_B2',100,100,200)]:
  for a in ('base','gGC','B2','gGC+B2'):
   r=Q(Rg if 'gGC' in a else 150,100)
   v=Q(Vb if 'B2' in a else 70,100)
   q=min(Q(1),v,Q(P,100))
   n=(r-1)//(1-q)+1 if q<1 else 'unbounded_in_model'
   w.writerow([label,a,float(r),P/100,float(v),float(q),n,float(1+4*(1-q))])
