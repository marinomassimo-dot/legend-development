"""Descriptive decay challenge, not a GABA concentration model or an independent fit."""
from contrast import *
from choose import connect,select
def ratio(t,window):
    def f(a,b):
        return np.exp(-a/t)*(-np.expm1(-(b-a)/t))*t/(b-a)
    return f(*window)/f(4,16)

def history(rows,folder,begin,end):
    selected=select(folder)
    for i in range(begin,end+1):
        vv=[v for v in rows if v['idx']==i]
        if not vv:continue
        with np.load(folder/(selected[i]['ext_id']+'.npz'))as f:
            if 'history' not in f:continue
            for v,(t,o,on),meta in zip(vv,f['history'],f['meta'],strict=True):
                assert tuple(meta[:3])==(v['sweep'],v['driver'],v['arm'])
                v.update(own=t,other=o,onset=on)

def null(rows,folder,begin,end):
    db=connect(folder)
    sel=select(folder)
    tau={}
    for i in range(begin,end+1):
        x=db.execute('select psp_decay_tau from synapse where pair_id=?',[sel[i]['pair_id']]).fetchone()[0]
        if x and x>0:tau[i]=x*1e3
    db.close()
    arr=[];dist=[]
    for rule in ['main','stable','prior','pv','all']:
        for window,tm in [('mid',(20,60)),('late',(60,110)),('far',(160,220))]:
            subs=defaultdict(list)
            for i,s,a,b in match(rows,rule,window):
                if i not in tau:continue
                delta=lambda k:a[k]-np.mean([v[k]for v in b])
                subs[i].append([delta('last'),delta(window)])
            if not subs:continue
            T=np.array([tau[i]for i in subs])
            last,now=np.array([np.mean(v,axis=0)for v in subs.values()]).T
            dist.append([rule,window,len(T),sum(T>100),sum(T>=490),*np.round(np.percentile(T,[10,25,50,75,90]),5)])
            for label,t,mask in [('half',T*.5,T>0),('original',T,T>0),('double',T*2,T>0),('bounded',T,(T<=100)&(T>=5)),('fixed20',T*0+20,T>0),('fixed50',T*0+50,T>0)]:
                if not mask.sum():continue
                expected=last*ratio(t,tm)
                for k,x in [('observed',now),('predicted',expected),('residual',now-expected)]:
                    arr.append([rule,window,label,k,mask.sum(),*stats(x[mask])])
    return arr,dist

def order(rows):
    results=[]
    for rule in ['main','stable']:
        for key in ['shift','first','last','late','far','offset','absolute','relative']:
            pool=defaultdict(lambda:defaultdict(list))
            for i,s,a,b in match(rows,rule,key):
                if 'own' not in a:continue
                for cut in ['both_clear','connected_recent','other_recent','both_recent','connected_first','other_first','close_voltage','self_between']:
                    def choose(v):
                        x,y=a['own']<500,v['own']<500
                        u,w=a['onset'],v['onset']
                        return dict(both_clear=not x and not y,connected_recent=x and not y,other_recent=y and not x,both_recent=x and y,connected_first=u<w,other_first=u>w,close_voltage=abs(a['ref']-v['ref'])<1,self_between=(u>w and a['own']<(u-w)*1000)or(u<w and v['own']<(w-u)*1000))[cut]
                    controls=[v[key] for v in b if choose(v)]
                    if controls:pool[cut][i].append(a[key]-np.mean(controls))
            for lab,arr in pool.items():
                results.append([rule,key,lab,sum(map(len,arr.values())),len(arr),*stats([np.mean(u)for u in arr.values()])])
    return results

if __name__=='__main__':
    folder,out=map(Path,sys.argv[1:3])
    start,end=map(int,sys.argv[3:5]);tag=sys.argv[5]
    rows=dataset(folder,start,end)
    arr,dist=null(rows,folder,start,end)
    save(out/(tag+'_decay.tsv'),'rule window model estimate experiments positive q25 median q75 mean leave_low leave_high',arr)
    save(out/(tag+'_tau.tsv'),'rule window experiments gt100 ge490 p10 p25 p50 p75 p90',dist)
    history(rows,folder,start,end)
    q=order(rows)
    if q:save(out/(tag+'_order.tsv'),'rule window filter sweeps experiments positive q25 median q75 mean leave_low leave_high',q)
