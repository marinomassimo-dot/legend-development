"""Allen SynPhys 2.1. Read only the mouse comparison. Outputs contain no donor keys."""
import csv, hashlib, json, sqlite3, sys
from pathlib import Path
from statistics import median
from collections import Counter, defaultdict
from math import isfinite

P = Path(__file__).parent
SMALL = '7372499fdd874f057565080d5769baaf2659ef39d9f3bc3c7147dd1e1c280a53'
DELAYS = [125,250,500,1000,2000,4000]
QUERY = """
SELECT p.id,p.pre_cell_id,p.post_cell_id,s.lims_specimen_name,s.age,
 a.cre_type,a.cell_class_nonsynaptic,b.cre_type,b.cell_class_nonsynaptic,
 y.synapse_type,d.qc_pass,d.pulse_amp_90th_percentile,d.stp_all_stimuli,
 e.id,e.slice_id,a.target_layer,b.target_layer
FROM slice s JOIN experiment e ON e.slice_id=s.id
 JOIN pair p ON p.experiment_id=e.id JOIN cell a ON a.id=p.pre_cell_id
 JOIN cell b ON b.id=p.post_cell_id JOIN synapse y ON y.pair_id=p.id
 JOIN dynamics d ON d.pair_id=p.id
WHERE s.species='mouse' AND e.target_region='VisP'
 AND e.project_name='mouse V1 coarse matrix' AND e.internal='Standard K-Gluc'
 AND e.acsf='1.3mM Ca & 1mM Mg' AND p.has_synapse=1
"""
def connect(path):
    return sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
def write(name,header,rows):
    with (P/(name+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        for row in rows:
            assert len(row)==len(header.split())
            w.writerow([round(x,6) if isinstance(x,float) else x for x in row])
def folds(c):
    for row in c.execute(QUERY):
        pid,pre,post,animal,age,pt,ptc,qt,qtc,pol,qc,scale,details,expt,sl,pl,ql=row
        if ptc!=pol: continue
        if pt=='pvalb' and ptc=='in' and qtc in ('in','ex'): kind='PV-'+qtc
        elif ptc=='ex' and qt=='pvalb' and qtc=='in': kind='ex-PV'
        elif pt in ('sst','vip') and ptc=='in' and qtc=='ex': kind=pt+'-ex'
        else:continue
        aid=animal.split('.')[0]
        ok=qc and scale and scale*(1 if pol=='ex' else -1)>0
        yield kind,aid,bool(ok),row
def clustered(rr,i):
    v=defaultdict(list)
    for r in rr:v[r[0]].append(r[i])
    return [median(a) for a in v.values()]
def audit(c):
    pool=Counter()
    out=defaultdict(list)
    for kind,aid,ok,r in folds(c):
        pool[kind,'connected']+=1
        if not ok:continue
        pool[kind,'QC_scaled']+=1
        for (mode,hz,t),m in json.loads(r[12]):
            if mode!='ic' or hz!=50 or not t or round(t*1000) not in DELAYS:continue
            pp=m['pulse_amplitudes']
            if len(pp)==12 and all(isinstance(z,list) and z[2]>=2 for z in pp):
                pool[kind,'vectors']+=1
                pool[kind,'identical_slots']+=int(all(z==pp[0] for z in pp))
            v,n=[m[k] for k in ('stp_recovery_single','stp_recovery')]
            if not all(isfinite(x[0]) for x in (v,n)):continue
            for cut in (2,3,5,10):
                if min(v[2],n[2])>=cut:
                    out[kind,round(t*1000),cut].append([aid,v[0],n[0],v[0]-n[0],r[4],r[1],r[2],r[14]])
    write('synphys_qc','circuit connected QC_scaled vectors identical_slots',[[k]+[pool[k,a] for a in ('connected','QC_scaled','vectors','identical_slots')] for k in sorted({k for k,a in pool})])
    rows=[]
    for (kind,t,cut),rr in sorted(out.items()):
        cl=[clustered(rr,i) for i in [1,2,3]]
        z=cl[2]
        omit=[median(z[:j]+z[j+1:]) for j in range(len(z))] if len(z)>1 else []
        rows.append([kind,t,cut,len(rr),len(z),len(set(r[7] for r in rr)),len(set(r[5] for r in rr)),len(set(r[6] for r in rr)),min(r[4] for r in rr),max(r[4] for r in rr),
                     *[median(r[i] for r in rr) for i in (1,2,3)],*[median(a) for a in cl],sum(x<0 for x in z),min(omit,default='NA'),max(omit,default='NA')])
    write('synphys','circuit delay_ms min_trains pairs specimen_prefixes slices pre post min_days max_days first train difference first_cluster train_cluster diff_cluster negative_clusters omit_min omit_max',rows)
if __name__=='__main__':
    db=Path(sys.argv[1])
    assert hashlib.sha256(db.read_bytes()).hexdigest()==SMALL
    audit(connect(db))
