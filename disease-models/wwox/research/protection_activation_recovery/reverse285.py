"""Public UCSC mosaic. Same 54-gene input as mature284. No individual profiles exported."""
import sys
from pathlib import Path
import numpy as np
from mature284 import load,band,weighted,dump

def main(cache,out):
    summary=[];bytype=[];prop=[]
    for group in ('PV','SST','I','other','E'):
        def choose(ct,pv,sst,raw,match):
            if group=='PV':return ct&pv
            if group=='SST':return ct&sst
            if group=='E':return ct&match('neuron_type','Glut')
            m=ct&match('neuron_type','GABA')
            return m if group=='I' else m&~(pv|sst)
        X,d,mice,lit,tg,gg,pv,col=load(cache,select=choose)
        refs=[gg.index(k)for k in ['Non_target','Safe_target']]
        u=gg.index('Ppargc1a');v=gg.index('Wwox')
        genes='Wwox Syt1 Snap25 Pclo Ppargc1a Pvalb Klf5 Syt2 Cplx1 Gad1 Nefh'.split()
        raw=np.column_stack([X[x]for x in genes])
        y=raw*1e6/d[:,None]
        # Include simple detection, aggregate counts and depth for sensitivity.
        y=np.column_stack([y,raw[:,0]>0,raw[:,0],d,pv])
        for method in ['subclass','no_subclass','guide','composition'] if group in ('I','PV') else ['subclass']:
            if method=='no_subclass' and group=='PV':continue
            if method=='composition' and group=='I':continue
            keys=[mice,col('batch'),band(d,5)]
            if method!='no_subclass':keys.append(col('predicted_subclass'))
            if method=='guide':keys.append(band(col('guideUMIs'),3))
            if method=='composition':
                keys.extend([band(X[g]/d,2)for g in ['Pvalb','Lhx6']])
            _,idx=np.unique(np.column_stack(keys),axis=0,return_inverse=True)
            i,w,r=weighted(y,np.ones_like(pv,bool),tg,refs,idx.ravel())
            wt=np.bincount(tg[i],w,minlength=len(gg))
            sums=np.zeros((len(gg),*r.shape[1:]))
            np.add.at(sums,tg[i],w[:,None,None]*r)
            b=tg[i]==u
            L=np.unique(lit[i[b]])
            omit=np.stack([sums[u]-(w[b,None,None]*(lit[i[b]]==l)[:,None,None]*r[b]).sum(0) for l in L])
            for j,c in [(1,'N'),(2,'S')]:
                def measure(s):
                    with np.errstate(divide='ignore',invalid='ignore'):
                        z=s[:,0]/s[:,j]
                        return np.column_stack([z[:,:11],z[:,0]/np.prod(z[:,1:4],axis=1)**(1/3),z[:,11],z[:,12]/z[:,13],z[:,14]])
                m=measure(sums);k=measure(omit)
                for q,g in enumerate(genes+['relative','detection','pooled','PVshare']):
                    if not np.isfinite(m[u,q]):continue
                    a=k[:,q][np.isfinite(k[:,q])]
                    bytype.append([group,method,c,g,wt[u],len(L),int(sum(raw[i[b],0])),m[u,q],len(a),min(a,default=np.nan),max(a,default=np.nan)])
                    if g in ('Wwox','relative','PVshare'):
                        for lo,hi in [(0.8,1.25),(0.5,2),(0,np.inf)]:
                            take=(wt>=wt[u]*lo)&(wt<=wt[u]*hi)&np.isfinite(m[:,q])&(np.arange(len(gg))!=u)&(np.arange(len(gg))!=v)
                            pool=m[take,q]
                            if not len(pool):continue
                            summary.append([group,method,c,g,lo,wt[u],m[u,q],len(pool),np.sum(pool<=m[u,q]),*np.quantile(pool,[.025,.5,.975])])
            if group=='I' and method=='no_subclass':
                for z in [u,v,gg.index('Esrrg'),gg.index('Mef2c')]:
                    prop.append([gg[z],wt[z],*(sums[z,:,-1]/wt[z])])
        del X,raw,y
    dump(out/'reverse285.tsv','group match reference outcome support litters Wwox_counts fold omittable omit_min omit_max',bytype)
    dump(out/'rarity285.tsv','group match reference outcome lower_support_factor support fold others at_or_below q025 median q975',summary)
    dump(out/'identity285.tsv','perturbation support fraction_PV fraction_non fraction_safe',prop)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
