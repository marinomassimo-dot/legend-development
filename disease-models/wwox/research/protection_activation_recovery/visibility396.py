"""Public Allen mouse quality flags. CACHE OUT as cycle 395. No quality overrides."""
from selection395 import *
def run(q,out):
    gs=rows(q);ans=[];tim=[];audit=[]
    for rates in [(20,100),(20,50),(50,100)]:
        sub=defaultdict(lambda:defaultdict(list));trial=[[],[]]
        for src,targets in gs.items():
            for a,k,t in targets:
                if k!='E'or not a['qc_pass']or a['has_electrical']or a['has_polysynapse']:continue
                vs=[]
                for hz in rates:
                    _,ok,_=selected(t,hz)
                    ok&=(t['one'][:,8:12]==1).all(1)
                    if not ok.any():break
                    fit=t['fit'][ok,8:12]
                    dt=1000*np.diff(t['time'][ok,8:12],axis=1)
                    sig=t['mv'][ok,9:12];bg=-1e3*t['noise'][ok,9:12]
                    vs.append((np.r_[fit[:,0].mean(),fit[:,1:].mean(),(fit==1).all(1).mean(),(fit[:,0]-fit[:,1:].mean(1)).mean(),len(fit)],np.stack([fit[:,1:],dt,sig,bg],2).reshape(-1,4)))
                if len(vs)!=2:continue
                sub[a['slice_id']][src].append([v[0]for v in vs])
                for i,(v,z) in enumerate(vs):trial[i].append(z)
        a=np.stack([np.mean([np.mean(p,0)for p in g.values()],0)for g in sub.values()])
        for j,hz in enumerate(rates):
            x=np.vstack(trial[j]);f=x[:,0]
            m=a[:,j];om=(m[:,3].sum()-m[:,3])/(len(m)-1)
            links=np.stack([v[j]for g in sub.values()for p in g.values()for v in p])
            ans.append([*rates,hz,len(a),sum(map(len,sub.values())),len(links),len(x)//3,*m.mean(0)[:4],min(om),max(om),sum(links[:,1]==0),sum(links[:,1]==1),sum(links[:,0]>links[:,1])])
            for status in [0,1]:
                v=x[f==status]
                audit.append([*rates,hz,status,len(v),*(np.nanmedian(v[:,1:],0)if len(v)else[np.nan]*3)])
            dt=1000/hz
            for cut in [0.,.1,.25]:
                def sides(v):
                    lo=v[:,1]<(dt-cut);hi=v[:,1]>=(dt+cut)
                    if not lo.any()or not hi.any():return
                    return [lo.sum(),hi.sum(),v[lo,0].mean(),v[hi,0].mean()]
                v=[y for y in map(sides,trial[j])if y is not None]
                if v:
                    z=np.stack(v)
                    tim.append([*rates,hz,cut,len(v),*z[:,:2].sum(0),*z[:,2:].mean(0),np.median(z[:,3]-z[:,2])])
    dump(out/'visibility396.tsv','a b hz slices drivers links trains restart follow all4 difference omit_low omit_high no_follow all_follow restart_gt_follow',ans)
    dump(out/'timing396.tsv','a b hz margin_ms links short long pass_short pass_long median_gain',tim)
    dump(out/'flags396.tsv','a b hz accepted followers median_delta_ms median_mV median_background_mV',audit)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
