"""Reconcile against the fixed public evidence set. No source-edition updates."""
from paired_summary import read, save,root
import csv,hashlib,subprocess,json
base='8604fbcb84e32feead85f55f15d51920b670db36'
paths=['scientific_atlas/snapshot_314.tsv','resilience_combinations/2026-12-31.19.json','resilience_combinations/delivery/2026-12-31.19.json']
def fetch(path):
    return subprocess.check_output(['git','show',base+':disease-models/wwox/research/'+path])
def check(k):
    t=set(k.lower().split('-'))
    if k in ['Brivaracetam','Levetiracetam']:return 'VR16–18. Target RNA diverges by assignment. Check inhibitory and excitatory absolute output, exposure and real reuse.'
    if t&{'aut00206','eu1180453','ddl920','relutrigine'}:return 'Disentangle newly recruited spikes and failed opportunities from occupancy before assigning recovery.'
    if t&{'ov350','ganaxolone','azd7325'}:return 'Native reversal, K and spike control before attributing a weaker current to low release.'
    if t&{'gln','vigabatrin'}:return 'Measure cargo in both classes and release per successful fusion after equal challenge.'
    if t&{'pyruvate','creatine','creatina','piruvato sodico','nam','nr'}:return 'VR5–12. Test energy at equal useful work and first reuse. A change in the starting reserve is insufficient.'
    if t&{'nac','sfn','b2','riboflavina','ggc','dmf'} or k=='N-acetilcisteina':return 'Separate prevention or reserve from a change in ongoing state and transfer to repeated output.'
    return 'No compound-specific increment from the reuse comparison.'
x,y,z=map(fetch,paths)
save('portfolio_inputs.tsv',[dict(file=k,revision=base,sha256=hashlib.sha256(v).hexdigest())for k,v in zip(paths,[x,y,z])])
singles=[r for r in csv.DictReader(x.decode().splitlines(),delimiter='\t') if r['scenario']=='base']
for g in ['crisi','sviluppo']:
    a=[r for r in singles if r['goal']==g]
    assert len(a)==len(set(r['compound']for r in a))==116 and set(r['qualified']for r in a)=={'no'}
save('individual.tsv',[dict(goal=r['goal'],compound=r['compound'],priorRank=r['rank'],score=r['score'],qualified=r['qualified'],shift=0,reason=check(r['compound']))for r in singles])
a=json.loads(y);b=json.loads(z)['rows']
idx={r['id']:r for r in b}
assert len(idx)==len(a)==len(b)==90 and set(idx)==set(t['id']for t in a)
out=[]
for i,t in enumerate(a):
    k=t['id'];p=t['functional_profile'];v=idx[k]
    assert v['base_rank']==t['rank'] and all((v[f] is None)==(v['tier']=='H')for f in ('rank','base_rank'))
    dims={q:p[q]['basis'] for q in 'protection activation endurance recovery stability'.split()}
    assert all(p[q]['note'] for q in dims) and p['timing'] and p['comparison']
    out.append(dict(id=k,components=len(t['components']),mechanism=t['rank'],delivery=v['rank'],tier=v['tier'],**dims,profileIndex=i,profileHash=hashlib.sha256(json.dumps(p,sort_keys=True).encode()).hexdigest(),timing=p['timing'],increment=p['comparison'],test=check(k),comparison='Test each omission against best pair' if len(t['components'])==3 else 'Against both singles and control',mechanismDelta=0,deliveryDelta=0))
assert sum(r['tier']=='H'for r in out)==50 and sum(r['components']==3 for r in out)==7
save('combined.tsv',out)
