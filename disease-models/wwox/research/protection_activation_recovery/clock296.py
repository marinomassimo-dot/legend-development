"""Public Allen r2.1 mouse control. Store only a derived timing cache beside events280.
Run clock296.py CACHE after events280 and before interval296. No network calls.
"""
from datetime import datetime
from pathlib import Path
import numpy as np
import sys
from synapse279 import connect
from time287 import events,HASH

def main(q):
    db=connect(q,'medium',HASH)
    requested={}
    for a,v in events(q):
        if not a['qc_pass']:continue
        for key in np.unique(v['src']).astype(int):
            assert requested.setdefault(key,a['srcel'])==a['srcel']
    stamps=[]
    for i,el in sorted(requested.items()):
        ts,check=db.execute('select start_time,electrode_id from recording where id=?',(int(i),)).fetchone()
        assert el==check
        stamps.append([i,(datetime.fromisoformat(ts)-datetime(1970,1,1)).total_seconds()if ts else np.nan])
    stamps=np.array(stamps)
    print('driver recordings, finite start times',len(stamps),np.isfinite(stamps[:,1]).sum())
    np.savez_compressed(q/'clock296.npz',source=HASH,stamps=stamps)

def clock(q):
    with np.load(q/'clock296.npz',allow_pickle=False)as data:
        assert data['source'].item()==HASH
        return dict(data['stamps'])
if __name__=='__main__':main(Path(sys.argv[1]))
