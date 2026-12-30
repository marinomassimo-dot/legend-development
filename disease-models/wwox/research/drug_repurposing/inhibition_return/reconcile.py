"""Reconcile contemporaneous changes from other work separately from these research decisions."""
import json
from pathlib import Path
from synphys import write

p=Path(__file__).parent.parent.parent/'resilience_combinations'

def edition(name):
    s=json.loads((p/(name+'.json')).read_text())
    d=json.loads((p/'delivery'/(name+'.json')).read_text())
    data={r['id']:r for r in d['rows']}
    assert len(s)==len(data)==len(d['rows']) and d['method']['version']==name
    assert {r['id'] for r in s}==set(data)
    for r in s:assert data[r['id']]['base_rank']==r['rank']
    return data

def review(k):
    parts=set(k.split('-'))
    if parts&{'ov350','ganaxolone','tiagabine'}:return 'Hold. Require native reversal, pH, useful input and superiority to both single changes.'
    if parts&{'gln'}:return 'Separate absolute post-train benefit from intra-train performance and concurrent excitation.'
    if parts&{'perampanel','aut00206'}:return 'Compare input recruitment, axonal arrival and transmission at equal drive.'
    if parts&{'creatine','pyruvate'}:return 'Require energy loss preceding transfer failure, confirmed loading and output at matched work.'
    return 'No matched evidence for an incremental functional or delivery gain in this analysis.'

def run():
    old=edition('2026-12-29.63')
    new=edition('2026-12-30.27')
    assert set(old)<=set(new)
    data=[]
    for k,v in new.items():
        w=old.get(k,{})
        row=[k,'added' if not w else 'shared']
        for field in ('base_rank','rank'):
            a,b=w.get(field),v[field]
            row.extend([a,b,b-a if a is not None and b is not None else None])
        row.extend([w.get('tier'),v['tier'],0,0,review(k)])
        data.append(row)
    write('reconciled','id membership initial_mechanism closing_mechanism edition_change initial_delivery closing_delivery delivery_edition_change initial_tier closing_tier additional_mechanism_shift additional_delivery_shift decision',data)

if __name__=='__main__':run()
