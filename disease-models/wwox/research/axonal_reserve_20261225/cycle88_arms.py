"""Aggregate consistency checks on reported protein-normalized total glutathione."""
from pathlib import Path
import math,sys,csv
out=Path(sys.argv[1])
# PMID 32316268 figure 2. Means and SEM, n=7 per arm.
# Order vehicle WT, NAC WT, vehicle deletion, NAC deletion.
m=[3.98,4.53,3.45,3.49]
s=[.19,.09,.29,.27]
delta=(m[1]-m[0])-(m[3]-m[2])
se=math.sqrt(sum(v*v for v in s))
df=se**4/sum(v**4/6 for v in s)
with (out/'cycle88_NAC.tsv').open('w') as stream:
    p=csv.writer(stream,delimiter='\t',lineterminator='\n')
    p.writerow('wt_change loss_change difference independent_se welch_df abs_statistic'.split())
    p.writerow([round(x,6) for x in (m[1]-m[0],m[3]-m[2],delta,se,df,abs(delta/se))])
# PMID 35453462 text accompanying Figure 6A. Conventional two-arm F for n1=n2,
# reported SEM. Sensitivity allows even "5" to be rounded to the nearest 0.1.
with (out/'cycle88_lps.tsv').open('w') as stream:
    p=csv.writer(stream,delimiter='\t',lineterminator='\n')
    p.writerow('comparison control_mean contrast_mean control_sem contrast_sem reported_F estimated_F approximate_lower approximate_upper'.split())
    for name,x,y,a,b,f in [('WT_LPS',5,4.29,.14,.02,11.618),('loss_LPS',4.55,4.31,.02,.02,19.835),('baseline',5,4.55,.14,.02,21.361)]:
        h=.055 if x==5 else .01
        p.writerow([name,x,y,a,b,f,round((x-y)**2/(a*a+b*b),5),round((x-y-h)**2/((a+.005)**2+(b+.005)**2),5),round((x-y+h)**2/((a-.005)**2+(b-.005)**2),5)])
