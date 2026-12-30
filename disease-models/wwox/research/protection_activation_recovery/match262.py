"""Paired and overlapping contrasts for Scala M1 public data. python3 match262.py TEMP OUT
From project root, after traces262.py. numpy+h5py, no subject-level export.
"""
from pathlib import Path
import sys,hashlib,json
import numpy as np
from collections import defaultdict, Counter
from traces262 import inputs
from interaction249 import dump
amps=np.arange(80,201,20)
def labelled(q):
    for code,fam,l,mouse,uid,size,md in sorted(inputs(q)):
        p=q/'derived'/(uid+'.json')
        key=('room' if code=='8' else 'warm',fam,l)
        t=json.loads(p.read_text()) if p.is_file() else {}
        yield key,mouse,uid,size,md,t

def qc(d):
    if not d:return 'unavailable'
    if any(not -105<v['pre']<-38 or v['premax']>-20 for v in d.values()):return 'baseline'
    if any(v['stepmax']>-20 or v['peak'][0]<-170 for v in d.values()):return 'pulse'
    if max(abs(v['early']-v['late'])for v in d.values())>5:return 'change'
    if any(d[str(i)]['onset']>=d[str(i)]['pre'] for i in [140,200]):return 'onset'
    if not 0<resistance(d)<1000:return 'resistance'
    return 'accepted'
def resistance(d):
    return float(np.median([(d[str(i)]['pre']-d[str(i)]['ss'])*1000/i for i in (20,40,60)]))
def getpeak(v,method):
    if method=='fixed':return v['fixed']
    return v['peak5' if method=='peak5' else 'peak'][0]
def item(d,i,method):
    v=d[str(i)]
    # For the fixed-window sensitivity, match by measured peak and read sag on a separate window definition.
    trough=v['peak'][0]
    vss=v['ss500' if method=='500' else 'ss']
    axis=-trough if method=='absolute' else v['pre']-trough
    return np.array([axis,vss-getpeak(v,method),v['pre'],float(i),v['post'][0]-v['pre'],float(v['postmax']>-20)])
def cross(d,target,method):
    data=np.stack([item(d,i,method)for i in amps])
    x=data[:,0];ii=np.where((x[:-1]<=target)&(x[1:]>target))[0]
    if len(ii)!=1 or np.any((x[:-1]>target)&(x[1:]<=target)):
        if target==x[-1] and np.all(x[:-1]<target):return data[-1]
        return None
    i=ii[0];w=(target-x[i])/(x[i+1]-x[i]);return data[i]*(1-w)+data[i+1]*w

def summary(rows,rng):
    # Rows may contain either arm from the same mouse. Each animal has equal weight within an arm.
    mice=sorted(set(a for a,k,v in rows))
    data=defaultdict(list)
    for m,k,v in rows:data[m,k].append(v)
    y=np.full((len(mice),2,len(rows[0][2])),np.nan)
    for i,m in enumerate(mice):
        for k in (0,1):
            if (m,k)in data:y[i,k]=np.mean(data[m,k],0)
    present=np.isfinite(y[:,:,0]);both=present.all(1)
    if min(present.sum(0))<2:return None
    estimates=np.nanmean(y,0);gap=estimates[1]-estimates[0]
    w=rng.multinomial(len(y),np.ones(len(y))/len(y),size=3000)
    weights=w @ present
    q=w[(weights>0).all(1)].astype(float)
    def mean(k):return (q @ np.nan_to_num(y[:,k]))/(q @ present[:,k:k+1])
    ci=np.quantile(mean(1)-mean(0),[.025,.975],axis=0)
    paired=np.mean(y[both,1]-y[both,0],0)if both.any() else gap*np.nan
    return [len(rows),len(mice),*present.sum(0),both.sum()],np.vstack([estimates,gap,ci,paired]).T

def compare(out,q):
    rng=np.random.default_rng(20261229262)
    samples=defaultdict(list);counts=defaultdict(Counter);checks=defaultdict(list)
    for key,m,uid,n,md,rec in labelled(q):
        d=rec.get('trace')
        reason=qc(d);counts[key][reason]+=1
        if d:
            checks[key].append((uid,n,rec['digest'],md))
        if reason=='accepted':samples[key].append((m,d))
    pair=[];audit=[];effect=[];support=[]
    for key,allrows in sorted(samples.items()):
        valid=checks[key]
        checksum=hashlib.sha256(''.join(f'{u} {n} {h}\n'for u,n,h,md in sorted(valid)).encode()).hexdigest()
        audit.append([*key, sum(counts[key].values()),*[counts[key][k]for k in
            ('unavailable','baseline','pulse','change','onset','resistance','accepted')],
            len(set(m for m,d in allrows)),sum(v[1]for v in valid),valid[0][3],checksum])
        for method in ('peak','500','fixed','peak5','absolute','stable'):
            cells=allrows
            if method=='stable':
                cells=[(m,d)for m,d in allrows if np.ptp([v['pre']for v in d.values()])<=3
                       and max(v['noise']for v in d.values())<=1.5]
            if len(cells)<4:continue
            R=np.array([resistance(d)for m,d in cells])
            threshold=np.median(R)
            anchor=np.median([item(d,140,method)[0]for m,d in cells])
            if method!='absolute':
                rows=[]
                for m,d in cells:
                    for high,i in enumerate((140,200)):
                        x,s,b,I,post,sp=item(d,i,method)
                        rows.append((m,high,[s,x,b,post,sp]))
                n,res=summary(rows,rng)
                for name,row in zip(('sag','excursion','baseline','post_peak','rebound_over_m20'),res):
                    pair.append([*key,method,name,len(cells),n[1],*row[:5]])
            for scale in ([.8,1,1.2] if method=='peak' else [1]):
                target=anchor*scale;rows=[]
                for j,(m,d)in enumerate(cells):
                    y=cross(d,target,method)
                    if y is None:continue
                    a=item(d,140,method)
                    rows.append((m,int(R[j]>threshold),[a[1],y[1],a[1]-y[1],a[0],y[0],a[2],y[2],R[j],y[3]]))
                sizes=Counter(k for m,k,v in rows)
                support.append([*key,method,scale,threshold,target,len(cells),sizes[0],sizes[1]])
                if not rows:continue
                answer=summary(rows,rng)
                if answer is None:continue
                n,res=answer
                for name,row in zip(('fixed_sag','matched_sag','attenuation','fixed_axis','matched_axis',
                                     'fixed_baseline','matched_baseline','resistance','matched_abs_pA'),res):
                    effect.append([*key,method,scale,name,*n,*row])
    dump(out/'quality262.tsv','temp family layer eligible unavailable baseline pulse change onset resistance accepted mice bytes metadata_SHA256 waveform_set_SHA256',audit)
    dump(out/'paired262.tsv','temp family layer method value cells mice at140 at200 diff q025 q975',pair)
    dump(out/'match262.tsv','temp family layer method scale value cells mice mouseLo mouseHi shared low high diff q025 q975 pair_only',effect)
    dump(out/'overlap262.tsv','temp family layer method scale cut_Mohm target_mV eligible low high',support)
if __name__=='__main__':
    q,out=map(Path,sys.argv[1:]);compare(out,q)
