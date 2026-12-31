"""Public mouse current under voltage clamp. MIES command channel mapping checked by device.
A command cannot establish an axonal action potential. Local waveforms only.
"""
import numpy as np,h5py
from trace import start,rate,sources,txt,sweep,electrode,unit,phys
from choose import select,connect
from pathlib import Path
from collections import Counter
import json,sys,os
def hold(f):
    lab=next(iter(f['general/labnotebook'].values()))
    keys=[txt(k) for k in lab['numericalKeys'][0]]
    tab=lab['numericalValues'][:]
    lookup={}
    for d in range(8):
        for row in tab:
            if row[keys.index('V-Clamp Holding Enable'),d]!=1:continue
            val=row[keys.index('V-Clamp Holding Level'),d]
            num=row[keys.index('SweepNum'),d]
            if np.isfinite(val+num):
                key=(int(num),d)
                if key in lookup and abs(lookup[key]-val)>0.1:lookup[key]=np.nan
                else:lookup[key]=val
    return lookup

def calc(f,ctrl,post,out):
    ac=f['acquisition/timeseries']
    st=f['stimulus/presentation']
    lookup=hold(f)
    count=Counter();records=[];hist=[]
    vs={};ss={}
    for k,g in ac.items():vs.setdefault(sweep(k),{})[electrode(g)]=g
    for k,g in st.items():ss.setdefault(sweep(k),{})[electrode(g)]=g
    for i,rec in vs.items():
        if post not in rec or i not in ss:continue
        y=rec[post]
        if unit(y)!='A':continue
        r=rate(y)
        if r<10000:continue
        signals=ss[i]
        if post not in signals:continue
        stim={}
        for d,v in signals.items():
            if unit(v)!='V':continue
            u=phys(v)
            if np.ptp(u)<25:continue
            stim[d]=np.flatnonzero(np.diff(u)>.5*np.ptp(u))+1
        for d,c in ctrl.items():
            if d not in stim or d not in rec or unit(rec[d])!='A':continue
            p=stim[d]
            if len(p)<12:continue
            times=(p[:12]-p[0])*1000./r
            isi=np.diff(times)
            if max(np.abs(isi[:7]-50))>.2 or max(np.abs(isi[8:11]-50))>.2:continue
            gap=isi[7]
            if not 240<=gap<=260:continue
            count['protocol']+=1
            if any(rate(v)!=r or abs(start(v)-start(y))>.0001 for v in [rec[d],*signals.values()]):
                count['clock']+=1
                continue
            lo,hi=p[0]-int(round(r*.1)),p[8]+int(round(r*.04))
            if lo<0 or min(len(y['data']),len(rec[d]['data']))<hi:
                count['short']+=1
                continue
            if any(q!=d and ((a>=lo)&(a<hi)).any() for q,a in stim.items()):
                count['overlap']+=1
                continue
            if np.ptp(phys(signals[post])[lo:hi])>.1:
                count['drive']+=1
                continue
            post_v=phys(y)
            if not np.isfinite(post_v[lo:hi]).all():
                count['nonfinite']+=1
                continue
            def cut(ref,l,u):
                a=np.rint(np.arange(l*5,u*5+1)*r/5000.).astype(int)+ref
                return np.add.reduceat(post_v[a[0]:a[-1]].astype(float),a[:-1]-a[0])/np.diff(a)
            def prior(ch):
                return max([int(v[v<lo][-1]) for k,v in stim.items() if ch(k) and (v<lo).any()]+[-10*int(r)])
            dist=lambda q:(p[0]-prior(q))*1e3/r
            own=dist(lambda k:k==post)
            other=dist(lambda k:k!=post and k!=d)
            h=lookup.get((i,post),np.nan)
            ph=lookup.get((i,d),np.nan)
            target=-55 if abs(h+55)<=5 else -70 if abs(h+70)<=5 else 0
            records.append(([i,d,c,r,gap,own,other,p[0]/r,h,ph,target],cut(p[0],-100,585),cut(p[8],-100,40)))
            count['retained']+=1
            if target==0:count['unknown']+=1
    if not records:np.savez_compressed(out,meta=np.empty((0,11)))
    else:
        meta,a,b=map(list,zip(*records))
        np.savez_compressed(out,meta=np.array(meta),a=np.array(a,dtype='f'),b=np.array(b,dtype='f'))
    return dict(count)

def extract(folder,row,path):
    db=connect(folder.parent,check=None)
    ctrl=sources(db,row)
    db.close()
    with h5py.File(path,'r')as f:
        return calc(f,ctrl,int(row['postid']),folder/(row['ext_id']+'.npz'))

def choose(folder):
    db=connect(folder)
    q='select holding,manual_qc_pass from avg_response_fit f join synapse s on s.id=f.synapse_id where s.pair_id=? and clamp_mode="vc"'
    accepted={}
    for j,row in enumerate(select(folder)):
        z=dict(map(tuple,db.execute(q,[row['pair_id']])))
        if -55 in z and -70 in z:
            accepted[j]=(row,z[-55],z[-70])
    db.close()
    assert len(accepted)==84
    return accepted

if __name__=='__main__':
    folder=Path(sys.argv[1])
    import obtain
    obtain.extract=extract
    for j,(row,_,_) in choose(folder).items():
        if int(sys.argv[2])<=j<=int(sys.argv[3]):
            obtain.fetch(folder/'current',row,j)
