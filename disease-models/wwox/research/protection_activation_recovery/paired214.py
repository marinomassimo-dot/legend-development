"""Aggregate arithmetic in a public rendering of PMID 25079307 Table 4.
Use as an endpoint audit only. No subject-level data or model of benefit.
"""
from pathlib import Path
import sys
from neuro210 import write_table
# Months 0, 6, 12. VEP P100, PERG P50, reported difference
g=[(112.4,57.9,54.6),(108.,54.2,50.1),(108.1,54.7,53.4)]
p=[(107.1,58.2,48.9),(109.1,59.5,49.6),(111.5,60.4,51.1)]
def check(out):
    rows=[]
    for arm,q in [('add_on',g),('comparison',p)]:
        for i,(v,r,h) in enumerate(q):
            delta=v-r-h
            rows.append([arm,6*i,v,r,h,round(v-r,2),round(delta,2),int(abs(delta)<=.150001)])
    write_table(out/'paired214.tsv','arm month P100 P50 stated subtraction discrepancy within_rounding',rows)
    dif=[]
    for t in (1,2):
        v,r,h=[(b-a)-(d-c)for a,b,c,d in zip(g[0],g[t],p[0],p[t])]
        dif.append([6*t,*[round(x,3)for x in [v,r,h,v-r,h-v+r]]])
    write_table(out/'difference214.tsv','month dP100 dP50 stated_dRCT subtraction_dRCT difference',dif)
if __name__=='__main__':check(Path(sys.argv[1]))
