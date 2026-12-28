"""RT-ZI expression sensitivity in a public screen. Exploratory, RNA only."""
from asc import load,match,guide_meta,np,save,sys,Path
from supply import shuffle

KEYS=['Wwox','Pvalb','Kcnn2','Cacna1i','Cacna1h','Hcn2','Gad1','Gad2']


def panel(cache):
    a,arms,depth,litter,cat,ctx,exc,inh,pv,sst,th,nn=load(cache,'skpanel.sha256')
    labels,gu,div=guide_meta(cache)
    codes=[i for i,(l,_) in enumerate(labels['predicted_subclass']['valCounts'])
            if l.startswith('093 RT-ZI')]
    return a,arms,depth,litter,cat,th&inh&np.isin(cat[:,3],codes),gu


def contrasts(x):
    return np.concatenate([x,np.stack([x[...,2]/x[...,3],x[...,2]/x[...,1],
                                       x[...,1]/(x[...,6]+x[...,7])],axis=-1)],axis=-1)


def run(cache,out):
    a,arms,depth,litter,cat,sel,gu=panel(cache)
    data=np.stack([a[g] for g in KEYS],axis=-1)
    mat=data*1e6/depth[:,None]
    rows=[]
    tails=[]
    corr=[]
    names=KEYS+['Kcnn2/Cacna1i','Kcnn2/Pvalb','Pvalb/Gad']
    for label,bins in [('base',5),('guide',5),('types',5),('both',5),('fine',10)]:
        adj=cat
        if label in ('guide','both','fine'):
            adj=np.column_stack([adj,gu>10])
        if label in ('types','both','fine'):
            adj=np.column_stack([adj,a['Spp1']>0,a['Ecel1']>0])
        def stats(keep):
            ix,w,st=match(keep,bins,arms,depth,adj)
            arm=arms[ix]
            if sum(arm==0)<5:return None
            m=np.stack([np.average(mat[ix][q],weights=w[q],axis=0)
                        for j in range(3) for q in [arm==j]])
            return ix,w,st,contrasts(np.vstack([m,m[1:].mean(0)]))
        result=stats(sel)
        if result is None:continue
        ix,w,st,m=result
        arm=arms[ix]
        om=[]
        for u in set(cat[ix,0]):
            other=stats(sel&(cat[:,0]!=u))
            if other is not None:om.append(other[-1][0]/other[-1][-1])
        for i,k in enumerate(names):
            vals=[r[i] for r in om]
            rows.append([label,k,*np.bincount(arm),len(set(cat[ix,0])),len(set(litter[ix])),
                         *[m[0,i]/v if v>0 else 'NA' for v in m[1:,i]],
                         len(vals),min(vals,default='NA'),max(vals,default='NA')])
        if label!='base':continue
        for tag,array in [('raw',data),('per_million',mat)]:
            v=array[ix[arm==0]]
            r=np.corrcoef(v[:,1],v[:,2])[0,1]
            vals=[np.corrcoef(np.delete(v,i,0)[:,1:3].T)[0,1] for i in range(len(v))]
            corr.append([tag,len(v),r,min(vals),max(vals)])
        z=contrasts(shuffle(st,arm,w,mat[ix],np.random.default_rng(127),9999))
        r=z[:,0]/z[:,1]
        for i,g in enumerate(names):
            x=m[0,i]/m[-1,i]
            v=r[:,i]
            tail=sum((v>=max(x,1/x))|(v<=min(x,1/x)))
            tails.append([g,x,*np.quantile(v,[.025,.5,.975]),(1+tail)/10000])
    save(out/'cosk.tsv','test gene W_n N_n S_n mice litters vs_N vs_S fold omissions omit_low omit_high',rows)
    save(out/'sk_shuffle.tsv','gene observed q025 median q975 tail',tails)
    save(out/'sk_corr.tsv','unit n corr leave_low leave_high',corr)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
