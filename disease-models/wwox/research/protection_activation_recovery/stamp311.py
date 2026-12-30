"""Public Allen r2.1 medium recording and spike clocks, mouse opportunities only.
Run stamp311.py CACHE MEDIUM OUT. Use CACHE from 296, MEDIUM the original medium SQLite
or a sparse copy containing exactly the three verified page intervals (inclusive, one-based).
Does not write raw data to the repository.
"""
import sqlite3,sys,hashlib
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np
from interval296 import events,clock,matrix,get,mask,linear_sum_assignment,dump
from sharing306 import baseline
PARTS=[(1,256,'f67c936e6e30fccb9431c5d3a3f59c9bd93db8816b78efc97fa9ae1410b3b221'),
 (13954,277424,'9962f4b7969c3ee5ec2c8128b9a67fb0ab7d1689add428b803863cf3fbf70e41'),
 (789912,884827,'46b9cec5b8feb8e4a2ebdaea2c54beff7d34322d128b0c8619d99869aba227fa')]

def load_extra(p,ids,rec):
    assert p.stat().st_size==11125997568
    with p.open('rb') as f:
        for lo,hi,digest in PARTS:
            f.seek(4096*(lo-1)); h=hashlib.sha256()
            for chunk in range(lo,hi+1,1024):
                h.update(f.read(4096*min(1024,hi+1-chunk)))
            assert h.hexdigest()==digest
    c=sqlite3.connect(p.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
    c.execute('pragma query_only=ON');c.execute('pragma trusted_schema=OFF')
    assert c.execute('select count(*) from recording not indexed').fetchone()==(874521,)
    assert c.execute('select count(*) from stim_spike not indexed').fetchone()==(6403585,)
    rates={k:(v if v else -1.) for k,v in c.execute('select id,sample_rate from recording not indexed') if k in rec}
    assert set(rates)==rec
    spikes=defaultdict(list)
    for k,m,u,v,z in c.execute('select stim_pulse_id,max_slope_time,onset_time,peak_time,max_slope from stim_spike not indexed'):
        if k in ids:spikes[k].append([m,u,v,z])
    c.close()
    return rates,spikes

def acquire(q,medium):
    data=[];ids=set();rec=set();check=Counter();cl=clock(q)
    for a,v in events(q):
        if not (a['main']and a['qc_pass']and len(v['k'])):continue
        t=matrix(v)
        if t['mv'].shape[1]!=13:continue
        for g in (250,4000):
            valid,flow=mask(t,g)
            on=t['onset'][:,:12]*1000
            hit=(t['freq'][:,0]==50)&(abs(t['gap'][:,0]*1000-g)<=5.00001)&(abs(on[:,8]-on[:,7]-g)<=5.00001)
            check[a['label'],g]+=int(valid.sum())
            if not hit.any(): continue
            u,times=get(t,hit,-1000 if a['sign']=='in' else 1000,cl)
            s=t['stim'][hit,:12].astype(int)
            r=t['src'][hit,0].astype(int)
            ids.update(s.ravel().tolist());rec.update(r.tolist())
            key=(a['label'],a['slice_id'],a['driver'],a['target'])
            data.append((key,g,s,r,{k:t[k][hit,:12]for k in ('ns','one','time','onset')},valid[hit],u,times))
    assert check['pvalb_E',250]==388 and check['pvalb_E',4000]==347
    rates,spikes=load_extra(medium,ids,rec)
    return data,rates,spikes

def classify(q,p,out):
    data,rates,spikes=acquire(q,p)
    groups=defaultdict(dict); ticks=defaultdict(dict)
    intervals=defaultdict(dict)
    for k,g,stim,src,t,good,u,times in data:
        z=np.full((*stim.shape,4),np.nan)
        for i,j in np.ndindex(stim.shape):
            ix=stim[i,j];ns=t['ns'][i,j]
            v=spikes[ix]
            if np.isfinite(ns):assert len(v)==ns,(len(v),ns)
            if len(v)==1:
                z[i,j]=v[0]
                assert np.isclose(t['time'][i,j],z[i,j,0],equal_nan=True,rtol=0.,atol=1e-10)
            valid=np.isfinite(z[i,j,:3])
            if len(v)==1:
                ticks[k[0]][ix]=[*z[i,j,:3],t['onset'][i,j]]
            if j==8 and t['one'][i,:8].all():
                item=(len(v),*valid,rates[src[i]])
                assert groups[k[0],g].setdefault(ix,item)==item
        dt=(z[:,:,:3]-t['onset'][:,:,None])*1000
        scale=np.array([rates[s] for s in src],dtype=float)
        sub=good&np.isfinite(times)&np.isfinite(u[:,10])&(u[:,10]>0)&np.isfinite(u[:,[11,12,13]]).all(1)
        vals=np.column_stack([dt[:,9:12,:].mean(1),dt[:,8,:],dt[:,5:8,:].mean(1),
                                u[:,3]-u[:,13],u[:,1],u[:,2]-u[:,12],scale,z[:,9:12,3].mean(1)])
        intervals[k][g]=(u[sub],times[sub],vals[sub])
    rows=[]
    for (lab,g),d in sorted(groups.items()):
        r=np.array(list(d.values()))
        for rate in np.unique(r[:,-1]):
            e=r[r[:,-1]==rate]
            s=e[:,0]==1
            q0=e[s,1:4].astype(bool)
            rows.append([lab,g,rate,len(e),s.sum(),(e[:,0]==0).sum(),*q0.sum(0),q0.all(1).sum(),
                           (~q0[:,0]&q0[:,1]).sum(),(~q0[:,0]&q0[:,2]).sum(),(~q0.any(1)).sum()])
    dump(out/'clocks311.tsv','path gap_ms rate sweeps single zero slope onset peak all slope_missing_onset_found slope_missing_peak_found no_time',rows)
    tbl=[]
    for lab,tr in sorted(ticks.items()):
        z=np.array(list(tr.values()))
        for j,key in enumerate(['slope','onset','peak','stim']):
            a=z[:,j];a=a[np.isfinite(a)]*1e6
            count=[int(np.sum(abs(a/v-np.rint(a/v))<1e-5)) for v in [10,20,25,40,50,100]]
            tbl.append([lab,key,len(tr),len(a),*count])
    dump(out/'grid311.tsv','path time single finite us10 us20 us25 us40 us50 us100',tbl)
    return intervals
if __name__=='__main__':classify(*map(Path,sys.argv[1:]))
