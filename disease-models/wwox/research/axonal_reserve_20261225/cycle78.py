"""Stress-test Galeno edition 77. No new scores and no change to the deployed formula."""
from pathlib import Path
import sys,json
from pv_transfer import save
root=Path(__file__).parent.parent/'resilience_combinations'
before=json.loads((root/'delivery/2026-12-27.77.json').read_text())
rows=before['rows']
use=[r for r in rows if r['rank'] is not None]
assert len(use)==35
def score(r,policy):
    b=r['mechanism_band']
    c=r['delivery_penalty']
    if policy in ('joint','both') and r['delivery']=='Separate CNS':c+=1
    if policy in ('mechanism','both') and r['base_rank']>=6:b+=1
    if policy=='low_baseline_context' and r['id']=='ascorbate-tocopherol':c+=1
    return min(3,b+c)
out=[]
for mode in ['current','joint','mechanism','both','low_baseline_context']:
    vals=[score(r,mode) for r in use]
    for r,val in zip(use,vals):
        rank=1+sum(v<val for v in vals)
        if mode=='current':
            assert rank==r['rank'] and 'ABCD'[val]==r['tier']
        out.append([mode,r['id'],r['base_rank'],r['delivery'],r['rank'],rank,vals.count(val),len(rows)-len(use)])
save(Path(sys.argv[1])/'cycle78_sensitivity.tsv','scenario id mechanism evidence actual_order scenario_order tied hold',out)
# Kontush et al., 2001, Figs 1-2 and Table 3. Fold sensitivity based on group averages.
lipid=[]
for name,base,after,base_e,after_e in [('none',1,1,1,1),('cholesterol',3.32,3.90,5.25,4.29),('total_fatty_acids',6.28,6.39,5.27,5.83)]:
    combo=1.56*base/after
    single=1.23*base_e/after_e
    lipid.append([name,combo,single,combo/single])
save(Path(sys.argv[1])/'cycle78_lipid.tsv','reference C_plus_E E_only ratio_of_fold_changes',lipid)
# Table 3, PMID 39280329. Eight and four were outside the per-protocol populations.
bounds=[]
for i in range(9):
    for j in range(5):
        a,b=(40+i)/50,(16+j)/50
        bounds.append([i,j,a,b,a-b,(1-a)/(1-b)])
save(Path(sys.argv[1])/'cycle78_bounds.tsv','added_events_pair added_events_control responder_fraction_pair responder_fraction_control difference nonresponse_risk_ratio',bounds)
