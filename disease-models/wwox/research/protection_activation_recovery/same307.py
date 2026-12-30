"""Public mouse reference. Run same307.py CACHE OUT with the cycle 306 inputs.
Reuses recorded presynaptic pulse identities across two postsynaptic recordings.
"""
from pathlib import Path
import sys
import numpy as np
from itertools import combinations
from collections import defaultdict
from interval296 import events,get,mask,matrix,clock,linear_sum_assignment,dump
from coincide297 import difference
from sharing306 import flags,read_pairs,prior,dyads,baseline
from loop4_checks import selection

def bundle(q):
    d=defaultdict(list);cl=clock(q)
    for a,v in events(q):
        if not (a['main']and a['qc_pass']and len(v['k'])):continue
        t=matrix(v)
        if t['mv'].shape[1]!=13:continue
        result=[]
        for g in (250,4000):
            hit,_=mask(t,g)
            rows,times=get(t,hit,-1000 if a['sign']=='in' else 1000,cl)
            k=t['src'][hit,0].astype(int)
            assert len(k)==len(set(k))
            result.append({r:(t['stim'][hit,:12][j],rows[j],times[j]) for j,r in enumerate(k)})
        if all(result):
            d[a['label'],a['slice_id'],a['driver']].append((a['target'],result))
    return d

def align(f,g):
    r=[]
    for a,b in zip(f,g):
        common=sorted(set(a)&set(b))
        if not common:return
        assert all(np.array_equal(a[i][0],b[i][0])and a[i][-1]==b[i][-1]for i in common)
        r.append((np.array([[a[i][1],b[i][1]]for i in common]),np.array([a[i][-1]for i in common])))
    return r

def assign(aligned,mode):
    (x,tx),(y,ty)=aligned
    dt=ty[None,:]-tx[:,None]
    cost=[abs(dt)/120.]
    if mode!='time':
        with np.errstate(divide='ignore',invalid='ignore'):
            cost.append(abs(np.log2(x[:,0,None,10])-np.log2(y[None,:,0,10])))
        for i in [0,1]:
            cost.append(abs(x[:,i,None,11]-y[None,:,i,11])/3.)
            if mode=='adjust':
                scale=max(.1,np.median(abs(np.r_[x[:,i,0],y[:,i,0]]))*.5)
                for k in (0,1):cost.append(abs(x[:,i,None,k]-y[None,:,i,k])/scale)
    ok=(np.max(cost,axis=0)<=1.)&(dt!=0)
    a,b=linear_sum_assignment(np.where(ok,np.sum(cost,axis=0),1+len(cost)*(len(x)+len(y))))
    h=ok[a,b];a=a[h];b=b[h]
    if len(a)<2:return
    dif=np.array([difference(x[a,i],y[b,i])for i in [0,1]])
    raw=dif.mean(axis=1)
    pos=dt[a,b]>0
    bal=np.mean([dif[:,pos].mean(1),dif[:,~pos].mean(1)],axis=0) if pos.any()and not pos.all()else None
    return len(a),raw,bal

def simultaneous(q):
    stats=defaultdict(lambda:defaultdict(dict))
    for (lab,s,d),targets in bundle(q).items():
        if len(targets)<2:continue
        for (f,x),(g,y) in combinations(sorted(targets),2):
            assert f!=g
            k=(s,d,f,g)
            a=align(x,y)
            if not a:continue
            for m in ['time','voltage','adjust']:
                z=assign(a,m)
                if z is None:continue
                n,u,v=z
                stats[lab][m][k]=(n,u)
                if v is not None:stats[lab][m+'_orders'][k]=(n,v)
    return stats

def outcome(v,w,threshold,rule):
    f=np.array([flags(x,threshold) if rule=='all' else (x[:2]>threshold)for x in v])
    return f[:,w] if w<2 else f.all(1)

def summarize(stats,out):
    labels=['first','later','joint']
    report=[];shift=[]
    for lab,design in sorted(stats.items()):
        for m in ['time','voltage','adjust','time_orders','voltage_orders','adjust_orders']:
            units=design[m]
            base=design['time']
            assert units.keys()<=base.keys()
            for rule in ['all','raw']:
                for th in [0.,.020]:
                    for w,title in enumerate(labels):
                        def discord(z):
                            i,j=outcome(z[1],w,th,rule)
                            return int(i!=j)
                        a=sum(outcome(v,w,th,rule).all() for n,v in units.values())
                        b=sum(discord(z)for z in units.values())
                        slices={k[0]for k in units};drivers={k[1]for k in units}
                        miss=np.mean([np.mean([discord(z)for k,z in units.items()if k[0]==s])for s in sorted(slices)])if slices else 'NA'
                        report.append([lab,m,rule,th,title,len(slices),len(drivers),len(units),sum(n for n,v in units.values()),a,b,len(units)-a-b,miss])
                        if units:
                            before=np.mean([discord(z) for z in base.values()])
                            after=b/len(units)
                            retained=np.mean([discord(base[k])for k in units])
                            parts=selection(base,units,units,before=before,restricted=retained,after=after)
                            shift.append([lab,m,rule,th,title,parts['total'],parts['retained'],before,retained,after,parts['attrition'],parts['adjustment']])
    dump(out/'same307.tsv','path design check cutoff_mV phase slices drivers dyads matched_visits yes_yes discordant no_no discordant_equal_slice',report)
    dump(out/'select307.tsv','path design check cutoff_mV phase all_dyads dyads before restricted after selection adjustment',shift)

def kinetic(out):
    rows=[]
    for kind,peak,tau in [('amplitude',1.24,1.),('faster',1.24,22.64/29.35),('matched_area',1.24,1/1.24)]:
        for u in [0,.5,1.,2.]:
            val=peak*np.exp(-u/tau)
            rows.append([kind,u,peak,tau,val/np.exp(-u),tau*val/np.exp(-u),np.exp(-u/tau)])
    dump(out/'kernel307.tsv','case time_ref_tau peak_rel tau_rel instantaneous_rel remaining_area_rel remaining_fraction',rows)

if __name__=='__main__':
    q,out=map(Path,sys.argv[1:])
    sets=read_pairs(q);prior(sets,out)
    m='strict_both';s=sets[m,'pvalb_E']
    baseline('shared driver',sum(t=='driver' for t,_,_ in dyads(s)),2,axes=[('connection',len(s))],
             reference_axes=[('connection',25)],settings=m,reference_settings='strict_both',atol=0.)
    summarize(simultaneous(q),out);kinetic(out)
