"""Only spontaneous spike times and anonymous recording groups.
Itatani & Zavaglia. DOI 10.5281/zenodo.22755004. CC BY 4.0.
Reanalysis from the MAT files. No third-party scripts executed.
python3 neuro210.py CACHE OUTPUT. h5py 3.12.1 and NumPy.
"""
from pathlib import Path
import numpy as np
from itertools import combinations
from collections import Counter
import h5py, io, zipfile, hashlib, sys, csv
def write_table(out,names,rows):
    with open(out,'w')as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(names.split())
        for row in rows:
            assert len(row)==len(names.split())
            w.writerow(row)
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def load(d):
    lines=Path(__file__).with_name('210.sha256').read_text().splitlines()
    sha,name=lines[1].split()
    content=(d/name).read_bytes()
    assert hashlib.sha256(content).hexdigest()==sha
    with zipfile.ZipFile(io.BytesIO(content))as z:
        for i,k in enumerate(sorted(z.namelist())):
            with h5py.File(io.BytesIO(z.read(k)),'r')as f:
                m=f['metadata']
                item=lambda s:int(m[s][0,0])
                t=item('recording_duration')
                assert item('sweep_duration')*item('n_blocks')*item('sweeps_per_block')==t
                v=[]
                for ref in f['spike_times'][:,0]:
                    a=f[ref]
                    x=np.zeros(0) if a.attrs.get('MATLAB_empty',0)else a[()].ravel()
                    assert np.all(np.diff(x)>=0)and np.all((x>=0)&(x<=t))
                    v.append(x.astype(float))
                assert len(v)==8
                yield i,item('fs_id'),t,v
def part(v,a,b):return [x[(x>=a)&(x<b)]-a for x in v]
def tile(x,w,T):
    # union of +/- w intervals, accounting for both edges
    return (np.minimum(2*w,np.diff(x)).sum()+min(x[0],w)+min(T-x[-1],w))/T
def near(x,y):
    # nearest absolute distance from each x event to any event in y
    k=y.searchsorted(x)
    return np.minimum(abs(x-y[np.maximum(k-1,0)]),abs(x-y[np.minimum(k,len(y)-1)]))
def score(p,t):
    assert -1e-10<=t<=1+1e-10
    return (p-t)/(1-p*t)if p*t<1-1e-12 else 1.
def stats(v,T,ws,indices=None):
    if indices is None:indices=[i for i,x in enumerate(v)if len(x)]
    ta={i:[tile(v[i],w,T)for w in ws]for i in indices}
    out={}
    for i,j in combinations(indices,2):
        a,b=v[i],v[j]
        dx,dy=near(a,b),near(b,a)
        p=np.array([(dx<=w).mean()for w in ws]);q=np.array([(dy<=w).mean()for w in ws])
        st=[.5*(score(u,h)+score(r,t))for u,r,t,h in zip(p,q,ta[i],ta[j])]
        out[i,j]=np.column_stack([st,(p+q)/2])
    return out
def eligibility(v,N):return {j for j,x in enumerate(v)if len(x)>=N}
def mid(x,S):
    a=[t for (i,j),t in x.items()if i in S and j in S]
    return np.median(a,axis=0)
def rank(x):
    return np.array([sum(x<a)+.5*sum(x==a) for a in x])
def rho(x,y):
    if min(len(x),len(y))<3 or len(set(x))<2 or len(set(y))<2:return np.nan
    return np.corrcoef(rank(x),rank(y))[0,1]
def run(d,out):
    inputs=list(load(d))
    rng=np.random.default_rng(20261229)
    ws=[.002,.005,.010,.020,.050]
    metrics=[];filt=[];inventory=[];contrasts=[]
    for i,src,T,whole in inputs:
        nt=sum(map(len,whole));ac=len(eligibility(whole,10))
        inventory.append([i,src,T,nt,ac,int(nt>=500 and ac>=7),max(x[-1]for x in whole if len(x))])
        for W in [600,200]:
            if T<W:continue
            v=part(whole,0,W)
            ta=part(v,0,W/2);tb=part(v,W/2,W)
            n=sum(map(len,v));first=sum(map(len,ta));second=sum(map(len,tb))
            ac=len(eligibility(v,10));ok=int(ac>=7 and n>=500)
            a=stats(v,W,ws);b=stats(ta,W/2,ws);c=stats(tb,W/2,ws)
            sr=[stats([np.sort((x+rng.uniform(1,W-1))%W)for x in v],W,ws)for h in range(19)]
            for hz in [.01,.1,.5]:
                ids=eligibility(v,W*hz)
                active=eligibility(ta,W/2*hz)&eligibility(tb,W/2*hz)
                filt.append([i,src,W,hz,n,ac,ok,len(ids),len(active)])
                if len(ids)<2:continue
                origin=mid(a,ids);fake=np.median([mid(t,ids)for t in sr],axis=0)
                for k,window in enumerate(ws):
                    metrics.append([i,src,W,hz,round(window*1000),ok,len(ids),n/W,*origin[k],*fake[k]])
                if len(active)<2:continue
                m=mid(b,active);l=mid(c,active)
                f=sum(len(ta[j])for j in active);s=sum(len(tb[j])for j in active)
                for k,window in enumerate(ws):
                    contrasts.append([i,src,W,hz,round(window*1000),ok,len(active),first,second,f,s,m[k,0],l[k,0],m[k,1],l[k,1]])
    save(out,'inventory','record source seconds spikes active eligible last_s',inventory)
    save(out,'eligibility','record source seconds hz spikes active eligible chans common',filt)
    save(out,'spontaneous','record source seconds hz ms eligible chans rate sttc raw shifted_sttc shifted_raw',metrics)
    save(out,'halves','record source seconds hz ms eligible chans early late early_common late_common sttc_A sttc_B raw_A raw_B',contrasts)
    summary=[]
    for W in [600,200]:
        for hz in [.01,.1,.5]:
            for ms in [2,5,10,20,50]:
                for strict in [0,1]:
                    pick=lambda u:np.array([r for r in u if r[2:5]==[W,hz,ms]and r[5]>=strict])
                    x=pick(metrics);z=pick(contrasts)
                    for common in [0,1]:
                        change=z[:,8+2*common]-z[:,7+2*common]
                        diff=np.sign(change)*(z[:,12]-z[:,11])
                        raw=np.sign(change)*(z[:,14]-z[:,13])
                        sh=x[:,8]-x[:,10]
                        ag=np.array([np.median(diff[z[:,1]==s])for s in np.unique(z[:,1])])
                        summary.append([W,hz,ms,strict,common,len(x),rho(x[:,7],x[:,8]),rho(x[:,7],x[:,9]),np.median(x[:,8]),np.median(x[:,10]),sum(sh>0),len(z),sum(diff<0),sum(diff==0),sum(diff>0),np.median(diff),sum(raw<0),np.median(raw),len(ag),sum(ag<0),np.median(ag),rho(change,z[:,12]-z[:,11])])
    save(out,'coordination','seconds hz ms strict common records rho_sttc rho_raw med_sttc med_shift above_shift paired negative tie positive median_delta negative_raw median_raw sources neg_sources med_source rho_change',summary)
def test():
    a=np.array([.001,.005,.5,.995])
    assert abs(tile(a,.01,1)-.05)<1e-12
    x=stats([a,a],1,[.01])
    assert np.allclose(x[0,1],[1,1])
    assert abs(stats([np.array([.2]),np.array([.5])],1,[.01])[0,1][0,0]+.02)<1e-12
if __name__=='__main__':
    test()
    run(Path(sys.argv[1]),Path(sys.argv[2]))
