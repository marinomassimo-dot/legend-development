"""Crossed connection plus three unconnected negative directions in mouse SynPhys r2.1.
Only Pvalb drivers. Analyze both targets under simultaneous clamp. No charge interpretation.
"""
from pathlib import Path
import numpy as np,h5py,os,sys,json,csv,hashlib
import current,obtain
from synapse279 import connect
from trace import extract as extract_voltage
from remote import root
def candidates():
 db=connect(Path(os.environ['SYNDB']))
 q="""select p.id as pair_id,e.ext_id,s.age,s.id as slice_id,e.id as exp,da.device_id as preid,db.device_id as postid,
 a.cre_type as driver,b.cell_class as target,b.cell_class_nonsynaptic as independent,p.n_in_test_spikes as n,p.has_synapse,p.has_electrical,p.has_polysynapse,sy.synapse_type as sign
 from pair p join cell a on a.id=p.pre_cell_id join cell b on b.id=p.post_cell_id join electrode da on da.id=a.electrode_id join electrode db on db.id=b.electrode_id
 join experiment e on p.experiment_id=e.id join slice s on e.slice_id=s.id left join synapse sy on sy.pair_id=p.id
 where s.species='mouse' and a.cre_type='pvalb' and b.cell_class='ex' order by p.id"""
 data={}
 for r in db.execute(q):
    data.setdefault(r['exp'],{})[r['preid'],r['postid']]=dict(r)
 rows=[]
 for g in data.values():
    for (a,b),i in g.items():
        if i['sign']!='in' or i['has_electrical'] or i['has_polysynapse']:continue
        for c,d in g:
            if len(set((a,b,c,d)))!=4:continue
            neg=[g.get(k) for k in ((c,b),(a,d),(c,d))]
            if any(not x or (x['has_synapse'],x['has_electrical'],x['has_polysynapse'])!=(0,0,0) or (x['n'] or 0)<10 for x in neg):continue
            rows.append(dict(ext_id=i['ext_id'],slice_id=i['slice_id'],pair_id=i['pair_id'],preid=a,postid=b,pre2=c,post2=d,negative=','.join(str(x['pair_id']) for x in neg),support=min(x['n'] for x in neg),independent=int(i['independent']=='ex' and neg[1]['independent']=='ex')))
 db.close()
 return rows
def extract(folder,row,path):
 base=folder/row['ext_id'];c={row['preid']:1,row['pre2']:0}
 with h5py.File(path,'r')as f:
    got={str(p):current.calc(f,c,p,str(base)+'.'+str(p)+'.npz') for p in (row['postid'],row['post2'])}
    np.savez(str(base)+'.npz',pair=row['pair_id'])
 return got
if __name__=='__main__':
 a=candidates();print(len(a),len(set(k['ext_id'] for k in a)))
 with open(sys.argv[1],'w')as f:
    w=csv.DictWriter(f,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
 folder=root/'crossed';folder.mkdir(exist_ok=True)
 obtain.extract=extract
 for j,row in enumerate(a):
    if str(row['pair_id'])in sys.argv[2:]:obtain.fetch(folder,row,j+1)
