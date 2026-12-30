"""Partial identification of within-library shifts, conditional on mutually exclusive branches.
No observed mate overlap, deduplication or independence claim.
"""
from pathlib import Path
from itertools import product
from links import read,save
from fractions import Fraction
import sys
def interval(x,y,u,v):
    # x,u support inclusion and y,v support alternatives on the two ends.
    # Maximal inclusion overlap and no alternative overlap minimize the fraction.
    a,b,c,d=max(x,u),x+u,max(y,v),y+v
    lo=Fraction(a,a+d)
    hi=Fraction(b,b+c)
    assert 0<=lo<=hi<=1
    # Compare exact bounds with every admissible overlap for the sparse entrance.
    if min(x,u)*min(y,v)<10000:
        vals=[Fraction(b-i,b-i+d-j) for i in range(min(x,u)+1)for j in range(min(y,v)+1)]
        assert (lo,hi)==(min(vals),max(vals))
    return lo,hi
def run(d):
    rows=read(d/'selected.tsv')
    labels={(t['gene'],t['quality'],t['gsm'],t['group']) for t in rows}
    assert len(labels)==30 and len(rows)==60
    result=[]
    for g,q,k,group in sorted(labels):
        a,b=sorted([t for t in rows if (t['gene'],t['quality'],t['gsm'])==(g,q,k)],key=lambda t:t['mate'])
        assert (a['mate'],b['mate'])==('R1','R2')
        low1,hi1=interval(*(int(t[s+'_1'])for t in (a,b)for s in ('inc','alt')))
        low2,hi2=interval(*(int(t[s+'_2'])for t in (a,b)for s in ('inc','alt')))
        gaps=(low2-hi1,hi2-low1)
        result.append([g,q,k,group,*[float(100*v)for v in [low1,hi1,low2,hi2,*gaps]],'up'if gaps[0]>0 else 'down'if gaps[1]<0 else 'unresolved'])
    save(d/'fragment_bounds.tsv','gene quality gsm group first_min first_max second_min second_max low_diff_pp high_diff_pp conditional_sign',result)
if __name__=='__main__':run(Path(sys.argv[1]))
