"""Finite recording-level bounds, conditional on the same cells and ordinary SEM.
PMID 37459438 supplementary table 4 p.22, miniature inhibitory current rows.
No distribution assumption and no sampling or population interval.
"""
from pathlib import Path
import csv
rows=[('bicarb_WT',12,5.0,.5,199.2,20.1),('bicarb_KO',19,2.2,.3,143.3,9.8),
      ('bicarb_KO_TriMA',11,3.7,.59,145.8,20.9),('HEPES_WT',12,2.9,.3,206.4,21.5),
      ('HEPES_KO',14,2.5,.3,210.2,22.)]
def bound(r,rounding=False):
    key,n,f,sf,q,sq=r
    e=.05 if rounding else 0
    delta=(n-1)*(sf+(e/10 if key=='bicarb_KO_TriMA' else e))*(sq+e)
    return (f-e)*(q-e)-delta,(f+e)*(q+e)+delta
def main():
    with Path(__file__).with_name('charge.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow('group recordings frequency_Hz SEM_frequency charge_fC SEM_charge product_fC_s lo hi rounded_lo rounded_hi'.split())
        for row in rows:
            w.writerow([*row,*[round(x,4) for x in [row[2]*row[4],*bound(row),*bound(row,True)]]])
    for rounded in (False,True):
        a,b,c,d,e=[bound(r,rounded) for r in rows]
        print('allow rounding',rounded,'TriMA/WT',c[0]/a[1],c[1]/a[0],'TriMA/KO',c[0]/b[1],c[1]/b[0])
        assert c[1]<a[0] and b[1]<c[0]
if __name__=='__main__':main()
