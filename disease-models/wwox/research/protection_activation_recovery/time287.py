"""Public Allen mouse events280 cache plus the r2.1 small directory.
Run time287.py CACHE OUT with Python and NumPy at project root.
Export pair-level diagnostic summaries only, no raw traces or IDs.
"""
from pathlib import Path
import numpy as np
from measurement280 import PAIRS,VARS,matrix,view,group
from synapse279 import connect,dump
from events280 import HASH
import collections,sys
def events(q,validate=False):
    db=connect(q)
    cmd=PAIRS.replace('from dynamics d',',z.latency as synlat,e.acsf,e.target_temperature temp,e.target_region reg from dynamics d')
    with np.load(q/'events280.npz',allow_pickle=False)as data:
        assert data['hash'].item()==HASH
        rows=list(db.execute(cmd));assert set(str(a['pair_id'])for a in rows)==set(data.files)-{'hash'}
        for row in rows:
            a=dict(row);a['label']=group(a)
            if validate or a['label']!='other':
                a['main']=bool(a['acsf']=='1.3mM Ca & 1mM Mg' and a['temp']==32 and a['reg']=='VisP')
                yield a,view(a,data[str(a['pair_id'])])
def usable(t,hz):
    onset=t['onset'][:,:9]*1000
    return (t['freq'][:,0]==hz)&(abs(t['gap'][:,0]*1000-250)<=5.001)&(abs(onset[:,8]-onset[:,7]-250)<=5.001)&(np.abs(np.diff(onset[:,:8],axis=1)-1000/hz)<2.001).all(1)
def med(z):
    return float(np.median(z)) if len(z) else np.nan
def main(q,out):
    tests=[];aide=collections.defaultdict(list);summary=[]
    for a,v in events(q,True):
        f=np.isfinite(v['delay']);n=f.sum();u=v['delay'][f]
        b=a['synlat']
        tests.append((n,int(n>0),int(len(set(u))>1),int(n>0 and b is not None and np.max(np.abs(u-b))>1e-8)))
        if not len(v['k']) or a['label']=='other' or not a['qc_pass']:continue
        t=matrix(v)
        if t['onset'].shape[1]!=13:continue
        dt=(t['time']-t['onset'])*1000
        complete=np.all(t['one'][:,:9]==1,axis=1)
        valid=complete&np.all(t['fit'][:,:9]==1,axis=1)
        for hz in [10,20,50,100]:
            sel=usable(t,hz)
            for tag,flag in [('spike',complete),('fit',valid),('top',valid&(t['mv'][:,0]>.25))]:
                m=sel&flag
                if m.sum()<3:continue
                for setting in (['all','main'] if a['main'] else ['all']):
                    e=dt[m,0];l=dt[m,5:8].mean(1);r=dt[m,8]
                    qv=[med(e),med(l-e),med(r-e),med(abs(e-med(e))),med(abs(r-med(r)))]
                    if tag!='spike':
                        mv=t['mv'][m]
                        qv.extend([med(mv[:,0]),med(mv[:,5:8].mean(1)-mv[:,0]),med(mv[:,8]-mv[:,0])])
                    else:qv.extend([0,0,0])
                    aide[(setting,a['label'],hz,tag)].append([a['slice_id'],a['driver'],m.sum(),*qv])
    for key,rows in sorted(aide.items()):
        z=np.array(rows)
        ids=np.unique(z[:,1])
        slices=np.unique(z[:,0])
        cell=np.stack([np.median(z[z[:,1]==i,3:],0)for i in ids])
        sl=np.stack([np.median(z[z[:,0]==i,3:],0)for i in slices])
        mid=np.median(z[:,3:],axis=0)
        summary.append([*key,len(rows),len(slices),len(ids),int(z[:,2].sum()),*mid[:5],*np.median(cell,0)[1:3],*np.median(sl,0)[1:3],sum(cell[:,1]>0),sum(cell[:,2]>0),*([np.nan]*3 if key[-1]=='spike'else mid[5:])])
    dump(out/'fixed287.tsv','pairs finite_latencies usable_pairs more_than_one_unique pair_diff_gt_10ns',[[len(tests),*np.sum(tests,axis=0)]])
    dump(out/'time287.tsv','setting projection Hz filter pairs slices drivers retained_pair_trains first_ms late_minus_first_ms test_minus_first_ms mad_first_ms mad_test_ms driver_late driver_test slice_late slice_test drivers_late_slower drivers_test_slower first_mv late_minus_first_mv test_minus_first_mv',summary)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
