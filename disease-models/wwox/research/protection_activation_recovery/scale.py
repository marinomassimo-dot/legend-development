"""Descriptive sensitivity only. Augustin et al. PMID 30324610 Fig. 2E and Results.
Usage python3 -B scale.py OUT. No slice observations or covariance estimated.
"""
from pathlib import Path
import sys,csv
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
axes=['vehicle','C10','perampanel','both']
power=[1690,1088,1621,144.7]
lo=[1192,393,681,15.6]
hi=[2191,1782,2562,274]
n=[21,8,10,11]
v,a,b,ab=power
scenarios=[
 ('observed',ab),
 ('best_single',min(a,b)),
 ('additive_reductions',a+b-v),
 ('multiplicative_remaining',a*b/v),
 ('additive_min_corner',lo[1]+lo[2]-hi[0]),
 ('additive_max_corner',hi[1]+hi[2]-lo[0]),
 ('multiplicative_min_corner',lo[1]*lo[2]/hi[0]),
 ('multiplicative_max_corner',hi[1]*hi[2]/lo[0])]
with (out/'scale.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['group','mean_uV2','reported_low','reported_high','reported_n','percent_of_control'])
    for i,x in enumerate(axes):w.writerow([x,power[i],lo[i],hi[i],n[i],round(100*power[i]/v,4)])
with (out/'scale_sensitivity.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['contrast','unconstrained_power','observed_minus_model'])
    for name,p in scenarios:w.writerow([name,round(p,4),round(ab-p,4)])
