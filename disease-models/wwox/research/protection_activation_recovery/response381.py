"""Public Allen mouse subset as in inhibitory_window_20261231, N33.
Call with syn directory, output directory. No raw trace redistribution."""
from pathlib import Path
import sys,collections,numpy as np,csv
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'inhibitory_window_20261231'))
from voltage import read
from contrast import match
def windows(folder):
    events=[]
    for v,x,y in read(folder,1,100):
        if v['gap'] not in (125,250,500):continue
        assert abs(v['gap_ms']-v['gap'])<4
        if v['gap']==125:
            s=y;offset=100
        else:
            s=x;offset=365
        def win(lo,hi):
            return np.mean(s[(offset+lo)*5:(offset+hi)*5],dtype=float)
        base=win(-15,-2)
        v['wave']=base-np.array([win(*t) for t in [(4,16),(4,10),(10,16),(-32,-20)]])
        if v['gap']==125:assert np.isclose(v['wave'][0],v['relative'])
        if np.isfinite(v['wave']).all():events.append(v)
    return events
def sets(events,rule):
    bins=collections.defaultdict(list)
    for i,sw,a,b in match(events,'main','relative'):
        ids=tuple(sorted(t['driver']for t in b)) if rule=='fixed'else ()
        pair=lambda v:np.r_[v['late'],v['wave']]
        x=pair(a);y=np.mean([pair(t)for t in b],0)
        bins[i,ids,int(a['gap'])].append([x-y,x,y])
    allsets={}
    for i,k,gap in bins:
        if gap!=125:continue
        v=[np.array(bins.get((i,k,g),[])) for g in (125,250,500)]
        if min(map(len,v))>=4:allsets[i,k]=v
    return allsets
def parts(x,arm,group):
    x=x[:,arm,:]
    if group=='all':return x[:,1:]
    k=len(x)//2
    ix=np.argsort(x[:,0],kind='stable')
    return x[ix[-k:]if group=='high' else ix[:k],1:]
def run(folder,out):
    events=windows(folder)
    ans=[];contrast=[]
    for rule in ['all','fixed']:
        a=sets(events,rule)
        assert len(a)==len({i for i,k in a})==(24 if rule=='all' else 17)
        for arm,name in enumerate(['subtract','connected','other']):
            for ti,th in enumerate([None,.1,.25,.5]):
                m=[]
                for group in ['all','high','low']:
                    vals=[[parts(x,arm,group)for x in r]for r in a.values()]
                    measure=lambda q:q if not ti else (q>=th).astype(float)
                    y=np.array([[measure(q).mean(0) for q in vv]for vv in vals])
                    count=sum(np.array([len(q)for q in vv])for vv in vals)
                    npos=sum(np.stack([measure(q).sum(0) for q in vv])for vv in vals)
                    m.append(y)
                    for w,label in enumerate(['4-16','4-10','10-16','pre']):
                        z=y[:,:,w]
                        d=z[:,[0]]-z[:,1:]
                        ans.append([rule,name,th or 'mV',group,label,len(a),*count,*npos[:,w],*z.mean(0),*d.mean(0),*np.median(d,axis=0),sum((d>0).all(1))])
                y=m[1]-m[2]
                for w,label in enumerate(['4-16','4-10','10-16','pre']):
                    z=y[:,:,w]
                    d=z[:,[0]]-z[:,1:]
                    contrast.append([rule,name,th or 'mV',label,len(a),*z.mean(0),*d.mean(0),*np.median(d,axis=0),sum((d>0).all(1)),sum((d<0).all(1)),sum((d>0).all(1)&(z[:,0]<0)),sum((d>0).all(1)&(z[:,0]>0))])
    for key,head,rows in [('response','subset window experiments n125 n250 n500 sum125 sum250 sum500 real empty250 empty500 net250 net500 med250 med500 both_positive',ans),('difference','window experiments real empty250 empty500 net250 net500 med250 med500 both_positive both_negative improved_despite_real_loss improved_with_real_gain',contrast)]:
        with (out/(key+'381.tsv')).open('w')as f:
            wr=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
            hdr=('drivers metric threshold '+head).split()
            wr(hdr)
            for row in rows:
                assert len(row)==len(hdr)
                wr([round(x,6)if type(x)==np.float64 else x for x in row])
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
