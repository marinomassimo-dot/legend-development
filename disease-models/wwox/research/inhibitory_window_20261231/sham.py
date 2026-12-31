"""Restrict a shared-sham analysis to experiments with real joint support."""
from branch import selection,get
from choose import connect
from trace import sources,calc
from pathlib import Path
from collections import defaultdict
import os,json,csv,sys,h5py,numpy as np
import obtain
def candidates(folder,table):
    db=connect(folder)
    with table.open()as f:
        keep={(r['pair_a'],r['pair_b'])for r in csv.DictReader(f,delimiter='\t') if int(r['valid'])>0}
    out=defaultdict(list)
    for ex,br in selection(folder).items():
        for k,p,q in br:
            if (str(p['pair_id']),str(q['pair_id']))not in keep:continue
            u,v=sources(db,p),sources(db,q)
            common={t:u[t]for t in sorted(u.keys()&v.keys())if u[t]!=1}
            if common:out[ex].append((k,p,q,common))
    db.close()
    return out
def fetch(folder,row,path):
    ex=row['ext_id'];info={}
    with h5py.File(path,'r')as f:
        for c,x,y,ctrl in row['pairs']:
            for r in (x,y):
                k=str(r['pair_id'])
                assert c+k not in info
                # A PV recipient can be reused across two types of contrasts.
                key=c+k
                info[key]=calc(f,ctrl,r['postid'],folder/(key+'.npz'))
    np.savez(folder/(ex+'.npz'),pairs=list(info))
    return info
if __name__=='__main__':
    folder=Path(sys.argv[1])
    sel=candidates(folder,Path(__file__).parent/'branches.tsv')
    print(len(sel),sum(map(len,sel.values())))
    if len(sys.argv)>2:
        out=folder/'sham';out.mkdir(exist_ok=True)
        obtain.extract=fetch
        for i,(ex,b) in enumerate(sel.items(),1):
            if int(sys.argv[2])<=i<=int(sys.argv[3]):obtain.fetch(out,dict(ext_id=ex,pairs=b),i)
