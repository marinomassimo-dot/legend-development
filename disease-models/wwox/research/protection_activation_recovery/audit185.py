"""Within-panel selection and case-deletion checks. Run after match185.py."""
from match185 import *
def run(cache,out,tmp):
    names,tag,d,metadata,gu,cat,v=read(cache)
    target=names.index('Wwox')
    modes=[('main',5,metadata),('low',3,metadata),('high',10,metadata),('guide',5,np.c_[metadata,gu>10])]
    panel=[];remove=[]
    for mode,bins,meta in modes:
        mice,items=design(target,tag,d,meta,cat,bins)
        full=contrasts(one(v,items))
        for category,cases in [('source',[{m} for m in mice]),('PV target',[]),('SST target',[])]:
            if cases:
                def variants():
                    for group in cases:
                        sel=[(ix,np.isin(src,list(group),invert=True),w,s,a,src) for ix,w,s,a,src in items]
                        yield [(ix[u],w[u]*len(mice)/(len(mice)-1),s[u],a[u],src[u]) for ix,u,w,s,a,src in sel]
            else:
                # A dropped target can remove an entire stratum or unpair a source.
                j=int(category.startswith('SST'))
                def variants():
                    ix,_,_,a,_=items[j]
                    for i in ix[a==0]:
                        use=((tag==target)|(tag<4))
                        use[i]=False
                        subset=np.flatnonzero(use)
                        _,arms=design(target,tag[use],d[use],meta[use],cat[use],bins)
                        yield [(subset[k],w,s,t,m) for k,w,s,t,m in arms]
            x=np.stack([contrasts(one(v,it)) for it in variants()])
            for i,typ in enumerate(['PV','SST','interaction']):
                for g in ['Wwox','Ckb','Ckmt1','kinase','Kcnj11','Abcc8','channel_high']:
                    j=RESULTS.index(g)
                    w=x[:,i,j]
                    remove.append([mode,category.replace(' ','_'),typ,g,len(w),full[i,j],np.min(w),np.max(w)])
        r=np.load(tmp/('study185-'+mode+'.npz'))
        y,n=r['v'],r['ids']
        ix,=np.flatnonzero(n[:,0]==target)
        assert np.allclose(y[ix],full,equal_nan=True)
        other=(n[:,0]!=target)&np.all((n[:,1:]>=.75*n[ix,1:])&(n[:,1:]<=1.25*n[ix,1:]),axis=1)
        for i,typ in enumerate(['interaction','SST']):
            z=y[:,2-i,:len(MARKERS)]
            # Compare a fixed opposing pair with the widest spread one could have
            # picked. For the restricted search use complete markers and background
            # dispersion no higher than the noisier member of the CK pair.
            valid=np.all((z[other]>0)&np.isfinite(z[other]),axis=0)&(z[ix]>0)&np.isfinite(z[ix])
            sd=np.full(len(MARKERS),np.inf)
            sd[valid]=np.log(z[other][:,valid]).std(axis=0)
            for label,ok in [('panel',valid),('matched_variation',valid&(sd<=max(sd[1:3])))]:
                q=z[other][:,ok]
                g=z[ix,1]/z[ix,2]
                bound=max(g,1/g)
                f=q.max(axis=1)/q.min(axis=1)
                panel.append([mode,typ,label,ok.sum(),len(q),bound,sum(f>=bound),
                              *np.quantile(f,[.025,.5,.975]),','.join(np.array(MARKERS)[ok])])
    save(out/'deletion185.tsv','setting omit class metric draws value min max',remove)
    save(out/'panel185.tsv','setting class pool markers controls spread at_least q025 median q975 genes',panel)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
