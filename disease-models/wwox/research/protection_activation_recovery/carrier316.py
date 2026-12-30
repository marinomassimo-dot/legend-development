"""Public mosaic. Run carrier316.py UCSC_CACHE OUT with mature284.py inputs and pinned extensions.
Only aggregate outputs. Guide assignment measures association, not confirmed cell-autonomous loss.
"""
import numpy as np
from pathlib import Path
import csv,sys
from mature284 import load,band,weighted,dump
from receptor308 import ratio,baseline,coverage,HERE
TAGS='Slc1a1 Slc38a1 Slc38a2 Slc6a1 Slc6a11 Slc1a2 Adora1 Gad2 Slc17a7 Slc32a1 Slc12a5 Nptn Gls Glul Gls2 Slc38a3 Abat Gphn Hcn2 Kcnc1 Kcnj11 Kcnq2 Gja1 Bsg Atp1a3 Gabrg2 Gabrb2 Slc7a11'.split()
TARGETS='Slc1a1 Slc38a1 Slc38a2 Slc6a1 Slc6a11 Slc1a2 Adora1'.split()
EXTRA='Aldh1l1 Aqp4 Pecam1 Kdr Pdgfrb'.split()
def screen(cache,out):
    x,d,mice,lit,tg,gg,pv,col=load(cache,'uptake316.sha256')
    y=np.column_stack([x[g]for g in TAGS])
    mask=sum((x[g]>0).astype(int)for g in EXTRA)
    ctrl=[gg.index(n)for n in ('Non_target','Safe_target')]
    loss=gg.index('Wwox')
    refs={(u['class'],u['recipe'],u['control'],u['gene']):u for u in csv.DictReader(open(HERE/'panel311.tsv'),delimiter='\t')
          if u['class']in('PV','SST')and u['gene']in ['Gad2','Nptn','Slc12a5','Kcnc1']}
    seen=[];table=[];pairs=[]
    for rule in ['guide','depth','clean','cleaner']:
        by={}
        for name,allcells in [('PV',pv),('SST',~pv)]:
            k=allcells&np.isin(tg,[*ctrl,loss])
            if rule=='clean':k&=mask<2
            if rule=='cleaner':k&=mask==0
            keys=[mice[k],col('batch')[k],np.searchsorted(np.quantile(d[allcells],np.arange(1,5)/5),d[k])]
            g=col('guideUMIs')
            if rule!='depth':keys.append(np.searchsorted(np.quantile(g[allcells],[1/3,2/3]),g[k]))
            s=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            ids,w,v=weighted(y[k]*1e6/d[k,None],np.ones(k.sum(),bool),tg[k],ctrl,s)
            i=np.flatnonzero(k)[ids]
            assert np.all(tg[i]==loss)
            h=(w[:,None,None]*v).sum(0)
            sub=np.zeros((int(mice.max())+1,3,len(TAGS)))
            for a in np.unique(mice[i]):
                j=mice[i]==a
                sub[a]=(w[j,None,None]*v[j]).sum(0)/w[j].sum()
            by[name]=(np.unique(mice[i]),sub)
            for R,key in [(1,'N'),(2,'S')]:
                for t,gene in enumerate(TAGS):
                    r=ratio(h[0,t],h[R,t])
                    sig=(name,rule,key,gene)
                    if sig in refs:
                        old=refs[sig]
                        baseline(gene,r,float(old['ratio']),axes=[('weight',w.sum()),('nuclei',len(i))],
                           reference_axes=[('weight',float(old['weight'])),('nuclei',int(old['nuclei']))],
                           settings=sig,reference_settings=(old['class'],old['recipe'],old['control'],old['gene']),atol=6e-8)
                        seen.append(sig)
                    table.append([*sig,w.sum(),len(i),len(np.unique(mice[i])),len(np.unique(lit[i])),
                         y[i,t].sum(),(y[i,t]>0).sum(),h[0,t]/w.sum(),h[R,t]/w.sum(),r])
        same=np.intersect1d(by['PV'][0],by['SST'][0])
        lm=np.array([lit[np.flatnonzero(mice==a)[0]]for a in same])
        for R,key in [(1,'N'),(2,'S')]:
            for g in TARGETS:
                def measure(a):
                    m=[by[label][1][a][:,[0,R],TAGS.index(g)].mean(0)for label in ['PV','SST']]
                    f=[ratio(*t) for t in m]
                    return [*f,ratio(*f)]
                result=measure(same)
                drop=[measure(same[lm!=l])[-1]for l in np.unique(lm)]
                ok=[z for z in drop if np.isfinite(z)]
                pairs.append([rule,key,g,len(same),len(np.unique(lm)),*result,len(ok),min(ok,default=np.nan),max(ok,default=np.nan)])
    assert coverage('panel311',refs,seen,required=['weight','nuclei','ratio'],available=next(iter(refs.values())))['status']=='complete'
    dump(out/'carrier316.tsv','subclass rule control gene weight n mice litters reads detected cpm ref_cpm fold',table)
    dump(out/'paired316.tsv','rule control gene mice litters pv sst relative valid_litter_drops min_drop max_drop',pairs)
if __name__=='__main__':screen(*map(Path,sys.argv[1:]))
