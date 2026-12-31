"""Synthetic logic checks. Units are illustrative counts per 100 opportunities.
The inequalities are examples, not fitted thresholds or a clinical classifier.
"""
from pathlib import Path
import csv
import sys
# correct weak, no-command A and B, first, late, return, unwanted, protected
examples = {
    'reference': (80,20,20,90,54,45,20,50),
    'quieter': (70,5,5,65,48,44,10,75),
    'gain_everywhere': (95,35,40,98,70,57,32,70),
    'control_dependent': (81,14,26,90,58,51,19,65),
    'only_protection': (80,20,20,90,54,45,20,80),
    'strong_only': (68,8,8,90,64,56,15,80),
    'increment': (80,15,16,90,65,56,16,72),
}
def compare(a,b):
    h,u,v,first,late,ret,burst,alive=a
    H,U,V,F,L,R,B,A=b
    return (h-H,(h-u)-(H-U),(h-v)-(H-V),first-F,late-L,ret-R,
            round(ret/first-R/F,6),burst-B,alive-A,
            int(h>=H and u<=U and v<=V and first==F and late>L and ret>R and burst<=B and alive>A))

with Path(sys.argv[1]).open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('synthetic input_hit noise_A noise_B first late return burst survival d_hit d_net_A d_net_B d_first d_late d_return d_return_ratio d_burst d_survival illustrative_pass'.split())
    for k,x in examples.items():
        d=compare(x,examples['reference'])
        assert d[-1]==int(k=='increment')
        w.writerow([k,*x,*d])
