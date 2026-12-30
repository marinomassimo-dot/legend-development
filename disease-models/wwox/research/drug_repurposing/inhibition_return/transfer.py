"""Re-use a single frozen release, pre-specified additional conditions.
Call with medium.sqlite, external.npz. No linked patient or donor information."""
import csv,hashlib,sys
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
from synphys import connect,folds,DELAYS,write
from gaps import panels
import synphys,trials


def harvest(path,out):
    with open(path,'rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()=='dbf19786f9e0d0d73c26351dc29d69ef8c10a2e67e32e19ac73034a5624d48c5'
    c=connect(path); animal={};samples=[];info=[]
    overlap=set()
    original=synphys.QUERY
    coverage=[]
    for group in ('coarse','patch'):
        if group=='patch':
            synphys.QUERY=original.replace('mouse V1 coarse matrix','patch-seq').replace('Standard K-Gluc','PatchSeq')
        rows=[(aid,ok,r) for kind,aid,ok,r in folds(c) if kind=='PV-ex']
        if group=='coarse':overlap={aid for aid,_,_ in rows}
        missing=[(aid,ok,r) for aid,ok,r in rows if group=='patch' and aid in overlap]
        eligible=[(aid,r) for aid,ok,r in rows if ok and (group=='coarse' or aid not in overlap)]
        coverage.append([group,len(rows),sum(ok for aid,ok,r in rows),len(missing),len(eligible),len(set(k for k,_ in eligible))])
        for aid,r in eligible:
            pid,pre,post,_,age,_,_,_,_,pol,_,scale,details,expt,sl,pl,ql=r
            recs={}
            query=trials.SQL.replace('mp.induction_frequency=50','mp.induction_frequency in (10,20,50,100,150,200)').replace('pc.qc_pass\nFROM','pc.qc_pass, mp.induction_frequency\nFROM')
            for rec,pulse,amp,delay,spikes,noise,stim,*extra in c.execute(query.format(pol),(pid,)):
                if delay is None:continue
                rate=int(extra.pop())
                t=min(DELAYS,key=lambda v:abs(delay*1000-v))
                if abs(delay*1000-t)>5.00001 or not 1<=pulse<=12:continue
                a=recs.setdefault((rec,t,delay,rate),np.full((12,16),np.nan))
                assert np.isnan(a[pulse-1,0])
                a[pulse-1]=[amp,spikes,noise,stim,*extra]
            for (rec,t,delay,rate),a in recs.items():
                samples.append(a)
                info.append([pid,pre,post,animal.setdefault(aid,len(animal)),age,expt,sl,group,scale,rec,t,pl,ql,delay,rate])
    synphys.QUERY=original
    np.savez_compressed(out,samples=np.asarray(samples),info=np.array(info,dtype=str))
    write('transfer_sample','family pairs qc shared_pairs eligible prefixes',coverage)


def read(path):
    d=np.load(path);x=d['samples'];i=d['info'];g=panels(x,i)
    complete=np.isfinite(x[:,:,0]).all(axis=1)&(x[:,:,1]==1).all(axis=1)
    direct=complete&(x[:,:,12]==1).all(1)&np.isfinite(g['peak']).all(1)&np.isfinite(g['slope']).all(1)
    stable=direct&(abs(g['slope'][:,8]/g['slope'][:,0]-1)<=.05)&(abs(g['peak'][:,8]-g['peak'][:,0])<=2)
    return x,i,g,complete,direct,stable


def study(path):
    x,i,g,complete,direct,stable=read(path)
    p=i[:,0].astype(int);t=i[:,10].astype(int);f=i[:,14].astype(int)
    cov=[];results=[]
    for family in ('coarse','patch'):
        for rate in sorted(set(f)):
            for gap in (125,250,500,1000,2000,4000):
                k=(i[:,7]==family)&(f==rate)&(t==gap)
                if not k.any():continue
                enough=[pid for pid,n in Counter(p[k&stable]).items() if n>=3]
                prefixes=np.unique(i[np.isin(p,enough),3])
                cov.append([family,rate,gap,int(k.sum()),int((k&complete).sum()),int((k&direct).sum()),
                            int((k&stable).sum()),len(enough),len(prefixes)])
        for frequencies in [(50,),(20,50),(50,100)]:
            for filt,selected in [('stable',stable),('complete',complete),('direct',direct)]:
                data=defaultdict(list)
                sel=(i[:,7]==family)&(t==250)&selected
                for pid in np.unique(p[sel]):
                    idx=[np.where(sel&(p==pid)&(f==u))[0] for u in frequencies]
                    if min(map(len,idx))<3:continue
                    data[i[idx[0][0],3]].append(idx)
                for tag,a in [('response',g['response']),('alternative',g['fit']),
                              ('noise',g['noise']),('corrected',g['response']-g['noise'])]:
                    prefixes=[];pairs=0;n=np.zeros(len(frequencies),int)
                    for items in data.values():
                        mean=[]
                        for idx in items:
                            y=np.stack([a[z].mean(0) for z in idx])
                            if not np.isfinite(y).all():continue
                            mean.append(y);pairs+=1;n+=list(map(len,idx))
                        if mean:prefixes.append(np.mean(mean,0))
                    if not prefixes:continue
                    r=np.array(prefixes)
                    first=r[:,:,8]-r[:,:,0]
                    later=(r[:,:,9:]-r[:,:,1:4]).mean(2)
                    row=[family,'-'.join(map(str,frequencies)),filt,tag,len(r),pairs,int(n[0]),int(n[-1])]
                    for z in [first,later,first-later]:
                        a=z[:,-1]-z[:,0] if z.shape[1]>1 else z[:,0]
                        loo=(a.sum()-a)/(len(a)-1) if len(a)>1 else [float('nan')]
                        row.extend([float(a.mean()),float(np.median(a)),int((a<0).sum()),*map(float,[min(loo),max(loo)])])
                    results.append(row)
    write('transfer_coverage','family hz delay_ms partly_observed complete direct stable pairs_3 prefixes_3',cov)
    write('transfer_contrasts','family hz filter metric prefixes pairs n_low n_high '+' '.join(k+'_'+q for k in ('first','later','interaction') for q in ('mean','median','negative','omit_min','omit_max')),results)


if __name__=='__main__':
    if len(sys.argv)==3:harvest(*sys.argv[1:])
    study(sys.argv[-1])
