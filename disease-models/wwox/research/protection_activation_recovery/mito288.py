"""Reconcile published mouse estimates. Run mito288.py OUT from root.
No administered-dose, human exposure, or effective concentration calculation.
Inputs in Dang 2021 Table 4, Franco 2022 Table 1, 2024 Table 1.
"""
import sys
from pathlib import Path
from interaction249 import dump
def calc(out):
    data=[
        ('trans-MiM111',289.4,3.3,2.,5.3,30612,1121,.967,7392,717,.903,970,.999),
        ('CPR1-B',301.4,11.2,5.8,21.,59567,2697,.955,23465,1347,.943,774,1.77)]
    rows=[];rat=[]
    for drug,mw,c,lo,hi,pt,pf,pb,bt,bf,bb,peak,h in data:
        rows.append([drug,mw,c,lo,hi,pt,pf,pt*(1-pb),bt,bf,bt*(1-bb),bt/pt,bf/pf,(bt*(1-bb))/(pt*(1-pb)),peak,h])
    for unit in ('reported_free','from_rounded_binding','total'):
        k={'reported_free':9,'from_rounded_binding':10,'total':8}[unit]
        a,b=rows;scale=b[k]/a[k];mole=scale*a[1]/b[1]
        rat.append([unit,scale,mole,mole*a[2]/b[2],mole*a[3]/b[4],mole*a[4]/b[3],b[2]/a[2]])
    dump(out/'mito288.tsv','drug MW EC50 low high plasma_auc plasma_free_auc plasma_rounded brain_auc brain_free_auc brain_rounded total_ratio free_ratio free_from_rounded estimated_brain_free_peak brain_half_h',rows)
    dump(out/'proxy288.tsv','assumption mass_ratio molar_ratio hypothetical_index low_corner high_corner potency_ratio',rat)
if __name__=='__main__':calc(Path(sys.argv[1]))
