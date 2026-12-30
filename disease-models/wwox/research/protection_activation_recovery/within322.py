"""Public group reanalysis. Run from repository root with UCSC cache and existing output directory."""
from pathlib import Path
from lineage321 import L,G,load,ratio,dump,baseline,coverage,HERE,csv,sys,np,selection
from mature284 import load as mosaic, weighted
from carrier316 import EXTRA
def fold(means):
    a,b=means
    return np.array([ratio(b[j],a[j])for j in range(len(a))]+[ratio(b[0],b[1])/ratio(a[0],a[1])if a[0]*b[1] else np.nan])
def nucleus(out):
    names,z,d,k,m,unique,st=load(G+L)
    idx=lambda g:z[:,names.index(g)]
    ind=z[:,len(G):len(G+L)]>0
    genes=['KCNC1','KCNC2','SST','SLC6A1','GAD1','GAD2']
    y=np.column_stack([idx(g) for g in genes])
    other=sum(x.sum(1)>=2 for key,x in m.items() if key!='inh')
    base=(ind.sum(1)>=2)&(other==0)
    sst=(idx('SST')>0)
    refs={(int(t['bins']),int(t['depth']),t['gene']):t for t in csv.DictReader(open(HERE/'lineage321.tsv'),delimiter='\t')
          if t['group']=='lineage' and t['threshold']=='2'and t['match']=='depth'and t['gene']in genes}
    seen=[];rows=[]
    for depth in (500,1000):
        use=base&(d>=depth)
        early=st[:,0].astype(int)
        for nb in (3,5,10):
            b=np.searchsorted(np.quantile(d[use],np.arange(1,nb)/nb),d,side='right')
            specs=[('pooled',use,b),('Sst',use,b*2+sst),('Sst_early',use,b*4+sst*2+early),
                   ('Sst_Lhx6_Erbb4',use,b*8+sst*4+ind[:,5]*2+ind[:,6]),('no_Sst',use&~sst,b),('Sst_hit',use&sst,b)]
            for label,sel,key in specs:
                counts=[np.bincount(key[sel&v],minlength=key.max()+1)for v in (~k,k)]
                mass=np.minimum(*counts)
                if mass.sum()<2:continue
                arms=[];raw=[];units=[];cases=[]
                for v,c in zip((~k,k),counts):
                    i=np.where(sel&v)[0];j=np.where(sel&v&(mass[key]>0))[0]
                    w=mass[key[j]]/c[key[j]]/mass.sum()
                    assert np.isclose(w.sum(),1)
                    cp=(w/d[j])@y[j]*1e6
                    mx=np.stack([np.mean(y[subset]/d[subset,None],axis=0)*1e6 for subset in (i,j)]+[cp])
                    selection(i,j,j,before=mx[0,0],restricted=mx[1,0],after=mx[2,0])
                    arms.append(mx);units.extend([len(i),len(j),int(sst[j].sum())])
                    raw.append(y[j].sum(0))
                    cases.append((cp[None,:]-w[:,None]*y[j]*1e6/d[j,None])/(1-w[:,None]))
                if label=='pooled':
                    for g in genes:
                        sig=(nb,depth,g);r=refs[sig]
                        for x,tag in zip(arms,('ctrl_CPM','loss_CPM')):
                            baseline(tag,x[2,genes.index(g)],float(r[tag]),axes=[('weight',mass.sum())],
                                     reference_axes=[('weight',int(r['weight']))],settings=sig,reference_settings=sig,atol=1.1e-6)
                        seen.append(sig)
                key0=[nb,depth,label,mass.sum(),*units]
                f=np.stack([fold((arms[0][q],arms[1][q])) for q in range(3)])
                cut=np.array([fold((v,arms[1][2])) for v in cases[0]]+[fold((arms[0][2],v)) for v in cases[1]])
                for j,g in enumerate(genes+['KCNC1_over_KCNC2']):
                    x=cut[np.isfinite(cut[:,j]),j]
                    rr=[int(v[j])for v in raw]if j<len(genes)else ['NA','NA']
                    rows.append(key0+[g,*rr,*f[:,j],len(x),min(x,default=np.nan),max(x,default=np.nan)])
    assert coverage('lineage321',refs,seen,required=['weight','ctrl_CPM','loss_CPM'],available=next(iter(refs.values())))['status']=='complete'
    dump(out/'within322.tsv','bins depth rule weight ctrl_selected ctrl_kept ctrl_Sst loss_selected loss_kept loss_Sst gene ctrl_umi loss_umi before restricted adjusted valid_deletions min_drop max_drop',rows)
