"""Public mouse pairs in the same experiment. See branch_plan.md."""
from choose import FIELDS,SOURCE,connect
import h5py,numpy as np,sys,json
from pathlib import Path
from collections import defaultdict
from trace import calc
import obtain
from bulk import save
def selection(folder):
    db=connect(folder)
    fields=FIELDS+',e.ext_id,p.pre_cell_id,da.device_id as preid,db.device_id as postid'
    src=SOURCE.replace(' where',' join electrode da on da.id=a.electrode_id join electrode db on db.id=b.electrode_id where')
    groups=defaultdict(list)
    for r in db.execute('select '+fields+src):
        if r['pre']=='pvalb'and r['has_synapse']and r['sign']=='in'and not r['has_electrical']and not r['has_polysynapse']:
            groups[r['ext_id'],r['preid']].append(dict(r))
    db.close()
    ab=defaultdict(list)
    for (ex,u),g in groups.items():
        g.sort(key=lambda r:(-int(r['n_source_events']or 0),r['pair_id']))
        pv=[r for r in g if r['post']=='pvalb']
        e=[r for r in g if r['cb']=='ex']
        ok=[r for r in pv if r['qc_pass']]
        if e and pv:ab[ex].append(('cross',pv[0],e[0]))
        if len(ok)>=2:ab[ex].append(('like',ok[0],ok[1]))
    assert sum(k=='cross' for b in ab.values()for k,x,y in b)==37
    for b in ab.values():
        for k,x,y in b:assert len(set([x['preid'],x['postid'],y['postid']]))==3
    return dict(sorted(ab.items(),key=lambda z:(not any(k=='cross'for k,x,y in z[1]),z[0])))
def get(folder,row,path):
    ex=row['ext_id'];info={}
    with h5py.File(path,'r')as f:
        for c,x,y in row['pairs']:
            for r in (x,y):
                k=str(r['pair_id'])
                if k not in info:info[k]=calc(f,{int(r['preid']):1},r['postid'],folder/(k+'.npz'))
    np.savez(folder/(ex+'.npz'),pairs=list(info))
    return info
if __name__=='__main__':
    folder=Path(sys.argv[1])
    sel=selection(folder)
    print(len(sel),sum(any(t[0]=='cross'for t in v)for v in sel.values()))
    if len(sys.argv)>2:
        out=folder/'branch';out.mkdir(exist_ok=True)
        obtain.extract=get
        for i,(ex,b) in enumerate(sel.items(),1):
            if int(sys.argv[2])<=i<=int(sys.argv[3]):obtain.fetch(out,dict(ext_id=ex,pairs=b),i)
