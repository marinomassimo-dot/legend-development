"""Cross-model adaptor test. Exact support, no pseudoreplicated inference, no offsets."""
from paired_summary import save,root
import numpy as np,sys
from pathlib import Path
from collections import defaultdict
spec=dict(AP2='Ap2m1 Ap2a1 Ap2b1 Ap2s1',AP2plus='Ap2m1 Ap2a1 Ap2a2 Ap2b1 Ap2s1',AP3='Ap3m2 Ap3b2',coat='Clta Cltb Cltc',remove='Dnajc6 Hspa8 Synj1',vesicle='Syp Syn1 Sv2a Vamp2',pump='Atp6v0a1 Atp6v1a',fast='Pvalb Kcnc1 Kcnc2',ref='Syn1 Sv2a Vamp2')
genes=list(dict.fromkeys((' '.join(spec.values())+' Wwox Syt1 Syt2 Syt3 Syt7 Slc32a1 Slc17a7 Gad1 Gad2 Dnm1 Gak Sh3gl2 Clcn3 Clcn4 Snap25 Stxbp1').split()))
features=genes+list(spec)
def combine(x):return np.stack([x[g] for g in genes]+[sum(x[g].astype(float) for g in v.split())for v in spec.values()],axis=1)
def band(x,n):return np.searchsorted(np.quantile(x,np.arange(1,n)/n),x)
def record(out,detail,keys,code,y,d,arm,pair,family,ng):
    # Each source stratum must have assigned and both control groups. Reuse an identical reference mass for both comparisons.
    labels=np.unique(code,axis=0,return_inverse=True)[1].ravel()
    sums=[];mass=[];example=[]
    n=labels.max()+1
    for j in pair:
        i=np.flatnonzero(arm==j)
        m=np.bincount(labels[i],minlength=n)
        z=np.zeros((n,len(features)))
        np.add.at(z,labels[i],1e6*y[i]/d[i,None])
        sums.append(z/np.maximum(m,1)[:,None]);mass.append(m)
        example.append(int(len(i)))
    w=np.min(mass,axis=0);ok=np.flatnonzero(w)
    if not len(ok):return
    values=np.stack(sums,axis=1)[ok]
    fam=np.zeros(n,int);fam[labels]=family;fam=fam[ok]
    units=np.zeros(n,int);units[labels]=ng
    a=np.average(values,axis=0,weights=w[ok])
    rem=[np.average(values[fam!=u],axis=0,weights=w[ok][fam!=u])for u in np.unique(fam) if (fam!=u).any()]
    f=lambda x,b:x/b if b>0 else None
    t=dict(**keys,target_n=example[0],retained_targets=int(mass[0][ok].sum()),weight=int(w.sum()),strata=len(ok),sources=len(np.unique(units[ok])),families=len(np.unique(fam)))
    for j in range(1,len(pair)):
        for g in features:
            k=features.index(g)
            ratio=f(a[0,k],a[j,k])
            ref=features.index('ref')
            ratios=[q[0,k]/q[j,k] for q in rem if q[j,k]>0]
            rr=f(ratio,f(a[0,ref],a[j,ref])) if ratio is not None and min(a[0,ref],a[j,ref])>0 else None
            out.append(dict(**t,refarm=j,gene=g,assignedCPM=a[0,k],referenceCPM=a[j,k],ratio=ratio,relativeToRef=rr,omit_low=min(ratios,default=None),omit_high=max(ratios,default=None)))
    for u in np.unique(fam):
        mask=fam==u
        b=np.average(values[mask],axis=0,weights=w[ok][mask])
        for g in ['Wwox','Ap2m1','AP2','AP3','coat','remove','Slc32a1','Syt3','ref']:
            k=features.index(g)
            detail.append(dict(**keys,block=u,weight=w[ok][mask].sum(),gene=g,assigned=b[0,k],NT=b[1,k],ST=b[2,k] if len(pair)==3 else None))
