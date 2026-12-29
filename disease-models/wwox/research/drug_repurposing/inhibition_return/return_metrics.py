"""Reproduce the two released indices and contrast the same 12-pulse sweeps."""
import json,sys
from itertools import groupby
from pathlib import Path
import numpy as np
from synphys import connect,folds,write
from collections import defaultdict
def aggregate(small,cache):
    source=np.load(cache)
    a,meta=source['samples'],source['info']
    q=defaultdict(list)
    for kind,aid,ok,r in folds(connect(small)):
        if ok:
            for (mode,hz,t),m in json.loads(r[12]):
                if mode=='ic' and hz==50 and t:q[int(r[0]),round(t*1000)].append(m)
    strata=defaultdict(list)
    for i,r in enumerate(meta):strata[int(r[0]),int(r[10])].append(i)
    checks=defaultdict(list)
    stats=defaultdict(list)
    curves=defaultdict(list)
    by_delay=defaultdict(list)
    for (p,t),ii in strata.items():
        cell=meta[ii[0],7]
        specimen=int(meta[ii[0],3])
        scale=float(meta[ii[0],8])
        b=a[ii]
        y=b[:,:,0]/scale
        all12=np.isfinite(y).all(1)
        all9=np.isfinite(y[:,:9]).all(1)
        one=all12&(b[:,:,1]==1).all(1)
        for original_delay in sorted(set(meta[ii,13])):
            v=y[meta[ii,13]==original_delay]
            a9=np.isfinite(v[:,:9]).all(1)
            a12=np.isfinite(v).all(1)
            for group,key,values in [(a9,'stp_recovery_single',v[a9,8]-v[a9,0]),(a12,'stp_recovery',np.median(v[a12,8:]-v[a12,:4],axis=1))]:
                if group.sum()>=2:
                    by_delay[p,t,key,cell].append((int(group.sum()),float(np.median(values))))
        for lab,ix,column in [('same',all12,0),('single',one,0),('fit',one,8),('noise',one,2),('slope',one&(b[:,:,12]==1).all(1)&(b[:,:,5]>0).all(1),5)]:
            use=ix&np.isfinite(b[:,:,column]).all(1)
            if use.sum()<2:continue
            u=b[use,:,column]
            z=u/scale if column!=5 else u/np.median(u[:,0])
            change=z[:,8:]-z[:,:4]
            first=change[:,0]
            sustained=np.median(change,axis=1)
            late=np.median(change[:,1:],axis=1)
            for cut in (2,3,5,8):
                if use.sum()<cut:continue
                vals=[specimen,use.sum(),np.median(first),np.median(sustained),np.median(first)-np.median(sustained),
                      np.median(late),np.mean(first),np.mean(late),np.median(first-late),
                      np.median(first)*abs(scale)*1000 if column!=5 else float('nan')]
                stats[cell,t,lab,cut].append(vals)
                if cut==3:
                    curves[cell,t,lab].append([specimen,*np.median(z,axis=0)])
    for (p,t,key,cell), observed in by_delay.items():
        # Distinct unrounded gaps may share one nominal bin. Compare multisets.
        expected=sorted((m[key][2],m[key][0]) for m in q[p,t] if np.isfinite(m[key][0]))
        assert len(observed)==len(expected)
        for (n,v),(nn,vv) in zip(sorted(observed),expected):
            checks[cell,key].append((abs(v-vv),int(n!=nn)))
    assert sum(map(len,by_delay.values()))==sum(int(np.isfinite(m[k][0])) for ms in q.values() for m in ms for k in ('stp_recovery','stp_recovery_single'))
    def grouped(z):
        d=np.array(z)
        return np.stack([np.median(d[d[:,0]==v,1:],axis=0) for v in np.unique(d[:,0])])
    rows=[]
    for (cell,t,lab,cut),rr in sorted(stats.items()):
        z=grouped(rr)
        stats0=np.median(z,axis=0)
        dif=z[:,3]
        om=[np.median(np.delete(dif,i)) for i in range(len(dif))] if len(dif)>1 else []
        rows.append([cell,t,lab,cut,len(rr),len(dif),sum(r[1] for r in rr),sum(dif<0),*map(float,stats0[1:]),float(min(om)) if om else 'NA',float(max(om)) if om else 'NA'])
    write('common','circuit ms method minimum pairs clusters sweeps negative first train difference later mean_first mean_later within_sweep first_mV omit_low omit_high',rows)
    write('pulse_curve','circuit ms method pairs clusters '+' '.join('p'+str(j+1) for j in range(12)),
          [[k,t,lab,len(rr),len(grouped(rr)),*map(float,np.median(grouped(rr),axis=0))] for (k,t,lab),rr in sorted(curves.items())])
    write('reproduce','circuit metric comparisons max_abs_error n_mismatch',
          [[k,l,len(z),max(r[0] for r in z),sum(r[1] for r in z)] for (k,l),z in sorted(checks.items())])
if __name__=='__main__':aggregate(*sys.argv[1:])
