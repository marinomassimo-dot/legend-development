"""Audit Allen Synaptic Physiology r2.1, mouse subset only. No raw records exported.
From repo root: python3 synapse279.py PUBLIC_DB_FOLDER OUTPUT.
"""
import sqlite3,json,hashlib,sys
from pathlib import Path
from collections import Counter
import numpy as np
from interaction249 import dump
HASH='7372499fdd874f057565080d5769baaf2659ef39d9f3bc3c7147dd1e1c280a53'
ROOT='https://allen-synphys.s3-us-west-2.amazonaws.com/'
def connect(q,size='small',check=HASH):
    path=q/('synphys_r2.1_'+size+'.sqlite')
    if check:
        with path.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==check
    c=sqlite3.connect(path.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
    c.execute('pragma query_only=ON')
    c.execute('pragma trusted_schema=OFF')
    c.row_factory=sqlite3.Row
    return c
SOURCE=''' from dynamics d join pair p on p.id=d.pair_id
 join synapse z on z.pair_id=p.id
 join cell a on a.id=p.pre_cell_id join cell b on b.id=p.post_cell_id
 join experiment e on p.experiment_id=e.id join slice s on e.slice_id=s.id
 where s.species='mouse' '''
FIELDS='''d.pair_id,d.qc_pass,d.n_source_events,d.stp_all_stimuli,d.stp_initial_50hz,d.stp_recovery_single_250ms,
 d.pulse_amp_first_50hz,d.pulse_amp_stp_initial_50hz,d.paired_pulse_ratio_50hz,
 a.cre_type as pre,b.cre_type as post,a.cell_class_nonsynaptic as ca,b.cell_class_nonsynaptic as cb,
 z.synapse_type as sign,p.has_synapse,p.has_electrical,p.has_polysynapse,p.experiment_id,e.slice_id'''
def group(r):
    if not r['has_synapse'] or r['has_electrical'] or r['has_polysynapse']:return 'other'
    if r['pre'] in ('pvalb','sst') and r['cb']=='ex' and r['sign']=='in':return r['pre']+'_E'
    if r['post']in ('pvalb','sst')and r['ca']=='ex'and r['sign']=='ex':return 'E_'+r['post']
    return 'other'
def run(q,out):
    db=connect(q)
    records=list(db.execute('select '+FIELDS+SOURCE))
    assert len(set(r['pair_id']for r in records))==len(records)
    rows=[]
    for kind in ('all','pvalb_E','sst_E','E_pvalb','E_sst'):
        sub=[r for r in records if kind=='all' or group(r)==kind]
        for qc in (0,1):
            eligible=[r for r in sub if r['qc_pass'] or not qc]
            cnt=Counter()
            for r in eligible:
                cfg=json.loads(r['stp_all_stimuli'] or '[]')
                cnt['any']+=int(bool(cfg))
                for label,row in cfg:
                    v=row.get('pulse_amplitudes',[])
                    cnt['sets']+=1
                    if len(v)!=12:continue
                    try:m=np.asarray(v,dtype=float)
                    except (ValueError,TypeError):continue
                    if m.shape!=(12,3) or not np.isfinite(m).all():continue
                    cnt['full']+=1
                    cnt['same']+=int(np.all(m==m[0]))
                    cnt['long']+=int(m[0,2]>r['n_source_events']/2)
                    z=row['stp_initial'][0]
                    if np.isfinite(z) and abs(z)>1e-8 and np.all(m==m[0]):cnt['contrast']+=1
                a,b=r['pulse_amp_first_50hz'],r['pulse_amp_stp_initial_50hz']
                if a is not None and b is not None:
                    cnt['ab']+=1
                    cnt['diff']+=int(a!=b)
                cnt['r']+=int(r['stp_recovery_single_250ms']is not None)
            rows.append([kind,qc,len(eligible),len(set(r['slice_id'] for r in eligible)),*[cnt[k]for k in 'any sets full same contrast ab diff r'.split()]])
    dump(out/'synapse279.tsv','projection qc pairs slice_ids pairs_by_condition conditions complete_vector identical_vector same_with_nonzero_stp first_two_fields different_fields recovery_field',rows)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
