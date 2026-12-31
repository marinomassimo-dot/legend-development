"""Public Allen r2.1 synchronous events with recording clock. CACHE OUT as cycle 391."""
from shared390 import *
from interval296 import get
from clock296 import clock
from scipy.optimize import linear_sum_assignment
def collect(q):
    gs=rows(q);cl=clock(q)
    def clean(z):return z['qc_pass']and not(z['has_electrical'] or z['has_polysynapse'])
    for src,targets in gs.items():
        ee,pp=[[z for z in targets if z[1]==tag and clean(z[0])]for tag in ['E','PV']]
        for (aa,_,first),(bb,_,second)in product(ee,pp):
            trials=[]
            for delay in [250,4000]:
                a=trains(first,50,delay);b=trains(second,50,delay)
                keys=sorted(set(a)&set(b))
                if len(keys)<2:break
                hit=[[k[h]for h in keys]for k in (a,b)]
                assert np.allclose(first['time'][hit[0],:12],second['time'][hit[1],:12])
                vv,tt=zip(*[get(t,i,-1000,cl)for t,i in zip((first,second),hit)])
                assert np.array_equal(*tt)
                trials.append((np.stack(vv,1),tt[0]))
            if len(trials)==2:
                yield aa['slice_id'],src,trials
def match(x,y,tx,ty,rule):
    t=abs(tx[:,None]-ty[None,:])/120
    costs=[t]
    if rule!='time':
        for k in (0,1,11):
            a=x[:,:,k];b=y[:,:,k]
            sc=3. if k==11 else np.maximum(.1,np.median(abs(np.r_[x[:,:,0],y[:,:,0]]),0)*.5)
            costs.extend(np.moveaxis(abs(a[:,None,:]-b[None,:,:])/sc,2,0))
    lim=np.max(costs,axis=0)
    valid=(lim<=(1 if rule in ['tight','time']else 2))&(t>0)
    cost=np.sum(costs,0)
    i,j=linear_sum_assignment(np.where(valid,cost,1+2*len(costs)*(len(x)+len(y))))
    return i[valid[i,j]],j[valid[i,j]]
def run(q,out):
    allgroups=list(collect(q))
    rows=[]
    for rule in ['raw','time','wide','tight']:
        sub=defaultdict(lambda:defaultdict(list));pairs=0;counts=np.zeros(2,int)
        for sl,src,((x,tx),(y,ty))in allgroups:
            if rule!='raw':
                i,j=match(x,y,tx,ty,rule)
                if not len(i):continue
                x=x[i];y=y[j]
            pairs+=1;counts+=[len(x),len(y)]
            sub[sl][src].append(np.stack([x.mean(0),y.mean(0)]))
        if not sub:
            print(rule,0);continue
        for scale in ['mV','pooled_first']:
            def convert(v):
                if scale=='mV':return v
                a=v[:,:,0].mean(0)
                if min(a)<=0:return np.full_like(v,np.nan)
                return v/a[None,:,None]
            a=np.stack([np.mean([np.mean(list(map(convert,p)),0)for p in g.values()],0)for g in sub.values()])
            for i,k in enumerate('first late restart followers sum restart_vs_late followers_vs_late pulse10 pulse11 pulse12 prev voltage sham_restart sham_follow'.split()):
                if i==10 or(i==11 and scale!='mV'):continue
                v=a[:,:,:,i]
                d=np.diff(v[:,1,:]-v[:,0,:],axis=1).ravel()
                lo,hi=(np.min(np.sum(d)-d)/(len(d)-1),np.max(np.sum(d)-d)/(len(d)-1))if len(d)>1 else(np.nan,np.nan)
                rows.append([rule,scale,k,len(a),sum(map(len,sub.values())),pairs,*counts,*v.mean(0).ravel(),d.mean(),sum(d>0),lo,hi])
    dump(out/'balance392.tsv','rule scale endpoint slices drivers contrasts n250 n4000 E250 PV250 E4000 PV4000 difference positive_slices omit_lo omit_hi',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
