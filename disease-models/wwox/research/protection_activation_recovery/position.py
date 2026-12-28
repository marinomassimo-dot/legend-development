"""Descriptive public guide-screen marker comparisons. No cell-level tests."""
from supply import load_arms,expand,match,np,save,sys,Path,guide_meta

def run(cache,out):
    gs,_,arm,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(expand(cache,'position.sha256',d))
    a['Wwox']=x[:,gs.index('Wwox')]
    age=np.c_[(a['Dcx']+a['Sox11'])>0,a['Calb1']>0]
    gu=guide_meta(cache)[1]  # guide UMI count, not guide identity
    rows=[]
    for group,mask in [('hip',hip&exc),('ctx',ctx&exc),('pv',ctx&inh&pv),('th',th&exc)]:
        for mode,meta in [('base',cat),('state',np.c_[cat,age])]:
            ix,w,_=match(mask,5,arm,d,meta)
            if not len(ix):continue
            u=arm[ix]
            prefix=[group,mode,*np.bincount(u),round(w.sum()/3),len(set(src[ix])),len(set(lit[ix]))]
            y=np.stack([a[g][ix]*1e6/d[ix] for g in a],1)
            def stats(q):
                v=np.stack([np.average(y[q&(u==j)],axis=0,weights=w[q&(u==j)]) for j in range(3)])
                r=dict(zip(a,v.T))
                for g in ['Rgs7','Gnb5','Gpr158']:
                    if min(r[g])>0:r['Rgs7bp/'+g]=r['Rgs7bp']/r[g]
                return r
            z=stats(u>=0)
            for g,V in z.items():
                def fold(v):
                    if v is None or sum(v[1:])==0:return None
                    return v[0]/v[1:].mean()
                def bounds(opts):
                    valid=[f for q in opts if all(np.any(q&(u==j)) for j in range(3))
                           if (f:=fold(stats(q).get(g))) is not None]
                    return [min(valid),max(valid)] if valid else ['NA','NA']
                if fold(V) is None:continue
                raw=sum(a[g][ix[u==0]]) if g in a else 'NA'
                rows.append(prefix+[g,raw,*V,fold(V),*bounds([lit[ix]!=k for k in set(lit[ix])]),
                                    *bounds([(u!=0)|(gu[ix]!=k) for k in set(gu[ix[u==0]])])])
    save(out/'position.tsv','group mode guide non safe weight mice litters metric guide_umi guide_mean non_mean safe_mean fold litter_low litter_high guide_umi_low guide_umi_high',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
