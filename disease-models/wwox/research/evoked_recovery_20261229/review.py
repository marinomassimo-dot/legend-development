"""Kepler paired reassessment on the locally committed comparison set. Competition ties preserved."""
import csv,json
from pathlib import Path
src=Path(__file__).parent
base=src.parent/'resilience_combinations'
version='2026-12-29.63.json'
rows=json.loads((base/version).read_text())
d=json.loads((base/'delivery'/version).read_text())
delivery={r['id']:r for r in d['rows']}
assert len(rows)==len(delivery)==len(d['rows'])==73
reasons=[
    ('2026-12-30T00:39:44Z','Compare single agents and pair after measuring compartment entry and matched depletion.',
     'Higher plasma creatine did not establish pyruvate delivery.'),
    ('2026-12-30T00:39:44Z','Require absolute late output. A rate increase can coexist with incomplete recovered charge.',
     'Neither mixed RNA nor a CSF pH change resolves exposure at inhibitory terminals.'),
    ('2026-12-30T02:25:03Z','Different blocker conditions prevent assigning a functional gain to faster refill.',
     'Coding splice support does not demonstrate target access, especially for sparse SLC16A7.'),
    ('2026-12-30T02:41:47Z', 'Do not use S0859 to assign fuel effects to bicarbonate transport.', 'No matched selectivity window or terminal exposure established.'),
    ('2026-12-30T02:52:27Z', 'Require pH-corrected ATP and a subsequent response at matched work.', 'Unresolved fuel entry and no combination advantage demonstrated.'),
    ('2026-12-30T04:14:07Z', 'Keep glutamine conditional on transport and burst work. Require comparable initial burden for fuel comparisons.', 'No evidence of adequate paired terminal delivery or selective carbonic anhydrase exposure.'),
    ('2026-12-30T06:10:47Z', 'Require cell identity and subsequent effective inhibition before changing substrate priority.', 'Local availability remains unknown despite increased plasma in an external model.'),
    ('2026-12-30T06:59:56Z', 'Separate inhibitory transfer from excitatory gain. No combination specificity demonstrated.', 'Verify each substrate locally. Plasma and bulk measurements cannot establish terminal co-exposure.'),
]
with (src/'paired_orders.tsv').open('w') as f:
    write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
    write('cycle reviewed_utc input_utc id mechanism delivery change_mechanism change_delivery evidence rationale access'.split())
    for i,(ts,note,delivery_note) in enumerate(reasons,1):
        for row in rows:
            k=row['id']
            t=delivery[k]
            assert t['base_rank']==row['rank']
            flag=set(k.split('-'))&{'pyruvate','lactate','creatine'}
            why=note if flag else 'No distinct mean gain over the best component measured here.'
            access=delivery_note if flag else 'No new exposure measurement for this combination.'
            if k=='retigabine-bhb':
                why='Retain hold. Intervals do not identify a current. Suppression can mask reduced recruitment.'
                access='Simultaneous target access remains uncertain.'
            write(['K'+str(i),ts,d['method']['updated_at'],k,row['rank'] or 'hold',t['rank'] or 'hold',0,0,'k%d.md'%i,why,access])
