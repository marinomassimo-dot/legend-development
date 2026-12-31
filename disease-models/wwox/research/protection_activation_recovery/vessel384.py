"""Public mouse aggregate reanalysis, Rakymzhan et al. 2025, iScience 113965.
GitHub processed data only, no execution or redistribution. Use CACHE OUT."""
import sys,hashlib,csv,urllib.request
from pathlib import Path
from scipy.io import loadmat
from scipy.optimize import linear_sum_assignment
import numpy as np
REPO='https://raw.githubusercontent.com/AdiyaRakymzhan/AR_iScience/ca88458e527833fae03654a1989cdac99a2a1f1a/'
def get(c):
    c.mkdir(exist_ok=True)
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,name=line.split()
        assert name.endswith('.mat') and '/' not in name
        f=c/name
        if not f.exists():
            with urllib.request.urlopen(REPO+name,timeout=60)as resp:data=resp.read()
            assert hashlib.sha256(data).hexdigest()==h
            f.write_bytes(data)
        assert hashlib.sha256(f.read_bytes()).hexdigest()==h
def read(c,k):
    return {i:m for i,m in loadmat(c/(k+'.mat')).items() if not i.startswith('_')}
def save(o,k,h,rows):
    with (o/(k+'384.tsv')).open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(h.split())
        for row in rows:
            assert len(row)==len(h.split()),(row,h)
            wr.writerow([round(float(x),6)if isinstance(x,(np.floating,float))else x for x in row])
def bounds(a,b):
    # Bounds across one-to-one permutations. No assumption of identity or independence.
    assert len(a)==len(b)
    m=(b[:,None]-a[None,:]<0).astype(int)
    return [int(m[linear_sum_assignment(m,maximize=j)].sum())for j in (False,True)]
def aq(v):return [v.mean(),v.std(ddof=1)]
def whisker(c,o):
    log=[]
    for f,k,hz in [('CBF_wh','CBF',100.),('dDD_wh','D',5.0756)]:
        m=read(c,f)
        for t in (1,4):
            def signals(side):
                v=m[k+str(t)+side]
                if k=='CBF':return v[2:]
                return ((v.T if t==1 else v)-1)*100
            bef,aft=map(signals,['bef','aft'])
            assert bef.shape==aft.shape and np.isfinite(bef+aft).all()
            assert len(bef)==({1:12,4:11}if k=='CBF'else {1:9,4:11})[t]
            assert min(len(np.unique(x,axis=0))for x in [bef,aft])==len(bef)
            for ref in ('file','rebase'):
                for offset in (-1,0,1):
                    clock=(np.arange(bef.shape[1])-offset)/hz-5
                    for start,end in [(-2,0),(0,2),(2,4),(0,4),(4,8),(8,16)]:
                        ix=(clock>=start)&(clock<end)
                        def val(v):return v[:,ix].mean(1)-(v[:,(clock>=-2)&(clock<0)].mean(1)if ref=='rebase'else 0)
                        a,b=val(bef),val(aft)
                        log.append([k,t,ref,offset,start,end,len(a),*aq(a),*aq(b),np.mean(b-a),int(sum(b<a)),*bounds(a,b)])
            if k=='CBF':
                idx=slice(499,700 if t==1 else 900)
                aa,bb=bef[:,idx],aft[:,idx]
                for label,a,b in [('magnitude',aa.mean(1),bb.mean(1)),('time',(aa.argmax(1)+1)/hz,(bb.argmax(1)+1)/hz)]:
                    log.append([k,t,label,0,0,(2 if t==1 else 4),len(a),*aq(a),*aq(b),np.mean(b-a),int(sum(b<a)),*bounds(a,b)])
    save(o,'whisker','signal duration reference offset_samples lo hi n before sd_before after sd_after change smaller_by_order min_smaller max_smaller',log)
def direct(c,o):
    log=[];checks=[]
    for f in ('CBF_optostim','dDD_optostim'):
        for k,r in read(c,f).items():
            flow=k=='ldf_data'
            hz=100 if flow else 5
            for duration,idx in [(1,[3,5,6]if flow else [2,3,4]),(4,[9,11,12]if flow else [6,7,8])]:
                for freq,i in zip((5,20,40),idx):
                    w,first,second=r[i-1,1:4];n=len(w)
                    assert len(first)==len(second)==n and np.isfinite(w).all()
                    t=np.arange(w.shape[1])/hz-5-duration
                    def window(a,b):return w[:,(t>=a)&(t<b)].mean(1)
                    early=window(.4,4.4);late=window(4.4,18.4)
                    # Reported times are MATLAB sample indices.
                    peak=(second[:,0]-1)/hz-5-duration
                    def centered(t0):
                        rows=[]
                        for row,tm in zip(w,t0):
                            ix=(t>=tm-2)&(t<tm+2)
                            assert t[ix].min()>=-.00001 and t[ix].max()>tm+1.6
                            rows.append(row[ix].mean())
                        return np.array(rows)
                    own=centered(peak)
                    common=centered((peak.sum()-peak)/(n-1))
                    saved=second[:,1]
                    log.append([k,duration,freq,n,len(np.unique(w,axis=0)),*aq(saved),peak.mean()+duration,own.mean(),common.mean(),early.mean(),late.mean(),window(.4,18.4).mean(),sum(early<0),sum(late>0),sum((early<0)&(late>0)),sum(early*late<0)])
                    for a,b in [(.4,4.4),(4.4,18.4),(.4,18.4)]:
                        vals=window(a,b)
                        loo=(vals.sum()-vals)/(n-1)
                        checks.append([k,duration,freq,a,b,n,*aq(vals),np.median(vals),int(sum(vals>0)),*np.quantile(loo,[0,1])])
    save(o,'opto','signal duration hz rows unique_rows peak2 sd_peak2 time_from_onset own4 other4 early late full early_negative late_positive negative_positive opposite',log)
    save(o,'fixed','signal duration hz lo hi n mean sd median positive loo_min loo_max',checks)
if __name__=='__main__':
    c,o=map(Path,sys.argv[1:]);get(c);whisker(c,o);direct(c,o)
