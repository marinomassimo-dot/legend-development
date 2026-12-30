"""Reconcile parallel working orders. Data snapshots remain separate and ties are preserved.
Use python3 reconcile.py REV UTC with the recorded input revision and assessment instant.
"""
from pathlib import Path
import datetime,json,subprocess,csv,sys
def main(ref,utc):
    src=Path(__file__).resolve().parent
    t=datetime.datetime.fromisoformat(utc.replace('Z','+00:00'))
    assert t.utcoffset()==datetime.timedelta()
    rev=subprocess.check_output(['git','rev-parse',ref],text=True).strip()
    folder='disease-models/wwox/research/resilience_combinations/'
    candidates=subprocess.check_output(['git','ls-tree','--name-only',rev+':'+folder[:-1]],text=True).splitlines()
    def edition(name):
        fields=name.removesuffix('.json').split('.')
        return fields[0],int(fields[1]) if len(fields)>1 else 1
    latest=max([s for s in candidates if s.endswith('.json')],key=edition)
    def read(prefix):return json.loads(subprocess.check_output(['git','show',rev+':'+folder+prefix+latest]))
    m,d=read(''),read('delivery/')
    ts=d['method']['updated_at']
    assert datetime.datetime.fromisoformat(ts.replace('Z','+00:00'))<=t
    b={r['id']:r for r in d['rows']}
    assert len(m)==len(b)==len(d['rows']) and {r['id'] for r in m}==b.keys()
    base={r['id']:r for r in csv.DictReader((src/'paired_orders.tsv').open(),delimiter='\t')}
    assert set(base)<=b.keys()
    def check(v):
        assert all(r is None or r==1+sum(s is not None and s<r for s in v) for r in v)
    check([r['rank'] for r in m])
    check([r['rank'] for r in b.values()])
    with (src/'parallel_orders.tsv').open('w') as f:
        put=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        put('source_rev edition input_utc reviewed_utc id base_mech base_access revised_mech revised_access additional_move_mech additional_move_access reason reach evidence'.split())
        for row in m:
            k=row['id']
            s=b[k]
            assert s['base_rank']==row['rank']
            mprior,dprior=[base.get(k,{}).get(n,'absent') for n in ('mechanism','delivery')]
            why='No new matched component contrast warrants a change.'
            exposure='No new exposure evidence here for this comparison.'
            note='README.md'
            if k.startswith('gln-'):
                why='Test acute electrical effects and recovery-only substrate access separately. Cell source remains open.'
                exposure='Plasma labeling and hippocampal dialysate are distinct. Verify both inputs and local GABA labeling.'
                note='k7.md'
            elif k in ('creatine-pyruvate','creatine-lactate','creatine-lactate-pyruvate','lactate-pyruvate'):
                why='Separate compensated first responses and reserves from absolute output at matched demand. No incremental effect established.'
                exposure='Require independent access for each fuel and confirm recovery with pH-corrected energy measurements.'
                note='k1.md k5.md'
            elif k in ('retigabine-bhb','ganaxolone-tiagabine','ov350-creatine') or k.startswith('aut00206-'):
                why='Keep the recruitment and native inhibition checks. Initial drive and absolute late function could diverge.'
                exposure='No specific terminal concentration and functional window established here.'
                note='k1.md k6.md'
            put([rev,latest,ts,utc,k,mprior,dprior,row['rank'] or 'hold',s['rank'] or 'hold',0,0,why,exposure,note])
if __name__=='__main__':main(*sys.argv[1:])
