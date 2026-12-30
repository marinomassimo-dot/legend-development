"""Public Allen r2.1 recordings. Run fidelity310.py CACHE OUT with the cycle 296 inputs."""
from pathlib import Path
from collections import defaultdict
import sys
import numpy as np
from interval296 import events,clock,matrix,get,mask,linear_sum_assignment,dump
from sharing306 import baseline

def build(q):
    cl=clock(q); rows=defaultdict(list); ticks=defaultdict(dict)
    for a,v in events(q):
        if not (a['main']and a['qc_pass']and len(v['k'])):continue
        t=matrix(v)
        if t['mv'].shape[1]!=13:continue
        lab=a['label'];sgn=-1000 if a['sign']=='in' else 1000
        for g in (250,500,1000,2000,4000):
            good,flow=mask(t,g)
            on=t['onset'][:,:12]*1000
            hit=(t['freq'][:,0]==50)&(abs(t['gap'][:,0]*1000-g)<=5.00001)&(abs(on[:,8]-on[:,7]-g)<=5.00001)
            assert hit.sum()==flow[1]
            if not hit.any():continue
            u,times=get(t,hit,sgn,cl)
            src=t['src'][hit,0]
            prev=t['prev'][hit,0]
            idx=np.flatnonzero(hit)
            for k,j in enumerate(idx):
                # use one clock and one set of spike indicators per driver sweep, even with multiple targets
                m=tuple(t['one'][j,:12].astype(int));ns=tuple(np.nan_to_num(t['ns'][j,:12],nan=-1))
                dd=tuple(np.nan_to_num((t['time'][j,:12]-t['onset'][j,:12])*1000,nan=-1))
                item=(g,times[k],m,ns,dd)
                assert ticks[lab,a['slice_id'],a['driver']].setdefault(src[k],item)==item
            sub=good[hit]&np.isfinite(times)&np.isfinite(prev)&(prev>0)&np.isfinite(u[:,[11,12,13]]).all(1)
            dt=(t['time'][hit,:12]-t['onset'][hit,:12])*1000
            # following 3, pre-gap 3, and first returning response.
            val=np.column_stack([dt[:,9:12].mean(1),dt[:,5:8].mean(1),dt[:,8],
               u[:,3]-u[:,13],u[:,1],u[:,2]-u[:,12],u[:,3],u[:,13],u[:,0]])
            rows[lab,a['slice_id'],a['driver'],a['target'],g]=(flow,u[sub],val[sub],times[sub])
    return rows,ticks

def assign(x,y,mode):
    _,u,p,t=x;_,v,q,s=y
    dt=s[None,:]-t[:,None]
    cost=[abs(dt)/120.,abs(u[:,11,None]-v[None,:,11])/3.,abs(np.log2(u[:,10,None])-np.log2(v[None,:,10]))]
    if mode=='amp':
        scale=max(.1,np.median(abs(np.r_[u[:,0],v[:,0]]))*.5)
        cost.extend(abs(u[:,k,None]-v[None,:,k])/scale for k in (0,1))
    ok=(np.max(cost,axis=0)<=1.)&(dt!=0)
    a,b=linear_sum_assignment(np.where(ok,np.sum(cost,axis=0),1+len(cost)*(len(t)+len(s))))
    take=ok[a,b];a=a[take];b=b[take]
    if len(a)<2:return
    delta=q[b]-p[a]
    sign=dt[a,b]>0
    return delta,sign

def run(q,out):
    r,t=build(q);flow=[];results=[]
    for lab in sorted({k[0]for k in r}):
        for g in (250,500,1000,2000,4000):
            cells=[v for k,v in r.items()if k[0]==lab and k[-1]==g]
            if not cells:continue
            hit=[v for k,u in t.items() if k[0]==lab for v in u.values() if v[0]==g]
            f=sum(x[0]for x in cells)
            if lab=='pvalb_E'and g in (250,4000):
                baseline('PV full fits',f[-1],388 if g==250 else 347,axes=[('opportunities',f[1])],
                         reference_axes=[('opportunities',618 if g==250 else 533)],settings=g,reference_settings=g,atol=0.)
            m=np.array([v[2]for v in hit],int);ns=np.array([v[3]for v in hit])
            pre=m[:,:8].all(1)
            flow.append([lab,g,*f,len(hit),pre.sum(),m.all(1).sum(),np.sum(pre&(m[:,8]==0)),
                  np.sum(pre&~m[:,9:].all(1)),np.sum(pre&(ns[:,9:]==0).any(1)),np.sum(pre&(ns[:,9:]>1).any(1)),np.sum(pre&(ns[:,9:]<0).any(1)),
                  np.sum(pre&((ns[:,9:]==1)&(m[:,9:]==0)).any(1)),np.sum(pre&(ns[:,8]==0)),np.sum(pre&(ns[:,8]>1)),
                  np.sum(pre&(ns[:,8]<0)),np.sum(pre&(ns[:,8]==1)&(m[:,8]==0))])
            if g==250:continue
            for mode in ('base','amp'):
                sets=[]
                for k,v in r.items():
                    if k[0]!=lab or k[-1]!=g:continue
                    a=r.get((*k[:-1],250))
                    if a is None or min(len(a[1]),len(v[1]))<2:continue
                    z=assign(a,v,mode)
                    if z is not None:sets.append((k,*z))
                for both in (0,1):
                    sub=[(k,d,s)for k,d,s in sets if not both or (s.any()and not s.all())]
                    if not sub:continue
                    avg=lambda a,b: (a[b].mean(0)+a[~b].mean(0))/2 if both else a.mean(0)
                    d=np.array([avg(a,b)for k,a,b in sub])
                    diff=np.column_stack([d,d[:,0]-d[:,1],d[:,6]-d[:,4]])
                    results.append([lab,g,mode,both,len(sub),len(set(k[1]for k,a,b in sub)),len(set(k[1:3]for k,a,b in sub)),sum(len(b)for k,a,b in sub),
                         *np.median(diff,axis=0),sum(d[:,0]<0),sum(d[:,3]>0),sum((d[:,0]<0)&(d[:,3]>0)),sum((diff[:,9]<0)&(diff[:,10]>0))])
    dump(out/'fidelity310.tsv','path gap_ms opportunities delivered single fit9 fit12 sources first8_full all12_full return_imperfect follow_imperfect follow_zero follow_multi follow_unknown follow_untimed return_zero return_multi return_unknown return_untimed',flow)
    dump(out/'delay310.tsv','path gap_ms recipe both_orders connections slices drivers contrasts latency_late_ms latency_pre_ms latency_first_ms amplitude_fit_late_mV amplitude_pre_mV amplitude_fit_first_mV raw_late_mV sham_late_mV raw_start_mV latency_change_ms amplitude_change_mV faster larger both both_pre_subtracted',results)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
