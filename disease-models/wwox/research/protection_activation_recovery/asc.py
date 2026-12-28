"""Descriptive ascorbate marker comparisons in the public Wwox guide screen."""
from supply import expand,match,guide_meta,np,save,sys,Path,load_arms


def load(cache,extra=None):
    genes,_,arms,depth,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(expand(cache,'asc.sha256',depth))
    a['Wwox']=x[:,genes.index('Wwox')]
    if extra:a.update(expand(cache,extra,depth))
    labels=guide_meta(cache)[0]
    sst=np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels['predicted_subclass']['valCounts'])
                           if l.startswith('053 ')])
    return a,arms,depth,litter,cat,ctx,exc,inh,pv,sst,th,nn


def calc(cache,out):
    a,arms,depth,litter,cat,ctx,exc,inh,pv,sst,th,nn=load(cache)
    rows=[]
    for group,mask in [('TH_exc',th&exc),('TH_inh',th&inh),('CTX_exc',ctx&exc),
                       ('PV',ctx&inh&pv),('SST',ctx&inh&sst),('CTX_NN',ctx&nn)]:
        ix,w,_=match(mask,5,arms,depth,cat)
        if not len(ix):continue
        arm=arms[ix]
        for g,v in a.items():
            raw=v[ix]*1e6/depth[ix]
            def stat(valid):
                groups=np.stack([np.average(raw[q],weights=w[q])
                    for j in range(3) for q in [valid&(arm==j)]])
                return groups
            m=stat(arm>=0)
            loo=[stat(litter[ix]!=l) for l in np.unique(litter[ix]) if len(set(litter[ix]))>1]
            r=[z[0]/z[1:].mean() for z in loo if z[1:].sum()>0]
            vals=[m[0]/v if v>0 else 'NA' for v in (m[1],m[2],m[1:].mean())]
            rows.append([group,g,*np.bincount(arm),int(sum(v[ix[arm==0]]>0)),*m,*vals,
                         min(r,default='NA'),max(r,default='NA')])
    save(out/'asc.tsv','group gene W_n N_n S_n W_pos W N S fold_N fold_S fold min max',rows)
    # Match six arms within the same recording strata. Some contrasts may lose all support.
    sel=th&exc
    pos=a['Cacna1h']>0
    q=np.searchsorted(np.quantile(depth[sel],[.2,.4,.6,.8]),depth[sel])
    st=np.unique(np.column_stack([cat[sel],q]),axis=0,return_inverse=True)[1].ravel()
    joint=3*pos[sel].astype(int)+arms[sel]
    sizes=np.bincount(6*st+joint,minlength=6*(1+max(st))).reshape(-1,6)
    w=sizes.min(1)[st]/sizes[st,joint]
    y=a['Slc23a2'][sel]*1e6/depth[sel]
    result=[sizes.min(1).sum(),sum(sizes.min(1)>0)]
    vals=[np.average(y[q],weights=w[q]) if sum(w[q])>=5 else 'NA'
          for j in range(6) for q in [joint==j]]
    save(out/'asc_joint.tsv','weight strata W_neg N_neg S_neg W_pos N_pos S_pos',[result+vals])


if __name__=='__main__':
    calc(*map(Path,sys.argv[1:]))
