"""Common resting demand. No additional inference from repeated designs."""
from resting import *
from scipy.special import expit
from scipy.stats import rankdata
def get(z,k):return z[...,cols.index(k)]
def load_design(t,blocks):
    ref=[];sel=[];params=[];checks=0
    for s in range(blocks):
        v=np.load(t/('rest_'+str(s)+'.npz'))
        base=np.load(t/('dyn0_'+str(s)+'.npz'))
        checks+=int(v['nzero'])
        assert list(v['cols'])==cols and (base['params'][:512]==v['params']).all()
        ref.append(base['z'][:512]);sel.append(v['z']);params.append(v['params'])
    r,n,p=np.concatenate(ref),np.concatenate(sel),np.concatenate(params)
    ex=np.isfinite(n).all(axis=-1)
    assert np.all(ex|np.isnan(n).all(axis=-1))
    q=np.zeros_like(ex)
    q[ex]=usable(n[ex])
    print('attempts',ex.size,'roots',ex.sum(),'usable',q.sum(),'zero checks',checks,'max balance',np.nanmax(value(n,'balance')))
    return r,n,p,ex,q
def logit(X,y,test):
    mu=X.mean(0);sd=X.std(0)
    def clean(x):return np.c_[np.ones(len(x)),(x-mu)/np.maximum(.01,sd)]
    x=clean(X);t=clean(test)
    b=np.zeros(x.shape[1])
    ridge=np.eye(len(b))*2.;ridge[0,0]=0
    for _ in range(50):
        p=expit(x@b)
        g=x.T@(p-y)+ridge@b
        if max(abs(g))<1e-7:break
        d=np.linalg.solve((x.T*(p*(1-p)))@x+ridge,g)
        b-=d/max(1.,np.max(abs(x@d))/5)
    assert max(abs(g))<1e-6
    return expit(t@b)
def score(X,y,block):
    a=[]
    for s in range(max(block)+1):
        ids=block==s
        est=logit(X[~ids],y[~ids],X[ids]) if X.shape[1] else np.full(ids.sum(),y[~ids].mean())
        target=y[ids];a.append((est,target,s))
    a.append((np.concatenate([v[0] for v in a]),np.concatenate([v[1] for v in a]),'pooled'))
    for p,r,s in a:
        n=len(r);k=int(r.sum())
        auc=(rankdata(p)[r].sum()-k*(k+1)/2)/(k*(n-k)) if 0<k<n else np.nan
        yield [s,n,k,np.mean((r-p)**2),auc]
