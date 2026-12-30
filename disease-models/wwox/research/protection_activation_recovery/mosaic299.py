"""Public mouse only. Run mosaic299.py CACHE OUT with the same cache as mature284."""
from pathlib import Path
import numpy as np
from branch276 import design,pinned
from mature284 import load,band,weighted,contrast,dump
import sys

def main(cache,out):
    d=[]
    refs={'I':'GAD1 GAD2 SLC32A1','E':'SLC17A7 CAMK2A SATB2','PV':'PVALB','V':'SV2A SYT1','fast':'KCNC1 KCNC2 CPLX1','other':'SYT2','none':''}
    for model,c,j in design(pinned()[1],['SYT7',*' '.join(refs.values()).split()]):
        def coding(g):
            return sum((u[-1]for u in j.values()if u[0]==g and u[1]=='protein_coding'),np.zeros(len(c)))
        for ref,keys in refs.items():
            r=coding('SYT7')
            if keys:r=r/np.exp(np.mean([np.log(coding(k))for k in keys.split()],axis=0))
            assert np.min(r)>0 and np.isfinite(r).all()
            delta=lambda k:np.exp(np.log(r[k&~c]).mean()-np.log(r[k&c]).mean())
            sub=[delta(k)for k in ~np.eye(len(c),dtype=bool)]
            d.append([model,ref,delta(np.ones(len(c),bool)),min(sub),max(sub)])
    dump(out/'deletion299.tsv','panel ref ratio omit_min omit_max',d)
    x,depth,mice,lit,tg,gg,pv,col=load(cache,'sensor299.sha256')
    genes=list(x);y=np.column_stack(list(x.values()))
    ctrls=[gg.index(k)for k in ['Non_target','Safe_target']]
    detail=[]
    for group,mask in [('PV',pv),('SST',~pv)]:
        for recipe in ('depth','subset','state'):
            use=mask.copy()
            if recipe!='depth':use&=np.isin(tg,[*ctrls,gg.index('Wwox')])
            def ranks(a,n):
                z=np.zeros(len(tg),int);z[use]=band(a[use],n);return z
            keys=[mice,col('batch'),ranks(depth,5)]
            if recipe=='state':keys.extend([ranks(x['Pvalb']/depth,2),ranks(x['Gad1']/depth,2)])
            code=np.unique(np.column_stack(keys),axis=0,return_inverse=True)[1].ravel()
            idx,w,v=weighted(y*1e6/depth[:,None],use,tg,ctrls,code)
            detail.extend(contrast(y,tg,gg,idx,w,v,lit,genes,group+'_'+recipe,['Wwox']))
    dump(out/'guide299.tsv','subset perturbation gene reference weight litters raw_umi mean_guide mean_reference ratio omit_min omit_max',detail)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
