"""Sixteen additional cells in each region of the very same sessions. Not new animals."""
from acquire import *
import acquire,remote,roster as ro,hashlib
from slots import dump
def listing():
 units={}
 for u in ro.rows('units'):
    g=u['structure_acronym']
    if g in ('VISp','CA1') and ro.quality(u):units.setdefault((u['ecephys_session_id'],g),[]).append(int(u['unit_id']))
 out=[]
 for r in roster():
    if r['eligible']!='1' or min(int(r[k+'_qc']) for k in ('VISp','CA1'))<24:continue
    for g in ('VISp','CA1'):
        v=sorted(units[r['session'],g],key=lambda k:hashlib.sha256(str(k).encode()).digest())
        assert len(v)==int(r[g+'_qc']) and r[g+'_used']==','.join(map(str,v[:8]))
        r[g+'_used']=','.join(map(str,v[8:24]))
    out.append(r)
 return out
if __name__=='__main__':
    dest=root/'reserve';dest.mkdir(exist_ok=True)
    acquire.root=dest
    a=listing();dump(Path(sys.argv[1]),a)
    if 'collect' in sys.argv:
        for x in a:
            try:fetch(x)
            except Exception as e:print(stamp(),x['file'],'error',type(e).__name__,str(e)[:100],flush=True)