def main(t,nblock=8):
    r,n,p,ex,q=load_design(t,nblock)
    diagnostics=[];perf=[];equil=[];inc=[];trap=[]
    for mi,mode in enumerate(('Na','K')):
        Xs=[];ys=[];parts=[]
        for il,lesion in enumerate(('surface','mixed')):
            group=n[:,mi,il]
            x,u,w,a=group.transpose(1,0,2)
            v=r[:,mi,1+2*il];c=r[:,mi,0,0]
            viable=ex[:,mi,il,0]
            keep=q[:,mi,il,0]&usable(c)&usable(v[:,0])
            eq=[get(x,'NaRest')-p[:,0],get(x,'KRest')-3,get(x,'ARest')/p[:,1],get(x,'PRest')/(p[:,10]*p[:,1]),get(x,'basal_J')/(get(x,'basal_J')-get(x,'basal_extra'))]
            equil.append([mode,lesion,len(x),sum(viable),sum(keep),*[val for k in eq for val in np.quantile(k[viable],[.1,.5,.9])]])
            keep&=(value(c,'n10')>=.1)&(value(c,'k10')>=.1)
            for tag,z,g,h,l in [('compensated',v[:,0],'n10','k10','nadir'),('shared',x,'n10','k10','nadir'),('own',x,'relative_n','relative_k','relative_nadir')]:
                worse=(get(z,g)>1.1*value(c,'n10'))&(get(z,h)>1.1*value(c,'k10'))
                green=get(z,l)>value(c,'nadir')+.001
                trap.append([mode,lesion,tag,sum(keep),sum(keep&worse),sum(keep&green),sum(keep&worse&green),med(get(z,l)-value(c,'nadir'),keep)])
            # Fix comparator membership across all three definitions, including the minimum AUC.
            eligible=q[:,mi,il].all(1)&usable(v).all(1)
            for key,sel in [('n10',v),('k10',v),('n10',group),('k10',group),('relative_n',group),('relative_k',group)]:
                eligible&=(get(sel,key)[:,:3]>=.1).all(axis=1)
            for tag,z,g,h,l in [('compensated',v,'n10','k10','nadir'),('shared',group,'n10','k10','nadir'),('own',group,'relative_n','relative_k','relative_nadir')]:
                results=[]
                for A in [(0,1),(0,2),(0,3),(1,3),(2,3)]:
                    a0,y=z[:,A[0]],z[:,A[1]]
                    dn=1-fold(get(y,g),get(a0,g))
                    dk=1-fold(get(y,h),get(a0,h))
                    hit=(np.minimum(dn,dk)>=.10)&(get(y,l)>=get(a0,l)-1e-5)
                    results.append((dn,dk,hit))
                    perf.append([mode,lesion,tag,arms[A[0]],arms[A[1]],sum(eligible),sum(eligible&hit),med(dn,eligible),med(dk,eligible)])
                gain=np.minimum.reduce([res[k] for res in results[-2:] for k in (0,1)])
                inc.append([mode,lesion,tag,sum(eligible),sum(eligible&results[-1][-1]&results[-2][-1]),*np.quantile(gain[eligible],[.1,.5,.9]),sum(eligible&(gain<-.01))])
            # Forecast profiles under common basal load. Reference denotes the unimpaired simulation.
            valid,hit=predicate(x,a)
            incset=valid&q[:,mi,il].all(1)&usable(c)
            z=x[incset];b=c[incset];par=p[incset]
            feat=np.column_stack([np.log(get(z,'NaRest')/par[:,0]),np.log(get(z,'KRest')/3),np.log(get(z,'ARest')/par[:,1]),np.log(get(z,'PRest')/(par[:,10]*par[:,1])),
                                  np.log(get(z,'min_ATP_first')/(par[:,1]*value(b,'first_min'))),
                                  np.log((get(z,'n10')+.01)/(value(b,'n10')+.01)),np.log((get(z,'k10')+.01)/(value(b,'k10')+.01)),
                                  np.log(get(z,'nadir')/value(b,'nadir')),np.log(1-par[:,5]+par[:,5]*par[:,7])])
            Xs.append(feat);ys.append(hit[incset]);parts.append(np.flatnonzero(incset)//512)
        X,y,block=map(np.concatenate,(Xs,ys,parts))
        if nblock>=2:
            for tag,index in [('prevalence',[]),('rest',range(4)),('plus_first',range(5)),('plus_late',range(8)),('plus_capacity',range(9)),('capacity_alone',[8]),('late_ions',[5,6]),('late_ATP',[7]),('first_ATP',[4]),('late_only',[5,6,7])]:
                for vals in score(X[:,list(index)],y,block):diagnostics.append([mode,tag,*vals])
    dest=P if nblock==8 else t
    save(dest,'equilibria','demand lesion n root_supported common_eligible '+' '.join(key+'_'+q for key in ['Na_change','K_change','ATP_fold','PCr_fold','J_fold'] for q in ['p10','median','p90']),equil)
    save(dest,'rest_effects','demand lesion reference comparator action n pass median_Na_drop median_K_drop',perf)
    save(dest,'rest_increment','demand lesion reference n pass_both p10_gain median_gain p90_gain worse1',inc)
    save(dest,'rest_trap','demand lesion reference n worse_ions ATP_up trap median_ATP_change',trap)
    save(dest,'predictors','demand measurements block n pass Brier AUC',diagnostics)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 8)
