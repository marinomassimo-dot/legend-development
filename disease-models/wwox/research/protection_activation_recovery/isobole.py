"""Descriptive audit of Chuang et al., PMID 31843812, Tables 2 to 4.
Each row compares a reported effect level with its own single agents.
All in vivo outputs are dimensionless. No exposure or treatment estimates.
"""
import csv,math,sys
from pathlib import Path
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
# Published fixed-ratio labels are fractions of the separate isoeffective points.
summaries=[
    ('tonic_double',250.,220.,[
        ('1:3',22.6,59.6,82.2,227.5),
        ('1:1',44.1,38.8,83.,235.),
        ('3:1',134.3,39.4,173.6,242.5)]),
    ('six_Hz',1.46,0.198,[
        ('1:3',0.341,0.143,0.484,0.514),
        ('1:1',0.385,0.052,0.437,0.829),
        ('3:1',0.999,0.05,1.049,1.145)])]
with (out/'isobole_indices.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('endpoint fractions normalized_GX normalized_TG index component_sum_vs_printed_total total_ratio'.split())
    for name,g,t,rows in summaries:
        for label,x,y,mix,add in rows:
            a,b=x/g,y/t
            assert abs((x+y)/mix-1)<0.002
            w.writerow([name,label,*[round(m,6) for m in (a,b,a+b,(x+y)/mix,mix/add)]])
# Sensitivity only. An unknown correlation relates the two estimated thresholds.
# Approximate published limits as symmetric in log space. No animal-level inference.
bounds=[('1:3',.484,.282,.833,.514,.260,1.012),
        ('1:1',.437,.219,.870,.829,.420,1.634),
        ('3:1',1.049,.535,2.057,1.145,.580,2.255)]
with (out/'isobole_sensitivity.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('fractions assumed_rho total_ratio scenario_low scenario_high'.split())
    for label,m,l,h,a,b,c in bounds:
        hm,ha=math.log(h/l)/2,math.log(c/b)/2
        for rho in (-.5,0,.5,.75):
            width=math.sqrt(hm**2+ha**2-2*rho*hm*ha)
            w.writerow([label,rho,*[round(i,6) for i in (m/a,m/a*math.exp(-width),m/a*math.exp(width))]])
# Independent internal checks. Do not substitute reconstructed values into the paper.
with (out/'isobole_internal.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('check comparison implied_over_printed'.split())
    for (_,_,_,mix,add),current,lab in zip(summaries[0][3],[59.9,61.3,30.2],['1:3','1:1','3:1']):
        w.writerow(['proportional_current',lab,round(add*21.6/current/mix,6)])
    for label,slope,intercept,reported in [('GX',5.30092,5.30092,1.46),('TG',4.71065,3.03345,.20)]:
        w.writerow(['conventional_probit_5',label,round(10**((5-intercept)/slope)/reported,6)])
