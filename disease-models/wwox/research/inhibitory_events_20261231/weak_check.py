"""Audit cluster and channel indexing without any assumption of a response."""
from weak import *
def run(src,out):
 log=json.loads((src/'archive.json').read_text())
 rows=[]
 for row in log['files']:
    i=row['i']
    if row['status']!='ok':print(row);continue
    z=np.load(src/f'file{i}.npz')
    pc=z['clusters.peakChannel'].astype('i');loc=np.array([i.split('\t')[-1] for i in z['channels.brainLocation'][1:]])
    q=z['clusters._phy_annotation']==2;u=z['trials.visualStim_times_u']
    assert np.min(pc)>=1 and np.max(pc)<=len(loc)
    assert u.min()>=0 and u.max()<len(pc)
    stable=np.append(loc,'X')[pc]==loc[pc-1]
    roi=extract(z)
    rows.append(dict(file=i,clusters=len(pc),single=q.sum(),first_cluster=int((u==0).any()),last_cluster=int((u==len(q)-1).any()),channels=len(loc),minimum=pc.min(),maximum=pc.max(),equal_n=int((pc==len(loc)).sum()),unstable_single=int((~stable&q).sum()),border=sum((~stable[r]).sum() for r in roi.values()),rep_min=int(z['trials.repNum'].min())))
 dump(out/'channel_check.tsv',rows)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
