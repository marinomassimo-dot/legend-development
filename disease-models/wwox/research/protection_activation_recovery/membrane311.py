"""Public postnatal guide-label associations. Run membrane311.py UCSC_CACHE OUT.
Nptn is a gene measurement in this screen. No splice assignments.
"""
from pathlib import Path
import numpy as np
import sys,json
from mature284 import load,band,weighted,dump
from receptor308 import ratio
from sharing306 import baseline
REF={'gamma2':'Gabrg2','pump':'Atp1a3 Atp1b1','adhesion':'Ncam1 Ncam2',
    'pmca':'Atp2b1 Atp2b2 Atp2b3 Atp2b4','synapse':'Syt1 Sv2a','inhibitory':'Gad1 Gad2 Slc32a1','auxiliary':'Bsg'}

def screen(cache,out):
    info={v['name']:v for v in json.loads((cache/'dataset.json').read_text())['metaFields']}
    sub='predicted_subclass'
    def code(k):return np.array([int(v[:3]) if v[:3].isdigit() else -1 for v,n in info[k]['valCounts']])
    def select(ct,pv,sst,raw,match):
        return ct&np.isin(code(sub)[raw(sub)],[4,5,6,7,22,30,52,53])
    x,d,mice,lit,tg,gg,pv,col=load(cache,'membrane311.sha256',select)
    types=code(sub)[col(sub)]
    names=list(x)
    y=np.column_stack([x[g]for g in names])
    ctl=[gg.index(a)for a in ('Non_target','Safe_target')]
    target=gg.index('Wwox')
    def quant(a,n):
        z=np.zeros(len(tg),int)
        for c in np.unique(types):
            b=types==c;z[b]=band(a[b],n)
        return z
    depth,gu=quant(d,5),quant(col('guideUMIs'),3)
    details=[];summary=[]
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
            def spread(fn):
                finite=[t for t in map(fn,drop)if np.isfinite(t)]
                return [len(finite),min(finite,default=np.nan),max(finite,default=np.nan)]
            for j,label in [(1,'N'),(2,'S')]:
                def measure(z,name):
                    pos=names.index(name)
                    return ratio(z[0,pos],z[j,pos])
                common=[group,recipe,label,w.sum(),len(i),len(np.unique(mice[i])),len(drop)]
                if common[:3]==['PV','guide','N']:
                    baseline('Nptn',measure(h,'Nptn'),.9371985,axes=[('weight',w.sum())],
                        reference_axes=[('weight',95)],settings=common[:3],reference_settings=['PV','guide','N'],atol=1.e-7)
                for f,g in enumerate(names):
                    obs=lambda z:measure(z,g)
                    details.append([*common,g,int(y[i,f].sum()),h[0,f]/w.sum(),h[j,f]/w.sum(),obs(h),*spread(obs)])
                for panel,genes in REF.items():
                    if group not in ('PV','SST','bothI')and panel=='inhibitory':continue
                    a=[names.index(g) for g in genes.split()]
                    def geo(z):
                        base=z[[0,j]][:,a]
                        if np.min(base)<=0:return np.nan
                        return np.exp(np.mean(np.log(base[0]/base[1])))
                    for g in ('Nptn','Bsg','Gabrg2','Slc12a5','Kcnc1','Gad2'):
                        if g in genes.split()or (group not in ('PV','SST','bothI')and g=='Gad2'):continue
                        adj=lambda z:ratio(measure(z,g),geo(z))
                        summary.append([*common,g,panel,measure(h,g),geo(h),adj(h),*spread(adj)])
    prefix='class recipe control weight nuclei mice litters gene '
    dump(out/'panel311.tsv',prefix+'molecules cpm control_cpm ratio omitted low high',details)
    dump(out/'relative311.tsv',prefix+'panel ratio reference relative omitted low high',summary)
if __name__=='__main__':screen(*map(Path,sys.argv[1:]))