def mosaic(new,prior):
    z=np.load(new/'adaptor.npz');a=np.load(prior/'mix.npz')
    ix=z['position']
    d={k:a[k][ix]for k in 'source batch group sub I pv cx gu dep lit age t'.split()}
    y=combine({g:z[g] if g in z.files else a[g][ix] for g in genes})
    out=[];detail=[]
    for site,keep in [('PV',d['cx']&d['pv']&d['I']),('I',d['cx']&d['I']),('E',d['cx']&~d['I']),('HIP_I',~d['cx']&d['I']),('HIP_E',~d['cx']&~d['I'])]:
        j=np.flatnonzero(keep)
        if not len(j):continue
        markers={'PV':'fast','E':'Snap25','I':'Gad1'}[site.split('_')[-1]]
        b=a['cx'] if site in ('I','PV','E') else ~a['cx']
        b&=~a['I'] if site.endswith('E') else a['I']
        if site=='PV':b&=a['pv']
        assert np.array_equal(b[ix],keep)
        for mode in ('minimal','matched','fullgrid','state'):
            code=[d[k][j] for k in ('source','batch','group','sub')]
            if mode=='fullgrid':
                code.extend(np.searchsorted(np.quantile(a[g][b],np.arange(1,n)/n),d[g][j]) for g,n in [('dep',5),('gu',3)])
            elif mode!='minimal':code+=[band(d['dep'][j],5),band(d['gu'][j],3)]
            if mode=='state':code+=[band(y[j,features.index(markers)]/d['dep'][j],3)]
            for target in ['Wwox','Ap2m1','Ap2s1','Ap3b2','Cltc']:
                if mode not in ('matched','fullgrid') and target!='Wwox':continue
                pair=[list(a['labels']).index(target),2,3]
                record(out,detail,dict(site=site,mode=mode,target=target),np.stack(code,axis=1),y[j],d['dep'][j],d['t'][j],pair,d['lit'][j],d['source'][j])
    save('mosaic.tsv',out);save('mosaic_families.tsv',detail)
def p17(path):
    sys.path.insert(0,str(root.parent/'vesicle_loading'))
    import nuclear_balance as nb
    a=np.load(path/'nuclear.npz')
    z,d,names,arm=(a[k]for k in ('z','d','names','arm'));names=list(names)
    assert list(np.bincount(arm))==[3182,2920]
    def get(g):
        assert names.count(g.upper())==1,g
        return z[names.index(g.upper())]
    y=combine({g:get(g)for g in genes});out=[];detail=[];raw=[]
    idx=lambda s:[names.index(g) for g in s.upper().split()]
    def pos(s):return (z[idx(s)]>0).sum(0)>=2
    for site in ('GAD','DLX','exc'):
        family='inh' if site!='exc' else 'exc'
        use=pos(nb.DLX if site=='DLX' else 'GAD1 GAD2' if site=='GAD' else nb.groups[family])&~np.any([pos(u) for k,u in nb.groups.items()if k!=family],axis=0)
        for floor in (500,2000):
            j=np.flatnonzero(use&(d>=floor))
            for v in [0,1]:
                h=j[arm[j]==v]
                for k,g in enumerate(features):raw.append(dict(site=site,floor=floor,arm=v,gene=g,n=len(h),detected=int(sum(y[h,k]>0)),molecules=int(y[h,k].sum()),umi=int(d[h].sum())))
            for mode in ('all','depth','state','Tight'):
                code=[np.zeros(len(j))]
                if mode!='all':code.append(band(d[j],6))
                if mode in ('state','Tight'):
                    for k in idx('DCX SOX11 CALB1 PROX1 WFS1 GRIK4' if site=='exc' else 'LHX6 SST VIP'):
                        code.append(z[k,j]>0)
                if mode=='Tight':code.append(band((z[idx('SYN1 SNAP25 SYT1 STXBP1')][:,j].sum(0)/d[j]),3))
                record(out,detail,dict(site=site,mode=mode,floor=floor),np.stack(code,axis=1),y[j],d[j],arm[j],[1,0],np.zeros(len(j)),np.zeros(len(j)))
    save('p17.tsv',out);save('p17_raw.tsv',raw)
if __name__=='__main__':
    new,prior,vgat=map(Path,sys.argv[1:])
    p17(vgat)
    mosaic(new,prior)
