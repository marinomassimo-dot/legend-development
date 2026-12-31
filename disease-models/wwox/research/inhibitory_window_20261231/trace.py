"""Read one mouse acquisition locally. No raw-data redistribution.
Keep every recognized 8 + recovery command. Reject simultaneous stimuli.
Device IDs are zero-based. Use physical times, never rounded stimulus names.
"""
import numpy as np, h5py
from collections import Counter
import re,sys
from pathlib import Path
from choose import connect, select

def txt(v):
    if isinstance(v,(bytes,np.bytes_)):return v.decode()
    return str(v)

def electrode(g):
    return int(re.search(r'(\d+)$',txt(g['electrode_name'][0])).group(1))

def sources(db,row):
    sql="""select p.id,a.cre_type,d.device_id,p.has_synapse,p.has_electrical,p.has_polysynapse,p.n_in_test_spikes
    from pair p join cell a on a.id=p.pre_cell_id join electrode d on d.id=a.electrode_id
    where p.post_cell_id=(select post_cell_id from pair where id=?)"""
    ctrl={int(row['preid']):1}
    for _,cre,k,s,e,m,n in db.execute(sql,[int(row['pair_id'])]):
        if k is not None and (s,e,m)==(0,0,0) and n and n>=10:
            assert k not in ctrl
            ctrl[k]=0 if cre=='pvalb' else -1
    return ctrl

def sweep(k):
    return int(k.split('_')[1])

def unit(v):
    return txt(v['data'].attrs['unit'])

def phys(v):
    return v['data'][:].astype('f')*(1e3 if unit(v)=='V' else 1e12)*float(v['data'].attrs['conversion'])

def rate(v):
    return float(v['starting_time'].attrs['rate'])

def start(v):
    return float(v['starting_time'][0])

def calc(f,ctrl,post,out):
    ac=f['acquisition/timeseries']
    st=f['stimulus/presentation']
    count=Counter()
    records=[]
    history=[]
    recency=[]
    vs={}
    ss={}
    for k,g in ac.items():
        vs.setdefault(sweep(k),{})[electrode(g)]=g
    for k,g in st.items():
        ss.setdefault(sweep(k),{})[electrode(g)]=g
    for i,rec in vs.items():
        if post not in rec or i not in ss:continue
        y=rec[post]
        if unit(y)!='V':continue
        r=rate(y)
        if r<10000:continue
        signals=ss[i]
        if post not in signals:continue
        stim={}
        for d,v in signals.items():
            if unit(v)!='A':continue
            u=phys(v)
            if np.ptp(u)<50:continue
            stim[d]=np.flatnonzero(np.diff(u)>.5*np.ptp(u))+1
        for d,c in ctrl.items():
            if d not in stim or d not in rec or unit(rec[d])!='V':continue
            p=stim[d]
            if len(p)<12:continue
            times=(p[:12]-p[0])*1000./r
            isi=np.diff(times)
            if max(np.abs(isi[:7]-20))>.2 or max(np.abs(isi[8:11]-20))>.2:continue
            gap=isi[7]
            if not 120<=gap<=4050:continue
            count['protocol']+=1
            if any(rate(v)!=r or abs(start(v)-start(y))>.0001 for v in [rec[d],*signals.values()]):
                count['clock']+=1
                continue
            pre=int(round(r*.1))
            end=int(round(r*.019))
            lo,hi=p[0]-pre,p[8]+end
            if lo<0 or min(len(y['data']),len(rec[d]['data']))<hi:
                count['short']+=1
                continue
            # Any pulse on a different channel in the same interval?
            if any(q!=d and ((a>=lo)&(a<hi)).any() for q,a in stim.items()):
                count['overlap']+=1
                continue
            if np.ptp(phys(signals[post])[lo:hi])>1:
                count['drive']+=1
                continue
            pre_v=phys(rec[d])
            post_v=phys(y)
            if not (np.isfinite(pre_v[lo:hi]).all() and np.isfinite(post_v[lo:hi]).all()):
                count['nonfinite']+=1
                continue
            # Somatic threshold crossings. Record times relative to each command.
            crossings=(np.flatnonzero(np.diff((pre_v>=-10).astype(int))==1)+1)
            cs=(crossings[(crossings>=lo)&(crossings<hi)]-p[0])*1000./r
            # Save small local segments reduced to 0.2 ms bins for waveform checks.
            # First reference is pulse one, second is pulse nine.
            def cut(ref,l,u):
                a=np.rint(np.arange(l*5,u*5+1)*r/5000.).astype(int)+ref
                return np.add.reduceat(post_v[a[0]:a[-1]].astype(float),a[:-1]-a[0])/np.diff(a)
            v1=cut(p[0],-100,140+min(240,int(gap)-1))
            v2=cut(p[8],-100,19)
            tail=np.full(2400,np.nan)
            tail[:len(v1)]=v1
            prev=max([int(z[z<lo][-1]) for z in stim.values() if (z<lo).any()]+[-10*int(r)])
            drive=int(np.max(post_v[lo:hi])>=-10.)
            prior=lambda q:max([int(v[v<lo][-1]) for k,v in stim.items() if q(k) and (v<lo).any()]+[-10*int(r)])
            stim_self=prior(lambda k:k==post)
            stim_other=prior(lambda k:k!=post and k!=d)
            history.append([(p[0]-stim_self)*1e3/r,(p[0]-stim_other)*1e3/r,p[0]/r])
            priorx=post_v[max(0,lo-int(2*r)):lo]
            high=np.flatnonzero(priorx>=-10)
            recency.append(1e3*(pre+len(priorx)-high[-1])/r if len(high) else 99999.)
            records.append(([i,d,c,r,gap,(p[0]-prev)*1e3/r,drive],times[:9],cs,tail,v2))
            count['retained']+=1
    if not records:
        np.savez_compressed(out,meta=np.empty((0,7)))
    else:
        meta,times,cs,a,b=map(list,zip(*records))
        np.savez_compressed(out,recency=np.array(recency),history=np.array(history),meta=np.array(meta),p=np.array(times),ns=np.array(list(map(len,cs))),cs=np.concatenate(cs),a=np.array(a,dtype='f'),b=np.array(b,dtype='f'))
    return dict(count)

def extract(folder,row,path):
    db=connect(folder,check=None)
    ctrl=sources(db,row)
    db.close()
    with h5py.File(path,'r')as f:
        return calc(f,ctrl,int(row['postid']),folder/(row['ext_id']+'.npz'))

if __name__=='__main__':
    folder=Path(sys.argv[1])
    print(extract(folder,select(folder)[0],folder/'pilot.nwb'))
