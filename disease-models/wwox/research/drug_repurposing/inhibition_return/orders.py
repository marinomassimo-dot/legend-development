"""Audit unchanged ranks and record what would cause a genuine re-order.
Use a matched edition in the same Git tree. No cross-version rank inference."""
import csv,hashlib,json,sys
from pathlib import Path
from synphys import write
P=Path(__file__).parent
root=P.parent.parent
def read(path):
    print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
    return json.loads(path.read_text())
def review(edition):
    path=root/'resilience_combinations'
    inp=read(path/(edition+'.json'))
    delivery=read(path/'delivery'/(edition+'.json'))
    look={r['id']:r for r in delivery['rows']}
    assert len(inp)==len(look)==len(delivery['rows']) and {r['id'] for r in inp}==set(look)
    assert delivery['method']['version']==edition
    reasons=list(csv.DictReader((P/'decisions.tsv').open(),delimiter='\t'))
    assert len(reasons)==len({r['cycle'] for r in reasons})
    result=[]
    for reason in reasons:
        for r in inp:
            k=r['id'];d=look[k]
            assert d['base_rank']==r['rank']
            parts=set(k.split('-'))
            mechanism=reason['other']
            why='No new incremental exposure data.'
            if 'ganaxolone' in parts or 'ov350' in parts or 'tiagabine' in parts:
                mechanism=reason['target']
                why='Native polarity and target response at free exposure remain unmeasured.'
            elif 'aut00206' in parts or 'perampanel' in parts:
                mechanism=reason['access']
                why='No joint free exposure linked to successful recruitment.'
            elif 'gln' in parts:
                mechanism=reason['transmitter']
                why='Terminal uptake, competing excitatory use and incremental exposure remain open.'
            elif parts&{'creatine','pyruvate'}:
                mechanism=reason['fuel']
                why='Loading and usable supply under matched work remain unverified.'
            result.append([reason['cycle'],reason['audit_utc'],edition,k,r['rank'],d['rank'],d['tier'],0,0,mechanism,why])
    write('paired','cycle audit_utc edition id mechanism delivery tier delta_mechanism delta_delivery test_order exposure_reason',result)
    path=root/'scientific_atlas'/'snapshot_314.tsv'
    print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
    with path.open() as f:
        rows=[r for r in csv.DictReader(f,delimiter='\t') if r['scenario']=='base']
    notes={'Ganaxolone':'Acute kinetic gain can be offset by anion load. Check first and late veto with preserved useful input at native reversal.',
           'Perampanel':'Account for loss of inhibitory recruitment alongside reduced excitation.',
           'AUT00206':'Verify terminal arrival and output per spike after the train, including effects on targets.',
           'OV350':'Distinguish chloride recovery from bicarbonate and input resistance before attributing benefit.',
           'Tiagabina':'Prolonged GABA exposure may alter ion gradients. Preserve timing and useful responses.',
           'Vigabatrin':'Bulk GABA is insufficient to identify effective inhibition after repeated demand.',
           'Creatina':'Separate phosphagen recovery from direct changes in pyramidal excitability.',
           'Piruvato sodico':'Require local oxidative use or redox recovery with intact input and target gain.'}
    out=[]
    for k in ('crisi','sviluppo'):
        rr=[r for r in rows if r['goal']==k]
        assert len(rr)==116==len({r['compound'] for r in rr})
        for r in rr:
            assert r['qualified']=='no'
            reason=notes.get(r['compound'],'No direct new evidence of an effect of this agent on this outcome.')
            measure='Spontaneous electrographic events and physiological inhibition.' if k=='crisi' else 'Stage-specific recovery independent of reduced seizure burden.'
            out.append([reasons[-1]['audit_utc'],k,r['rank'],r['compound'],r['score'],0,0,r['qualified'],reason,measure])
    write('single_review','audit_utc objective rank source_name score delta_rank delta_score qualified rationale outcome_required',out)
if __name__=='__main__':review(sys.argv[1] if len(sys.argv)>1 else '2026-12-29.63')
