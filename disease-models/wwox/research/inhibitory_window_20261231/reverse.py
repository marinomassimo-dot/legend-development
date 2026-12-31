"""Re-extract the opposing input from the same Allen r2.1 recordings only."""
from contrast import dataset,match,Path,sys
from choose import select,connect,group,SOURCE,FIELDS
from trace import sources,calc
from collections import Counter
import obtain,h5py,json,datetime

def back(folder):
    db=connect(folder)
    z={q['pair_id']:i for i,q in enumerate(select(folder)[1:],1)}
    eligible=Counter(i for i,s,a,b in match(dataset(folder,1,100),'main','relative'))
    rows=[]
    fields=FIELDS+',rev.id rev_id,e.ext_id,da.device_id as preid,db.device_id as postid'
    src=SOURCE.replace(' where',' join pair rev on rev.post_cell_id=p.pre_cell_id and rev.pre_cell_id=p.post_cell_id join electrode da on da.id=a.electrode_id join electrode db on db.id=b.electrode_id where')
    for r in db.execute('select '+fields+src):
        if group(r)=='E_pvalb'and r['qc_pass']and r['rev_id']in z:
            x=dict(r);i=z[x['rev_id']];s=sources(db,x)
            if len(s)>1 and eligible[i]:
                x.update(ctrl=s,index=i,forward=eligible[i])
                rows.append(x)
    db.close()
    assert len(set(q['index']for q in rows))==len(rows)
    return sorted(rows,key=lambda x:x['index'])

def extract(folder,row,path):
    with h5py.File(path,'r')as f:
        return calc(f,row['ctrl'],int(row['postid']),folder/(row['ext_id']+'.npz'))
if __name__=='__main__':
    folder=Path(sys.argv[1])
    rows=back(folder)
    print(len(rows),[(r['index'],r['forward']) for r in rows],flush=True)
    if len(sys.argv)>2:
        out=folder/'reverse';out.mkdir(exist_ok=True)
        obtain.extract=extract
        for r in rows:
            if obtain.now()[:19]>=sys.argv[2][:19]:break
            obtain.fetch(out,r,r['index'])
