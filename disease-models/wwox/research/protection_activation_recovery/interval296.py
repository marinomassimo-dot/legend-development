"""Public Allen r2.1 mouse connections. Run interval296.py CACHE OUT with NumPy and SciPy.
For a first descriptive pass before clock296, use descriptive as the last argument.
"""
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
from scipy.optimize import linear_sum_assignment
import sys
from time287 import events
from trains281 import matrix,keep
from clock296 import clock
from interaction249 import dump
LABELS=('pvalb_E','E_pvalb','sst_E','E_sst')
TAGS='first late ninth follow total ninth_adj follow_adj pulse10 pulse11 pulse12 prev voltage ninth_sham follow_sham'.split()
def mask(t,g):
    on=t['onset'][:,:12]*1000
    opportunity=(t['freq'][:,0]==50)&(abs(t['gap'][:,0]*1000-g)<=5.00001)
    delivered=opportunity&(abs(on[:,8]-on[:,7]-g)<=5.00001)
    spiked=(t['one'][:,:12]==1).all(1)&delivered
    good=keep(t,50,g,last=12)
    for arr in (on,t['time'][:,:12]*1000):
        good&=(abs(np.diff(arr[:,8:12],axis=1)-20)<=2.00001).all(1)
    assert np.all(~good|spiked)
    return good,np.array([sum(r)for r in (opportunity,delivered,spiked,keep(t,50,g,last=9),good)])
def get(t,hit,s,cl):
    m=t['mv'][hit,:12]
    f=m[:,0];late=m[:,5:8].mean(1);n=m[:,8];r=m[:,9:12].mean(1)
    b=t['noise'][hit,:12]*s
    x=t['src'][hit,0]
    assert np.all(t['src'][hit,:12]==x[:,None])
    v=np.column_stack([f,late,n,r,n+3*r,n-late,r-late,m[:,9:12],t['prev'][hit,0],t['v'][hit,0]*1000,b[:,8],b[:,9:12].mean(1)])
    return v,np.array([cl[i]for i in x] if cl else [np.nan]*len(x))
def data(q,cl,gaps=(250,4000)):
    for a,v in events(q):
        if not a['qc_pass']or not len(v['k']):continue
        t=matrix(v)
        if t['mv'].shape[1]!=13:continue
        arr={};s=-1000 if a['sign']=='in' else 1000
        for g in gaps:
            good,flow=mask(t,g)
            arr[g]=(*get(t,good,s,cl),flow)
        yield a,arr
def match(x,y,tx,ty,mode):
    amp=max(.1,np.median(abs(np.r_[x[:,0],y[:,0]]))*.5)
    dt=ty[None,:]-tx[:,None]
    cost=[abs(dt)/120.]
    if mode!='time':
        with np.errstate(divide='ignore',invalid='ignore'):
            cost.append(abs(np.log2(x[:,10,None])-np.log2(y[None,:,10])))
        for i,k in ((11,3),(0,amp),(1,amp)):
            cost.append(abs(x[:,i,None]-y[None,:,i])/k)
    cal=2. if mode=='wide'else 1.
    lim=(np.max(cost,axis=0)<=cal)&(dt!=0)
    # A forbidden edge costs more than any collection of permitted edges.
    large=1+cal*len(cost)*(len(x)+len(y))
    i,j=linear_sum_assignment(np.where(lim,np.sum(cost,axis=0),large))
    take=lim[i,j]
    return i[take],j[take],dt[i[take],j[take]]
def report(out,rows,flow):
    u=[]
    for k,batch in sorted(rows.items()):
        sl,ex,n,p,z,ab=zip(*batch);z=np.array(z);sl=np.array(sl)
        def med(z):
            return np.median(z)if len(z)and np.isfinite(z).all()else np.nan
        q=list(map(med,z.T))
        changes=[]
        for i in (2,3,4):
            scores=[med(z[sl!=s,i])for s in np.unique(sl)]if len(set(sl))>1 else [np.nan]
            subs=[med(z[sl==s,i])for s in np.unique(sl)]
            changes.extend((int(sum(z[:,i]>0)),min(scores),max(scores),med(subs)))
        finite=np.isfinite(z[:,12:]).all(1)
        sham=z[finite,2:4]-z[finite,12:]
        u.append([*k,len(batch),len(set(ex)),len(set(sl)),sum(n),sum(p),*q,*changes,int(sum(finite)),
                  med(sham[:,0]),med(sham[:,1]),*map(med,np.array(ab).T)])
    tail=' '.join(s+'_'+p for s in ('ninth','follow','total') for p in ('positive','om_low','om_high','byslice'))
    dump(out/'interval296.tsv','stratum path design connections experiments slices min_trains long_later '+' '.join(TAGS)+' '+tail+
         ' sham_n ninth_minus_sham follow_minus_sham abs_first abs_late abs_time abs_voltage abs_logprev',u)
    dump(out/'coverage296.tsv','stratum path gap attempted delivered single_timed fit9 fit12 clock12 previous12 two three',
         [[*k,*v]for k,v in sorted(flow.items())])
def mean(v):
    return np.mean(v,axis=0)
def main(q,out,desc):
    cl=None if desc else clock(q)
    mainrows=defaultdict(list);flow=defaultdict(lambda:np.zeros(9,int))
    for a,by in data(q,cl):
        (x,tx,fx),(y,ty,fy)=by.values()
        for cat in (['main','all']if a['main']else ['all']):
            path=(cat,a['label'])
            for g,(v,t,f)in by.items():
                flow[(*path,g)]+=np.r_[f,np.isfinite(t).sum(),np.sum(np.isfinite(v[:,10])&(v[:,10]>0)),len(v)>=2,len(v)>=3]
            def add(name,n,p,delta,bal):
                mainrows[(*path,name)].append((a['slice_id'],a['experiment_id'],n,p,delta,bal))
            if min(len(x),len(y))>=3:
                delta=mean(y)-mean(x)
                add('unmatched',min(len(x),len(y)),0,delta,[*abs(delta[:2]),np.nan,abs(delta[11]),np.nan])
            if desc or min(len(x),len(y))<2:continue
            for typ in ('strict','wide','time'):
                i,j,dt=match(x,y,tx,ty,typ)
                if len(i)<2:continue
                dif=y[j]-x[i]
                for label,b in [('pooled',dt!=0),('later',dt>0),('earlier',dt<0),('both',dt!=0)]:
                    if not b.any():continue
                    if label=='both':
                        if not ((dt>0).any()and(dt<0).any()):continue
                        delta=(mean(dif[dt>0])+mean(dif[dt<0]))/2
                    else:delta=mean(dif[b])
                    with np.errstate(invalid='ignore',divide='ignore'):
                        ab=[*mean(abs(dif[b,:2])),mean(abs(dt[b])),mean(abs(dif[b,11])),mean(abs(np.log2(y[j[b],10]/x[i[b],10])))]
                    add(typ+'_'+label,b.sum(),sum(dt[b]>0),delta,ab)
    report(out,mainrows,flow)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),len(sys.argv)>3 and sys.argv[3]=='descriptive')
