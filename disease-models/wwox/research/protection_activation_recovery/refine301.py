"""Public mouse cortex. Run refine301.py MOSAIC_CACHE OUT on inputs of cycle 300."""
from mature284 import load,band,weighted,dump,Path,np,sys

def run(cache,out):
    x,d,mice,lit,tg,gg,pv,col=load(cache,'refine301.sha256')
    panel='Syt7 Wwox Syt1 Sv2a Doc2a Doc2b'.split()
    y=np.column_stack([x[g]for g in panel])
    ctr=[gg.index(k)for k in ('Non_target','Safe_target')]
    target=gg.index('Wwox')
    counts=[];details=[];against=[];tissue=[]
    release='Vamp1 Sv2a Cplx2 Stxbp1 Unc13a Stx1b Cplx1 Syp Dnm1 Bsn Snap25 Nsf Pclo Syt2 Cacna1a Unc13c Unc13b'.split()
    for label,mask in [('PV',pv),('SST',~pv)]:
        use=mask&np.isin(tg,ctr+[target])
        for g in ['Sst','Calb2','Hpse','Chodl','Satb1','Tac1','Pvalb']+panel:
            for tag,b in zip(['W','N','S'],[target]+ctr):
                a=use&(tg==b)
                counts.append([label,tag,g,sum(a),int(np.sum(x[g][a])),sum(x[g][a]>0)])
    for recipe in ('depth','guide','genes','single','lineage','marker','two','high','within','without','narrow','moderate','shallow','deep'):
        mats=[]
        for label,mask in [('PV',pv),('SST',~pv)]:
            use=mask.copy()
            def quant(k,n):
                z=np.zeros(len(d),int);z[mask]=band(k[mask],n);return z
            keys=[mice,col('batch'),quant(d,{'shallow':3,'deep':10}.get(recipe,5))]
            selfgene='Sst' if label=='SST'else 'Pvalb'
            tests=['Calb2','Hpse','Chodl'] if label=='SST'else ['Tac1']
            if recipe=='guide':keys.append(quant(col('guideUMIs'),3))
            if recipe=='genes':keys.append(quant(col('num_genes'),2))
            if recipe=='single':use&=col('num_guides')==1
            if recipe=='lineage':keys.extend([x['Satb1']>0,x['Lhx6']>0])
            if recipe=='marker':keys.append(x[selfgene]>0)
            if recipe=='two':keys.append(quant(x[selfgene]/d,2))
            if recipe=='high':use&=x[selfgene]>0
            if recipe=='within':keys.extend([x[g]>0 for g in tests])
            if recipe=='without' and label=='SST':use&=np.all([x[g]==0 for g in tests],axis=0)
            if recipe=='narrow' and label=='SST':use&=np.any([x[g]>0 for g in tests],axis=0)
            if recipe=='moderate':use&=col('guideUMIs')>=np.median(col('guideUMIs')[mask])
            code=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            i,w,v=weighted(y*1e6/d[:,None],use,tg,ctr,code)
            t=tg[i]==target
            L=lit[i[t]]
            b=w[t,None,None]*v[t]
            a=b.sum(0)
            for q,g in enumerate(panel):
                if a[:,q].min()<=0:continue
                details.append([recipe,label,g,len(L),len(np.unique(L)),w[t].sum(),int(y[i[t],q].sum()),*(a[:,q]/w[t].sum()),a[0,q]/a[1,q],a[0,q]/a[2,q],a[2,q]/a[1,q]])
            mat=np.zeros((len(gg),int(mice.max())+1,4))
            np.add.at(mat,(tg[i],mice[i]),np.column_stack([w,w[:,None]*v[:,:,0]]))
            mats.append(mat)
        z=np.stack(mats);weight=z[:,:,:,0]
        shared=weight.min(0)>0
        count=shared.sum(1)
        p=z[:,:,:,1:]/np.where(weight>0,weight,1)[:,:,:,None]
        h=(p*shared[None,:,:,None]).sum(2)
        ok=h.min((0,2))>0
        for g in (['Wwox',*release]if recipe=='depth'else ['Wwox']):
            j=gg.index(g)
            if not ok[j]:continue
            a=h[:,j,:]
            ratios=a[:,[0]]/a[:,1:]
            r=ratios[0]/ratios[1]
            ctrl=a[0,2]/a[0,1]/(a[1,2]/a[1,1])
            assert np.isclose(r[0]/r[1],ctrl)
            against.append([recipe,g,count[j],*ratios[0],*ratios[1],*r,ctrl])
        if recipe!='depth':continue
        rel=np.isin(np.arange(len(gg)),[gg.index(g)for g in release])
        for tag,j in [('N',1),('S',2)]:
            h1=h[0,ok,0]/h[0,ok,j]/(h[1,ok,0]/h[1,ok,j])
            for group,take in [('panel',rel),('outside',(~rel)&(np.arange(len(gg))!=target))]:
                # Fixed common animal support floors avoid tiny comparisons.
                for n in (10,18):
                    q=h1[(take&(count>=n))[ok]]
                    if q.size:tissue.append([tag,group,n,q.size,*np.quantile(q,[.25,.5,.75]),np.sum(q>1)])
    dump(out/'detected301.tsv','class label gene n umi positive',counts)
    dump(out/'within301.tsv','recipe class gene n litters weight raw_umi W N S W_N W_S S_N',details)
    dump(out/'between301.tsv','recipe perturb mice PV_N PV_S SST_N SST_S quotient_N quotient_S control_ratio',against)
    dump(out/'panel301.tsv','reference group min_mice n q25 median q75 above_one',tissue)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
