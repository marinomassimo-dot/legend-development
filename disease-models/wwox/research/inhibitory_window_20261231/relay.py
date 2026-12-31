"""Public Allen mouse holdout. New experiment labels. Preselect by opportunity only."""
from branch import selection
from choose import connect,select,FIELDS,SOURCE
from trace import sources,calc
from collections import defaultdict,Counter
from pathlib import Path
import h5py,sys,hashlib
import obtain
def holdouts(folder):
    used=set(selection(folder))|set(t['ext_id'] for t in select(folder))
    db=connect(folder)
    fields=FIELDS+',e.ext_id,p.pre_cell_id,da.device_id as preid,db.device_id as postid'
    src=SOURCE.replace(' where',' join electrode da on da.id=a.electrode_id join electrode db on db.id=b.electrode_id where')
    s=defaultdict(list)
    for r in db.execute('select '+fields+src):
        if r['ext_id'] in used or not(r['pre']==r['post']=='pvalb'and r['has_synapse']and r['sign']=='in'and not r['has_electrical']and not r['has_polysynapse']and r['qc_pass']):continue
        ctrl=sources(db,r)
        n=list(ctrl.values()).count(0)
        s[r['ext_id']].append(dict(r,ctrl=ctrl,n=n))
    db.close()
    out=[min(b,key=lambda r:(-r['n'],-r['n_source_events'],r['pair_id']))for b in s.values()]
    return sorted(out,key=lambda r:hashlib.sha256(r['ext_id'].encode()).hexdigest())
def extract(folder,row,path):
    with h5py.File(path,'r')as f:
        return calc(f,row['ctrl'],int(row['postid']),folder/(row['ext_id']+'.npz'))
if __name__=='__main__':
    folder=Path(sys.argv[1])
    sel=holdouts(folder)
    print(len(sel),Counter(r['n']for r in sel))
    if len(sys.argv)>2:
        out=folder/'relay';out.mkdir(exist_ok=True)
        obtain.extract=extract
        for i,r in enumerate([r for r in sel if r['n']],1):
            if int(sys.argv[2])<=i<=int(sys.argv[3]): obtain.fetch(out,r,i)
