"""Descriptive representation and RNA family contrasts. Uses vpack and gverify inputs."""
from gverify import verify,weights,expand,match,np,save,Path,sys
from supply import guide_meta

PANELS={
    'AMPA123':'Gria1 Gria2 Gria3','AMPA4':'Gria4','NMDA':'Grin1 Grin2a Grin2b Grin2d',
    'kainate':'Grik1 Grik2 Grik5','mGlu':'Grm1 Grm5','TARP':'Cacng2 Cacng3 Cacng4 Cacng8',
    'Shisa':'Shisa6 Shisa9','NPTX':'Nptx1 Nptx2 Nptxr','PSD':'Dlg4 Homer1','identity':'Lhx6 Erbb4',
    'Kv3':'Kcnc1 Kcnc2','GABAA':'Gabra1 Gabrb2 Gabrg2','KCC2':'Slc12a5',
    'vesicle':'Syp Sv2a Vamp2 Syn1','GAD':'Gad1 Gad2','VGAT':'Slc32a1','Wwox':'Wwox',
}


def prep(cache,aux):
    a,arms,depth,src,lit,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    for fname in ('assembly','vpack','synfam'):
        a.update(expand(cache,fname+'.sha256',depth))
    codes=[i for i,(l,_) in enumerate(guide_meta(cache)[0]['predicted_subclass']['valCounts'])
            if l.startswith('093 RT-ZI')]
    groups={'SST':ctx&inh&sst,'PV':ctx&inh&pv,'RTZI':th&inh&np.isin(cat[:,3],codes)}
    mask=(arms==0)|np.logical_or.reduce(list(groups.values()))
    ids,qual,sup,passes=verify(cache,aux,arms,depth,src,gu,mask)
    st=np.full(len(arms),-1)
    ix=np.flatnonzero(mask)
    st[ix]=np.unique([str(sup[i]) for i in ix],return_inverse=True)[1].ravel()
    return a,arms,depth,src,lit,cat,groups,st,ids,qual,passes


def avg(ix,w,y,arm):
    means=np.stack([np.average(y[ix][arm==j],axis=0,weights=w[arm==j]) for j in range(3)])
    return np.vstack([means,means[1:].mean(0)])


def balance(ix,w,arm,src,lit):
    for group in [src[ix],lit[ix]]:
        for u in np.unique(group):
            take=group==u
            w[take]/=w[take&(arm==0)].sum()
            assert np.allclose(np.bincount(arm[take],weights=w[take]),1)


def run(cache,aux,out):
    a,arms,depth,src,lit,cat,groups,st,ids,qual,passes=prep(cache,aux)
    z=np.stack([sum(a[g] for g in genes.split()) for genes in PANELS.values()],axis=-1)
    y=z*1e6/depth[:,None]
    rows=[]
    for group,sel in groups.items():
        for label,valid,adj in [('original',sel,cat),('qc',sel&passes,cat),
            ('type',sel,np.c_[cat,st]),('type_qc',sel&passes,np.c_[cat,st]),
            ('strict',sel&passes&(qual>=.8),np.c_[cat,st])]:
            ix,w,_=match(valid,5,arms,depth,adj)
            if not len(ix):continue
            arm=arms[ix]
            balance(ix,w,arm,src,lit)
            def stats(q):
                v=avg(ix[q],w[q],y,arm[q])
                with np.errstate(divide='ignore',invalid='ignore'):
                    return np.c_[v,v[:,1]/v[:,0],v[:,15]/v[:,14]]
            v=stats(arm>=0)
            om=[stats(lit[ix]!=u) for u in np.unique(lit[ix]) if len(set(lit[ix]))>1]
            for i,k in enumerate([*PANELS,'AMPA4/123','VGAT/GAD']):
                raw=z[ix,i] if i<z.shape[1] else None
                totals=[raw[arm==j].sum() if raw is not None else 'NA' for j in range(3)]
                def fold(u):
                    return u[0,i]/u[-1,i] if u[-1,i]>0 and np.isfinite(u[:,i]).all() else None
                lo=[fold(r) for r in om if fold(r) is not None]
                rows.append([group,label,k,*np.bincount(arm),len(set(src[ix])),len(set(lit[ix])),
                             len(set(st[ix])),*totals,fold(v) if fold(v) is not None else 'NA',
                             min(lo,default='NA'),max(lo,default='NA')])
    save(out/'families.tsv','group match panel n non safe mice litters types W_umi N_umi S_umi fold low high',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
