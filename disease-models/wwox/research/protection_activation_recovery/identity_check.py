"""Use categorical Wwox guides and recompute matching after omissions."""
from position import load_arms,expand,match,np,save,sys,Path,guide_meta
from gverify import verify


def run(cache,aux,out):
    gs,_,arm,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(expand(cache,'position.sha256',d))
    a['Wwox']=x[:,gs.index('Wwox')]
    meta=np.c_[cat,(a['Dcx']+a['Sox11'])>0,a['Calb1']>0]
    fields,gu,_=guide_meta(cache)
    groups={'hip':hip&exc,'ctx':ctx&exc,'pv':ctx&inh&pv,'th':th&exc}
    # Join exactly the perturbation profiles. Controls retained unchanged.
    ids,_,_,_=verify(cache,aux,arm,d,src,gu,arm==0)
    for code in ['016','017','037','038']:
        call=[j for j,(k,_) in enumerate(fields['predicted_subclass']['valCounts']) if k.startswith(code+' ')]
        groups[code]=groups['hip']&np.isin(cat[:,3],call)
    rows=[]
    for group,mask in groups.items():
        modes=[('base',mask)]
        if len(group)<3 or not group.isnumeric():
            modes+=[(tag+str(i),mask&((arm>0)|((ids==i) if tag=='only' else (ids!=i))))
                    for tag in ('only','omit') for i in range(1,5)]
        for mode,sel in modes:
            if not np.any(sel&(arm==0)):continue
            ix,w,_=match(sel,5,arm,d,meta)
            if not len(ix):continue
            u=arm[ix]
            means={}
            for g in ['Wwox','Rgs7bp','Rgs7','Gpr158','Gnb5','Adora1','Kcnj6','Hcn2']:
                y=a[g][ix]*1e6/d[ix]
                means[g]=np.array([np.average(y[u==j],weights=w[u==j]) for j in range(3)])
            for ref in ['Gnb5','Rgs7','Gpr158']:
                if min(means[ref])>0:means['Rgs7bp/'+ref]=means['Rgs7bp']/means[ref]
            for g,V in means.items():
                if sum(V[1:])==0:continue
                rows.append([group,mode,g,*np.bincount(u),round(w.sum()/3),len(set(src[ix])),len(set(lit[ix])),
                             int(a[g][ix[u==0]].sum()) if g in a else 'NA',*V,V[0]/V[1:].mean()])
    save(out/'identity_check.tsv','group mode metric guide non safe weight mice litters guide_umi guide_mean non_mean safe_mean fold',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
