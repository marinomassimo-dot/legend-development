"""Cross-class Wwox-guide association in the same cortical source animals."""
from position import load_arms,expand,match,np,save,sys,Path

def run(cache,out):
    gs,_,arm,d,x,src,lit,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(expand(cache,'redoxpanel.sha256',d))
    a['Wwox']=x[:,gs.index('Wwox')]
    indicators=dict(expand(cache,'position.sha256',d))
    meta=np.c_[cat,(indicators['Dcx']+indicators['Sox11'])>0,indicators['Calb1']>0]
    names=['Gpx1','Nnt','Wwox','Gclm','Gss','Gsr','Pgd','Mpc1','Ckmt1']
    rows=[]
    rng=np.random.default_rng(149)
    for mode,c in [('state',meta),('base',cat)]:
        tables=[]
        for mask in [ctx&inh&pv,ctx&exc]:
            ix,w,_=match(mask,5,arm,d,c)
            table={}
            for s in np.unique(src[ix]):
                jj=ix[src[ix]==s]
                ww=w[src[ix]==s]
                data=np.column_stack([a[g][jj]*1e6/d[jj] for g in names])
                v=np.stack([np.average(data[arm[jj]==j],axis=0,weights=ww[arm[jj]==j]) for j in range(3)])
                table[s]=(v,lit[jj[0]],int(sum(arm[jj]==0)))
            tables.append(table)
        keys=sorted(set(tables[0])&set(tables[1]))
        ls=np.array([tables[0][s][1] for s in keys])
        sizes=[sum(t[s][2] for s in keys) for t in tables]
        obs=np.stack([[t[s][0] for t in tables] for s in keys])
        def measure(keep):
            vals=obs[keep].mean(axis=0)
            den=np.concatenate([vals[:,1:].mean(axis=1,keepdims=True),vals[:,1:]],axis=1)
            fold=vals[:,0:1]/den
            return np.vstack([fold[:,0],fold[0]/fold[1]])
        with np.errstate(divide='ignore',invalid='ignore'):
            v=measure(np.ones(len(ls),bool))
            om=np.stack([measure(ls!=l)[2] for l in np.unique(ls)])
        # Resample intact litters, retaining shared sources and both classes.
        clusters=np.unique(ls)
        pack=np.stack([obs[ls==l].sum(axis=0) for l in clusters])
        counts=rng.multinomial(len(clusters),np.full(len(clusters),1/len(clusters)),size=9999)
        z=np.tensordot(counts,pack,axes=1)
        with np.errstate(divide='ignore',invalid='ignore'):
            f=z[:,:,0]/z[:,:,1:].mean(axis=2)
            effect=f[:,0]/f[:,1]
        effect[~np.isfinite(effect)|(effect<=0)]=np.nan
        finite=np.isfinite(effect).sum(axis=0)
        low,high=np.nanquantile(effect,[.025,.975],axis=0)
        assert np.isfinite(v).all() and np.isfinite(om).all()
        for i,g in enumerate(names):
            rows.append([mode,len(keys),len(set(ls)),*sizes,g,*v[:,i],om[:,i].min(),om[:,i].max(),finite[i],low[i],high[i]])
    save(out/'rdclass.tsv','mode animals litters pv_guides exc_guides gene pv exc contrast against_non against_safe min_omit max_omit finite boot025 boot975',rows)

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
