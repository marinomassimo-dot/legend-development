"""Public HNOCA external mixture controls. scipy linprog. Biological units remain the source models."""
from hnoca import Path,sys,np,load,gene,obtain
from region import tab
from scipy.optimize import linprog
import csv,itertools
symbols='SYN1 SNAP25 SYT1 SLC17A7 GAD1 SLC4A8 SLC4A10 DCX KCNQ2 HCN2 SLC12A5 SLC12A2 SLC6A8'.split()
def means(d,names=symbols,details=False):
    a=load(d)
    use=lambda k,name:a['@'+k]==a[k].index(name)
    tel=use('annot_region_rev2','Dorsal telencephalon')|use('annot_region_rev2','Ventral telencephalon')
    neu=use('annot_level_1','Neuron')&tel
    labels=np.full(len(neu),-1,dtype=int)
    for j,k in enumerate(['NT-VGLUT','NT-GABA']):
        labels[neu&use('annot_ntt_rev2',k)]=j
    labels[tel&use('annot_level_1','NPC')]=2
    labels[tel&use('annot_level_1','IP')]=3
    for j,k in enumerate(['Glioblast','Astrocyte','OPC'],4):labels[use('annot_level_1',k)]=j
    age=a['@organoid_age_days']
    keep=(age>=75)&(age<=135)&use('disease','healthy')&use('suspension_type','cell')&(labels>=0)
    ids=np.flatnonzero(keep)
    x=np.expm1(np.stack([gene(d,k)[ids] for k in names],axis=1).astype(float))
    u=a['@total_counts'][ids]
    rec=x*u[:,None]/1e6
    cols='publication bio_sample cell_line assay_differentiation assay_type_differentiation assay_sc organoid_age_days'.split()
    design=np.column_stack([a['@'+k][ids] for k in cols])
    keys,grp=np.unique(design,axis=0,return_inverse=True)
    order=np.argsort(grp)
    for h in np.split(order,np.flatnonzero(np.diff(grp[order]))+1):
        p,s,l,pr,kind,tech,t=keys[grp[h[0]]].astype(int)
        study=a['publication'][p].replace(' ','_')
        cls=labels[ids[h]]
        sizes=np.bincount(cls,minlength=7)
        if min(sizes[:2])<30:continue
        regions=np.where(sizes>=30)[0]
        if len(regions)<=2:continue
        for model in ['two','pc','glia']:
            sub={'two':regions[:2],'pc':regions[regions<4],'glia':regions}[model]
            if model=='pc' and len(sub)<=2:continue
            m=np.isin(cls,sub)
            sl=h[m]
            wcls=np.searchsorted(sub,cls[m])
            for bins in [1,5]:
                q=np.searchsorted(np.quantile(u[sl],np.arange(1,bins)/bins),u[sl])
                sz=np.bincount(q*len(sub)+wcls,minlength=bins*len(sub)).reshape(-1,len(sub))
                w=sz.min(1)[q]/sz[q,wcls]
                count=sz.min(1).sum()
                if count<30:continue
                wt=np.stack([w*(wcls==j) for j in range(len(sub))])
                assert np.allclose(wt.sum(1),[count]*len(sub))
                r=rec[sl][w>0]
                r=r[r>0]
                if not len(r) or (np.abs(r-np.round(r))<.002).mean()<=.99:continue
                index=[study,grp[h[0]],l,t,model,bins,''.join(str(j) for j in sub),count]
                if details:yield index,wt@x[sl]/count,(q,wcls,w,x[sl])
                else:yield index,wt@x[sl]/count
