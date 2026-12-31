"""Public r2.1 decision coverage and synchronous output. Cache of events280 and smaller database, OUT."""
from time287 import events
from interval296 import mask,matrix
from work373 import dump,Path
import numpy as np
from collections import defaultdict
from synapse279 import connect,SOURCE
from itertools import product
import sys
def what(pre,post,ca):
    if pre!='pvalb':return
    if ca=='ex':return 'E'
    if ca=='in' and post=='pvalb':return 'PV'
    if ca=='in':return 'Iother'
def rows(q):
    group=defaultdict(list)
    for a,v in events(q,True):
        kind=what(a['pre'],a['post'],a['cb'])
        if kind is None or a['sign']!='in':continue
        if not len(v['k']):continue
        t=matrix(v)
        if t['mv'].shape[1]!=13:continue
        group[a['driver']].append((a,kind,t))
    return group
def select(q):
    db=connect(q)
    cmd='''select p.id,p.pre_cell_id,p.post_cell_id,p.experiment_id,e.slice_id,a.cre_type as pre,b.cre_type as post,b.cell_class_nonsynaptic as ca,p.has_synapse,p.has_electrical,p.has_polysynapse,p.distance,p.n_in_test_spikes,z.synapse_type,z.latency,z.psp_amplitude,z.psp_rise_time,d.qc_pass,e.target_region,e.acsf,e.target_temperature
    from pair p left join synapse z on z.pair_id=p.id left join dynamics d on d.pair_id=p.id'''+SOURCE[SOURCE.index(' join cell a'):]+'''and a.cre_type='pvalb' '''
    rows=[dict(x)for x in db.execute(cmd)]
    for r in rows:r.update(kind=what(r['pre'],r['post'],r['ca']))
    return rows
def both(rows):
    a=defaultdict(set)
    for r in rows:a[r['pre_cell_id']].add(r['kind'])
    return [sum(len(x&{'E',b})==2 for x in a.values())for b in ['PV','Iother']]
def summary(q,out):
    d=select(q)
    ans=[]
    for base in [0,1]:
        panel=[r for r in d if r['kind'] and (not base or (r['target_region']=='VisP' and r['acsf']=='1.3mM Ca & 1mM Mg' and r['target_temperature']==32))]
        for name,f in [
          ('all',lambda r:True),
          ('tested',lambda r:r['n_in_test_spikes']>=50),
          ('connected',lambda r:r['synapse_type']=='in'),
          ('latency',lambda r:r['synapse_type']=='in'and (r['latency']or 0)>0),
          ('qc',lambda r:r['synapse_type']=='in'and r['qc_pass']),
          ('clean',lambda r:r['synapse_type']=='in'and r['qc_pass']and not(r['has_electrical']or r['has_polysynapse']))]:
            if name not in ('connected','qc'):panel=[r for r in panel if f(r)]
            else:panel=[r for r in initial if f(r)]
            if name=='all':initial=panel
            for kind in ['E','PV','Iother']:
                t=[r for r in panel if r['kind']==kind]
                late=[r['latency']*1e3 for r in t if (r['latency']or 0)>0 and r['synapse_type']=='in']
                ans.append([base,name,kind,len(t),len(set(r['pre_cell_id'] for r in t)),len(set(r['slice_id'] for r in t)),len(late),np.median(late) if late else np.nan,sum(v<=1.5 for v in late),sum(r['has_electrical']or 0 for r in t),*both(panel)])
    dump(out/'same390.tsv','core stage target pairs sources slices with_latency median_ms by_1p5 electrical shared_sources_E_PV shared_sources_E_otherI',ans)
if __name__=='__main__':summary(*map(Path,sys.argv[1:]))
