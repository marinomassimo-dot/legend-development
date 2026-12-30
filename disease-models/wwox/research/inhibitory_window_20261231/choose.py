"""Public Allen r2.1 mouse only. Run at repository root with PYTHONPATH including protection_activation_recovery."""
from synapse279 import FIELDS,SOURCE,group,connect
from pathlib import Path
import hashlib,sys,csv

def select(folder):
    db=connect(folder)
    fields=FIELDS+',e.ext_id,a.ext_id as driver,b.ext_id as listener,da.device_id as preid,db.device_id as postid'
    src=SOURCE.replace(' where',' join electrode da on da.id=a.electrode_id join electrode db on db.id=b.electrode_id where')
    selected=[dict(r) for r in db.execute('select '+fields+src) if group(r)=='pvalb_E' and r['qc_pass']]
    db.close()
    assert len(selected)==128
    ordered=sorted(selected,key=lambda r:(-r['n_source_events'],r['pair_id']))
    byexp={}
    for r in ordered:
        byexp.setdefault(r['ext_id'],r)
    assert len(byexp)==len(set(r['slice_id'] for r in ordered))==101
    sample=[ordered[0]]
    # Pilot selected for high yield. Order remaining experiments by an outcome-free hash.
    sample.extend(sorted([r for r in byexp.values() if r is not sample[0]],key=lambda r:hashlib.sha256(('GAP31:'+r['ext_id']).encode()).hexdigest()))
    return sample

if __name__=='__main__':
    folder=Path(sys.argv[1])
    with (folder/'draw.tsv').open('w')as f:
        out=csv.DictWriter(f,fieldnames='ext_id slice_id pair_id driver listener preid postid n_source_events'.split(),delimiter='\t',extrasaction='ignore',lineterminator='\n')
        out.writeheader()
        out.writerows(select(folder))