def measure(x,lo,hi,floor):
    # Minimize sum of absolute changes in weights / 2. Two probability simplexes.
    k=len(x)
    xx=x.T
    mx=np.max(xx,axis=1)
    if np.min(mx)<=0:return np.nan
    a=xx/mx[:,None];z=0*a
    I=np.eye(k)
    eq=np.zeros((2,3*k));eq[0,:k]=1;eq[1,k:2*k]=1
    A=np.vstack([np.column_stack([-hi[:,None]*a,a,z]),np.column_stack([lo[:,None]*a,-a,z]),
                 np.column_stack([-a,z,z]),np.column_stack([I,-I,-I]),np.column_stack([-I,I,-I])])
    b=np.r_[np.zeros(2*len(a)),-floor*np.ones(len(a)),np.zeros(2*k)]
    r=linprog(np.r_[np.zeros(2*k),np.ones(k)*.5],A,b,eq,np.ones(2),method='highs')
    if r.status not in (0,2):
        r=linprog(np.r_[np.zeros(2*k),np.ones(k)*.5],A,b,eq,np.ones(2),method='highs-ipm',options={'presolve':False})
    if r.status==2:return np.inf
    if not r.success:raise ValueError(r.message)
    w,v,e=r.x.reshape(3,k)
    assert np.isclose(r.fun,np.abs(w-v).sum()/2,atol=1e-6)
    assert (a@w>=floor-1e-6).all()
    f=(a@v)/(a@w)
    assert (lo-1e-4<=f).all() and (hi+1e-4>=f).all()
    return r.fun
def labels(out):
    obs={x['gene']:np.array([int(x[s]) for s in ['C1','C2','K1','K2','K3','K4']]) for x in csv.DictReader((out/'junction_genes.tsv').open(),delimiter='\t') if x['panel']=='cds' and x['quality']=='exact'}
    size=np.array([int(x['reads']) for x in csv.DictReader((out/'library.tsv').open(),delimiter='\t') if x['panel']=='cds'])
    y=np.log(np.array([obs[s] for s in symbols])/size)
    assert np.isfinite(y).all()
    for c in itertools.combinations(range(6),2):
        tags=''.join(str(i) for i in c)
        vals=np.exp(np.array([np.mean(y[:,[j for j in range(6) if j not in c and j!=omit]],axis=1)-np.mean(y[:,[j for j in c if j!=omit]],axis=1) for omit in range(-1,6)]))
        yield tags,vals.min(0),vals.max(0)
def main(d,out):
    obtain(d)
    data=list(means(d))
    raw=[[ *a,i,*m] for a,x in data for i,m in enumerate(x)]
    tab(out/'class_means.tsv','study stratum line_code age model bins codes matched row '+' '.join(symbols),raw)
    print('matched designs',len(data),flush=True)
    results=[]
    for name in ('two','pc','glia'):
        for bins in [1,5]:
            subset=[(a,x) for a,x in data if a[4]==name and a[5]==bins]
            if not subset:continue
            n=len(subset)
            for tag,lo,hi in labels(out):
                for floor in ([.01,.05] if tag=='01' else [.05]):
                    for widen in [1.,1.25,1.5]:
                        z=[]
                        for which in [list(range(5)),list(range(7))]:
                            s=[measure(x[:,which],lo[which]/widen,hi[which]*widen,floor) for a,x in subset]
                            z.append(np.array(s))
                        base,zall=z
                        keep=np.isfinite(base)
                        valid=~np.isnan(zall)
                        assert not np.any((zall<=.3+1e-7)&(base>.3+1e-7))
                        results.append([name,bins,n,len({a[0] for a,x in subset}),tag,floor,widen,valid.sum(),(keep&valid).sum(),
                                        np.isfinite(zall).sum(),((base<=.3+1e-7)&valid).sum(),(zall<=.3+1e-7).sum()])
    tab(out/'broad.tsv','model bins strata studies control floor wider valid markers joint markers30 joint30',results)
if __name__=='__main__':
    y=np.array([[1.,1.],[2.,.5]])
    target=np.array([1.5,.75])
    assert np.isclose(measure(y,target,target,.05),.5)
    assert np.isinf(measure(y,target*2,target*2,.05))
    main(*map(Path,sys.argv[1:]))
