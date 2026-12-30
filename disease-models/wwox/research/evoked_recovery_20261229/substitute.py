"""A two-class mixture bound in healthy, public HNOCA organoid controls.
A row is a sampling stratum. Larger cell numbers do not add independent lineages.
"""
from hnoca import Path,sys,np,load,gene,targets,obtain
from region import tab
def groups(d):
    a=load(d)
    use=lambda k,name:a['@'+k]==a[k].index(name)
    dorsal=use('annot_region_rev2','Dorsal telencephalon')
    ventral=use('annot_region_rev2','Ventral telencephalon')
    neuron=use('annot_level_1','Neuron')
    glu=use('annot_ntt_rev2','NT-VGLUT')
    gaba=use('annot_ntt_rev2','NT-GABA')
    age=a['@organoid_age_days']
    keep=(age>=45)&(age<=180)&use('disease','healthy')&use('suspension_type','cell')&neuron&(dorsal|ventral)&(glu|gaba)
    ids=np.flatnonzero(keep)
    x=np.stack([gene(d,k)[ids] for k in targets],axis=1).astype(float)
    tr=np.expm1(x)
    u=a['@total_counts'][ids]
    rec=tr*u[:,None]/1e6
    cols='publication bio_sample cell_line assay_differentiation assay_type_differentiation assay_sc organoid_age_days'.split()
    design=np.column_stack([a['@'+k][ids] for k in cols])
    keys,grp=np.unique(design,axis=0,return_inverse=True)
    order=np.argsort(grp)
    for h in np.split(order,np.flatnonzero(np.diff(grp[order]))+1):
        p,s,l,pr,kind,tech,t=keys[grp[h[0]]].astype(int)
        study=a['publication'][p].replace(' ','_')
        for area,mask in [('tel',np.ones(len(h),bool)),('dorsal',dorsal[ids[h]]),('ventral',ventral[ids[h]])]:
            sl=h[mask]
            if not len(sl):continue
            g=gaba[ids[sl]].astype(int)
            n=np.bincount(g,minlength=2)
            if min(n)<10:continue
            for bins in [1,5]:
                q=np.searchsorted(np.quantile(u[sl],np.arange(1,bins)/bins),u[sl])
                sz=np.bincount(q*2+g,minlength=2*bins).reshape(-1,2)
                w=sz.min(1)[q]/sz[q,g]
                count=sz.min(1).sum()
                if count<10:continue
                wt=np.stack([w*(g==j) for j in [0,1]])
                assert np.allclose(wt.sum(1),[count]*2)
                r=rec[sl][w>0]
                r=r[r>0]
                fit=(np.abs(r-np.round(r))<.002).mean() if len(r) else 0
                name=[study,grp[h[0]],l,kind,int(a['assay_differentiation'][pr].startswith('Lancaster')),tech,t,area,bins,*n,count,fit]
                yield name,wt@(x[sl]>0)/count,wt@tr[sl]/count
def metrics(m):
    # GABA compared with glutamatergic, with symbols in hnoca.targets order.
    return np.array([m[1,j]/m[0,j] if m[0,j]>0 else np.nan for j in range(len(targets))])
def main(d,out):
    obtain(d)
    data=list(groups(d))
    raw=[]
    for row,h,m in data:
        for unit,x in [('detect',h),('cpm',m)]:
            v=metrics(x)
            ratio=v[1]/v[0] if v[0]>0 else np.nan
            raw.append(row+[unit,*x[0,:2],*x[1,:2],ratio,*v])
    tab(out/'subtypes.tsv','study stratum line_code guided_code lancaster assay_code age area bins n_glu n_gaba matched integer_fit unit glu8 glu10 gaba8 gaba10 quotient '+' '.join(targets),raw)
    summary=[]
    for area in ('tel','dorsal','ventral'):
        for bins in [1,5]:
            for age in [0,1]:
                for cutoff in [10,30,60]:
                    for scope in ['all','unguided','Lancaster','outside_Kanton','10x']:
                        sel=[(row,x,y) for row,x,y in data if row[7]==area and row[8]==bins and row[11]>=cutoff and (age or 75<=row[6]<=135)
                             and {'all':True,'unguided':row[3]==1,'Lancaster':row[4]==1,'outside_Kanton':'Kanton' not in row[0],
                                  '10x':row[5] in (0,1,6) and row[12]>.99}[scope]]
                        stats=[area,bins,'45_180' if age else '75_135',cutoff,scope,len(sel),len(set(k[0][0] for k in sel)),len(set(k[0][2] for k in sel)),sum(k[0][11] for k in sel)]
                        for idx in [1,2]:
                            active=[z for z in sel if idx==1 or z[0][12]>.99]
                            study=sorted(set(z[0][0] for z in active))
                            ms=[z[idx] for z in active]
                            ok=[a for a in ms if np.min(a[:,:2])>0]
                            same=[a for a in ok if a[1,0]>a[0,0] and a[1,1]<a[0,1]]
                            quotient=lambda a:(a[1,1]/a[1,0])/(a[0,1]/a[0,0])
                            mean=[np.mean([z[idx] for z in active if z[0][0]==s],axis=0) for s in study]
                            v=metrics(np.mean(mean,axis=0)) if mean else np.full(len(targets),np.nan)
                            summary.append(stats+[['detect','cpm'][idx-1],len(active),len(mean),len(ok),len(same),
                                sum(quotient(a)<=.445 for a in ok),sum(quotient(a)<=.445 for a in same),
                                np.median([quotient(a) for a in ok]) if ok else np.nan,
                                v[1]/v[0] if v[0]>0 else np.nan,*v])
    tab(out/'substitution.tsv','area bins age cutoff scope strata studies line_codes weight unit usable studies_used positive both_signs ceiling both_ceiling median equal_study '+' '.join(targets),summary)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
