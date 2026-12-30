"""Edition reconciliation. No score updates are written to source files."""
from common import *
import json
base=Path('../../scientific_atlas/snapshot_314.tsv')
p=Path('../../resilience_combinations')
def edition(name):
    mechanism=json.loads((p/(name+'.json')).read_text())
    delivery=json.loads((p/'delivery'/(name+'.json')).read_text())
    rows={r['id']:r for r in delivery['rows']}
    assert len(mechanism)==len(rows)==len(delivery['rows']) and delivery['method']['version']==name
    assert {r['id'] for r in mechanism}==set(rows)
    for r in mechanism:assert rows[r['id']]['base_rank']==r['rank']
    return rows
def comment(k):
    if 'gln' in k:return 'Require conversion, absolute inhibitory recovery and a parallel excitatory control. VL17 and VL19.'
    if any(n in k for n in ('creatine','pyruvate','Creatina','Piruvato')):return 'Conditional energy comparison. Demand, reserve and recharge separately. VL19 and VL22.'
    if k in ('Riluzolo','Tiagabina') or 'tiagabine' in k:return 'Opposite effects of uptake and clearance possible. VL14 and VL18.'
    if k=='Vigabatrin':return 'Tonic gain can mask weaker late transmission. VL5.'
    if k in ('Levetiracetam','Brivaracetam'):return 'Vesicle trafficking comparator only. VL16.'
    if k=='Ganaxolone' or 'ganaxolone' in k:return 'Postsynaptic comparator. Native driving force and return required. VL23.'
    return 'No matched evidence for an additional shift from this loading analysis.'
def run():
    old=edition('2026-12-30.27')
    new=edition('2026-12-30.42')
    assert set(old)<=set(new)
    data=[]
    for k,v in new.items():
        w=old.get(k,{})
        row=[k,'added' if not w else 'shared']
        for field in ('base_rank','rank'):
            a,b=w.get(field),v[field]
            row.extend([a,b,b-a if a is not None and b is not None else None])
        row.extend([w.get('tier'),v['tier'],0,0,comment(k)])
        data.append(row)
    save('review_pairs.tsv','id membership initial_mechanism closing_mechanism edition_change initial_delivery closing_delivery delivery_edition_change initial_tier closing_tier additional_mechanism_shift additional_delivery_shift decision',data)
    rows=[r for r in csv.DictReader(base.open(),delimiter='\t') if r['scenario']=='base']
    for group in ('crisi','sviluppo'):
        arm=[r for r in rows if r['goal']==group]
        assert len(arm)==len(set(r['compound'] for r in arm))==116
        assert {r['qualified'] for r in arm}=={'no'}
    save('review_single.tsv','goal compound rank score qualified additional_shift decision',[[r['goal'],r['compound'],r['rank'],r['score'],r['qualified'],0,comment(r['compound'])] for r in rows])
if __name__=='__main__':run()