def projected(cache,out):
    gs=['Kcnc1','Kcnc2','Gad2','Slc12a5','Nptn']
    x,d,mice,lit,tg,gg,pv,col=mosaic(cache,'residual322.sha256')
    y=np.column_stack([x[g]for g in gs]);mask=sum((x[g]>0).astype(int)for g in EXTRA)
    ctrl=[gg.index(n)for n in ('Non_target','Safe_target')];loss=gg.index('Wwox')
    refs={(v['subclass'],v['rule'],v['control'],v['gene']):v for v in csv.DictReader(open(HERE/'carrier316.tsv'),delimiter='\t') if v['gene']in gs}
    seen=[];rows=[]
    for cls,subset in [('PV',pv),('SST',~pv)]:
        for rule in ('guide','depth','clean','cleaner'):
            k=subset&np.isin(tg,ctrl+[loss])
            if rule=='clean':k&=mask<2
            if rule=='cleaner':k&=mask==0
            keys=[mice[k],col('batch')[k],np.searchsorted(np.quantile(d[subset],np.arange(1,5)/5),d[k])]
            g=col('guideUMIs')
            if rule!='depth':keys.append(np.searchsorted(np.quantile(g[subset],[1/3,2/3]),g[k]))
            s=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(y[k]*1e6/d[k,None],np.ones(k.sum(),bool),tg[k],ctrl,s)
            i=np.flatnonzero(k)[ids]
            assert np.all(tg[i]==loss)
            h=(w[:,None,None]*v).sum(0)/w.sum()
            a=np.unique(mice[i]);lm=np.array([lit[i[mice[i]==j][0]]for j in a])
            mat=np.stack([np.average(v[mice[i]==j],axis=0,weights=w[mice[i]==j])for j in a])
            for t,arm in [(1,'N'),(2,'S')]:
                for j,g in enumerate(gs):
                    if g=='Kcnc2':continue
                    sig=cls,rule,arm,g;r=refs[sig]
                    for tag,val in [('cpm',h[0,j]),('ref_cpm',h[t,j]),('fold',h[0,j]/h[t,j])]:
                        baseline(tag,val,float(r[tag]),axes=[('weight',w.sum()),('n',len(i))],
                           reference_axes=[('weight',float(r['weight'])),('n',int(r['n']))],settings=sig,reference_settings=sig,atol=1.1e-6)
                    seen.append(sig)
                def change(z):return fold((z[t],z[0]))
                f=change(h);f2=change(mat.mean(0));f3=change(np.mean([mat[lm==l].mean(0) for l in np.unique(lm)],axis=0))
                drop=np.array([change(mat[lm!=l].mean(0))for l in np.unique(lm)])
                for j,g in enumerate(gs+['Kcnc1_over_Kcnc2']):
                    rows.append([cls,rule,arm,g,len(i),len(a),len(np.unique(lm)),f[j],f2[j],f3[j],drop[:,j].min(),drop[:,j].max()])
    assert coverage('carrier316',refs,seen,required=['cpm','ref_cpm','fold'],available=next(iter(refs.values())))['status']=='complete'
    dump(out/'projected322.tsv','class rule control gene profiles mice litters weighted equal_mouse equal_litter min_drop max_drop',rows)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:]);nucleus(out);projected(cache,out)
