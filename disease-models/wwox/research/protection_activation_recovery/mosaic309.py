"""Public comparisons. From the repository root run mosaic309.py UCSC_CACHE OUT.
Reuses common support across guide groups and across detected P17 marker states.
"""
from pathlib import Path
import numpy as np
import sys,json
from mature284 import load,band,weighted,dump
from receptor308 import groups,GENES,ratio
from sharing306 import baseline

def states(out):
    rows=[]
    for key,arms in groups():
        if key[0]!='exc' or key[3]!=1 or key[4]!=500:continue
        def split(k,tag):
            imm,calb,prox,wfs,grik=[k//(1<<j)%2==1 for j in range(5)]
            return dict(all=np.ones_like(prox),prox=prox,other=~prox,
                calb_prox_quiet=calb&prox&~imm,prox_immature=prox&imm,
                wfs_no_prox=wfs&~prox,neither=~wfs&~prox)[tag]
        for tag in ['all','prox','other','calb_prox_quiet','prox_immature','wfs_no_prox','neither']:
            a=[]
            for u,d,w,k in arms:
                b=split(k,tag)
                mass=w[b].sum()
                if mass<=0:break
                p=w[b]/mass
                a.append((mass,int(b.sum()),u[b].sum(0),(p/d[b])@u[b]*1e6,p@(u[b]>0)))
            if len(a)!=2:continue
            u,v=a
            assert np.isclose(u[0],v[0])
            den=GENES.index('GABRG2')
            for j,g in enumerate(GENES):
                r=ratio(v[3][j],u[3][j])
                rel=ratio(r,ratio(v[3][den],u[3][den]))
                if key[1:3]==[2,5] and tag=='all' and g=='GABRD':
                    baseline('P17 delta CPM',r,.3391977,axes=[('control',u[1]),('loss',v[1])],
                        reference_axes=[('control',1300),('loss',1159)],settings=key,reference_settings=['exc',2,5,1,500,868],atol=1e-7)
                rows.append([*key[1:3],tag,g,u[0]*key[-1],u[1],v[1],u[2][j],v[2][j],
                             u[3][j],v[3][j],u[4][j],v[4][j],r,rel])
    dump(out/'states309.tsv','markers bins subset gene weight n_control n_loss control_umi loss_umi control_cpm loss_cpm control_detect loss_detect ratio vs_gamma2',rows)

def screen(cache,out):
    info={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):
        return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,22,30,52,53])
    x,d,mice,lit,tg,gg,pv,col=load(cache,'mosaic309.sha256',select)
    types=code(sub)[col(sub)]
    names='Grin2d Wwox Gabrd Gabra1 Gabra2 Gabra3 Gabra4 Gabra5 Gabrg2 Gabrb2 Gabrb3 Nptn Slc12a5 Gphn Gabbr1 Gabbr2 Atp1a2'.split()
    y=np.column_stack([x[g]for g in names])
    ctl=[gg.index(a)for a in ('Non_target','Safe_target')]
    target=gg.index('Wwox')
    def quant(a,n):
        z=np.zeros(len(tg),int)
        for c in np.unique(types):
            b=types==c;z[b]=band(a[b],n)
        return z
    depth,gu=quant(d,5),quant(col('guideUMIs'),3)
    details=[]
    for recipe in ('depth','guide'):
        for group,mask in [('PV',pv),('SST',types==53),('IT',types<=7),('ET',types==22),('CT',types==30),('Glut',types<52),('bothI',types>=52)]:
            k=mask&np.isin(tg,[*ctl,target])
            keys=[mice[k],types[k],col('batch')[k],depth[k]]
            if recipe=='guide':keys.append(gu[k])
            strata=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(1e6*y[k]/d[k,None],np.ones(k.sum(),bool),tg[k],ctl,strata)
            i=np.flatnonzero(k)[ids]
            assert (tg[i]==target).all()
            b=w[:,None,None]*v; h=b.sum(0); L=lit[i]
            drop=np.stack([b[L!=l].sum(0) for l in np.unique(L)])
            for j,g in enumerate(names):
                for rid,label in [(1,'N'),(2,'S')]:
                    def r(z):return ratio(z[0,j],z[rid,j])
                    def f(z):
                        m=names.index('Gabrg2')
                        return ratio(r(z),ratio(z[0,m],z[rid,m]))
                    def spread(fun):
                        ok=[fun(z)for z in drop if np.isfinite(fun(z))]
                        return [len(ok),min(ok,default=np.nan),max(ok,default=np.nan)]
                    if group=='Glut' and recipe=='guide' and label=='N' and j==0:
                        baseline('Grin2d',r(h),1.1606581,axes=[('weight',w.sum()),('litter',len(drop))],
                            reference_axes=[('weight',335),('litter',8)],settings=[group,recipe,label],reference_settings=['Glut','guide','N'],atol=1e-7)
                    details.append([recipe,group,g,label,w.sum(),len(i),len(np.unique(mice[i])),len(drop),int(y[i,j].sum()),
                         h[0,j]/w.sum(),h[rid,j]/w.sum(),r(h),*spread(r),f(h),*spread(f)])
    dump(out/'mosaic309.tsv','recipe class gene control weight nuclei mice litters molecules cpm control_cpm ratio omitted low high vs_gamma2 valid_rel rel_low rel_high',details)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    states(out); screen(cache,out)
