"""Public Allen r2.1 synchronous events with recording clock. CACHE OUT as cycle 392."""
from balance392 import *
def pair(x,y,tx,ty,rule):
    t=abs(tx[:,None]-ty[None,:])/120
    costs=[t]
    if rule!='time':
        for k in (0,1,2):
            a=x[:,:,k];b=y[:,:,k]
            sc=3. if k==2 else np.maximum(.15 if k==0 else .5,np.median(abs(np.r_[a,b]),0)*.5)
            costs.extend(np.moveaxis(abs(a[:,None,:]-b[None,:,:])/sc,2,0))
    lim=np.max(costs,axis=0)
    valid=(lim<=(1 if rule in ['tight','time']else 2))&(t>0)
    cost=np.sum(costs,0)
    i,j=linear_sum_assignment(np.where(valid,cost,1+2*len(costs)*(len(x)+len(y))))
    return i[valid[i,j]],j[valid[i,j]]
def collect_rate(groups,cl,tag,hz):
    def clean(z):return z['qc_pass']and not(z['has_electrical'] or z['has_polysynapse'])
    for src,targets in groups.items():
        ee,pp=[[z for z in targets if z[1]==k and clean(z[0])]for k in ['E','PV']]
        for (aa,_,first),p in product(ee,pp if tag=='joint'else[None]):
            trials=[]
            for rate in hz:
                sets=[first]+([p[2]]if p else[])
                a=[trains(t,rate,250)for t in sets]
                keys=sorted(set.intersection(*map(set,a)))
                if not keys:break
                hit=[[k[h]for h in keys]for k in a]
                vv,tt=zip(*[get(t,i,-1000,cl)for t,i in zip(sets,hit)])
                if p:assert np.array_equal(*tt)
                u=np.stack(vv,1)
                m=np.stack([z['mv'][v,:12]for z,v in zip(sets,hit)],1)
                vv=np.stack([m[:,:,0],m[:,:,:8].sum(2),u[:,:,11],m[:,:,5:8].mean(2),m[:,:,8],u[:,:,3],m[:,:,8]-u[:,:,3],*np.moveaxis(m[:,:,9:12],2,0),u[:,:,12],u[:,:,13],np.maximum(0,m[:,:,:8]).sum(2),m[:,:,8:12].sum(2)],axis=2)
                trials.append((vv,tt[0]))
            if len(trials)==2:
                yield aa['slice_id'],src,trials
def run(q,out):
    gs=rows(q);cl=clock(q);res=[]
    rng=np.random.default_rng(394)
    for hz in [(20,100),(10,50),(20,50),(50,100)]:
        for tag in ['joint','single']:
            data=list(collect_rate(gs,cl,tag,hz))
            for rule in ['raw','time','wide','tight','positive']:
                sub=defaultdict(lambda:defaultdict(list));pairs=0;counts=np.zeros(2,int)
                for sl,src,((x,tx),(y,ty))in data:
                    if rule!='raw':
                        terms=[0,12 if rule=='positive'else 1,2]
                        i,j=pair(x[:,:,terms],y[:,:,terms],tx,ty,'tight'if rule=='positive'else rule)
                        if not len(i):continue
                        x=x[i];y=y[j]
                    pairs+=1;counts+=[len(x),len(y)]
                    sub[sl][src].append(np.stack([x.mean(0),y.mean(0)]))
                if not sub:
                    print('empty',hz,tag,rule);continue
                a=np.stack([np.mean([np.mean(p,0)for p in g.values()],0)for g in sub.values()])
                ix=rng.integers(len(a),size=(12000,len(a)))
                views=[('E',a[:,:,0])]
                if tag=='joint':views.extend([('PV',a[:,:,1]),('PV_E',a[:,:,1]-a[:,:,0])])
                for name,v in views:
                    for k,label in enumerate('first sum8 voltage late restart followers contrast p10 p11 p12 sham9 sham_follow positive8 sum4'.split()):
                        d=v[:,1,k]-v[:,0,k]
                        lo,hi=np.quantile(d[ix].mean(1),[.025,.975])
                        res.append([*hz,tag,rule,name,label,len(a),sum(map(len,sub.values())),pairs,*counts,*v[:,:,k].mean(0),d.mean(),np.median(d),sum(d>0),lo,hi])
    dump(out/'rate394.tsv','low high targets match receiver outcome slices drivers pairs trains_low trains_high mean_low mean_high change median positive lower upper',res)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
