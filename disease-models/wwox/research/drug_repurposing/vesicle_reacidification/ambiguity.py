"""Allocation contrast at four paired corners, plus asymmetry needed to explain the reference example."""
import csv
from common import *
def read(p):return list(csv.DictReader(open(p),delimiter='\t'))
rows=read('allocated.tsv')
need=float(next(r['required_odds_ratio'] for r in read('mixture_need.tsv') if r['arm']=='Syn_H' and r['glia']=='Astrocyte' and r['source']=='mean'))
tab=[]
for s in read('allocation_sensitivity.tsv'):
    p=['broad','min_markers','floor']
    t={b:{r['class']:int(r['a1_umi']) for r in rows if all(r[k]==s[k] for k in p) and int(r['KO'])==b} for b in [0,1]}
    x=float(s['neur_C']);h=float(s['neur_maxC']);k=float(s['neur_K']);j=float(s['neur_maxK'])
    # most favorable to the confound: loss ambiguous all non-neuronal.
    c_req=k/(k+need*(1-k))
    assert h>x and j>k
    for m in (0,1):
        for u in (0,1):
            c,b=[(v['neurons']+m*v['mixed']+u*v['unclassified'])/v['all'] for v in t.values()]
            obs=(b/(1-b))/(c/(1-c))
            tab.append([*[s[i] for i in p],m,u,c,b,obs,need/obs,(c_req-x)/(h-x)])
save('allocation_corners.tsv','broad min_markers floor mixed unclassified c_fraction k_fraction OR transfer_multiplier min_ambig_as_neur_C_if_none_K',tab)
