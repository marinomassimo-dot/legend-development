"""Public Allen r2.1 opportunity denominators. Same CACHE as rate394.py plus OUT."""
from shared390 import *
def selected(t,hz):
    cmd=t['onset'][:,:12]*1000
    check=np.repeat(1000/hz,11);check[7]=250
    record=(t['freq'][:,0]==hz)&(abs(t['gap'][:,0]*1000-250)<=5.00001)
    ok=(abs(np.diff(cmd,axis=1)-check)<=np.where(np.arange(11)==7,5.,2.)+1e-5).all(1)&record
    strict=np.array(list(trains(t,hz,250).values()),int)
    assert ok[strict].all()
    return int(record.sum()),ok,strict
def run(q,out):
    gs=rows(q);eligible=[]
    for src,targets in gs.items():
        for a,k,t in targets:
            if k!='E'or not a['qc_pass']or a['has_electrical']or a['has_polysynapse']:continue
            u=[selected(t,h)for h in (20,100)]
            if all(x[1].any()for x in u):eligible.append((src,a,t,u))
    tab=[];counts=[];rep=[]
    sets={'first':[0],'late':[5,6,7],'ninth':[8],'follow':[9,10,11],'twelve':list(range(12))}
    for rule in ['all','common','strict']:
        for cutoff in [.1,.25,.5]:
            for label,seq in sets.items():
                buckets=defaultdict(lambda:defaultdict(list));support=np.zeros((2,14),int)
                for src,a,t,u in eligible:
                    if rule!='all'and not all(len(k[2])for k in u):continue
                    ar=[]
                    for arm,(total,ok,strict)in enumerate(u):
                        z=strict if rule=='strict'else ok
                        ns=t['ns'][z][:,seq];isone=t['one'][z][:,seq]==1
                        fit=t['fit'][z][:,seq]==1
                        y=t['mv'][z][:,seq]
                        none=ns==0;many=ns>1
                        unknown=(~np.isfinite(ns))|((ns==1)&~isone)
                        missing=isone&~fit
                        usable=isone&fit
                        assert np.all(none.astype(int)+many+unknown+missing+usable==1)
                        yes=usable&(y>=cutoff)
                        aux=usable&(t['noise'][z][:,seq]*(-1000)>=cutoff)
                        support[arm]+=[1,total,ok.sum(),len(strict),ns.size,none.sum(),many.sum(),unknown.sum(),missing.sum(),usable.sum(),yes.sum(),aux.sum(),(missing&np.isfinite(y)).sum(),(missing&~np.isfinite(y)).sum()]
                        ar.append([np.mean(yes),np.mean(yes|unknown|missing),np.mean(aux),np.mean(usable),np.mean(none),np.mean(many)])
                    buckets[a['slice_id']][src].append(ar)
                a=np.stack([np.mean([np.mean(p,0)for p in g.values()],0)for g in buckets.values()])
                low=a[:,1,0]-a[:,0,1];high=a[:,1,1]-a[:,0,0]
                z=a.mean(0)
                for j,h in enumerate([20,100]):
                    counts.append([rule,cutoff,label,h,len(a),sum(map(len,buckets.values())),*support[j]])
                tab.append([rule,cutoff,label,len(a),*z[:,:2].ravel(),np.mean(low),np.mean(high),sum(low>0),sum(high<0),*z[:,2],*z[:,3]])
                if rule=='all' and cutoff==.25:
                    rng=np.random.default_rng(395);idx=rng.integers(len(a),size=(12000,len(a)))
                    rep.append([label,len(a),*np.quantile(low[idx].mean(1),[.025,.975]),*np.quantile(high[idx].mean(1),[.025,.975])])
    dump(out/'opportunity395.tsv','scope cutoff window hz slices sources links records issued strict events zero multiple unknown rejected eligible hit background finite_rejected missing_amplitude',counts)
    dump(out/'selection395.tsv','scope cutoff window slices low20 high20 low100 high100 delta_min delta_max slices_pos slices_neg sham20 sham100 eligible20 eligible100',tab)
    dump(out/'resample395.tsv','window slices lower_p025 lower_p975 upper_p025 upper_p975',rep)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
