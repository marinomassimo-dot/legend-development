"""Public mouse matched nuclear context in the whole-brain perturbation collection.
Run node290.py UCSC_CACHE OUT with helper from mature284.py. One family across all guide variants.
"""
from pathlib import Path
import numpy as np
from mature284 import load,band,weighted,dump,sys

def evaluate(cache,out):
    x,d,mice,lit,tg,gg,pv,col=load(cache,'node290.sha256')
    x.update(HCN=x['Hcn1']+x['Hcn2'],Kv3=x['Kcnc1']+x['Kcnc2'])
    genes=list(x)
    ctrl=[gg.index(k)for k in ['Non_target','Safe_target']]
    table=[]
    raw=np.column_stack(list(x.values()))
    cpm=raw*1e6/d[:,None]
    for name,pick in [('PV',pv),('SST',~pv)]:
        use=pick&np.isin(tg,ctrl+[gg.index('Wwox')])
        def quant(z,n):
            v=np.zeros(len(d),int);v[use]=band(z[use],n);return v
        common=[mice,col('batch'),quant(d,5)]
        for adj,flags in [('depth',[]),('burden',[quant(col('guideUMIs'),3)]),('state',[quant(x['Lhx6']/d,2),quant(x['Gad1']/d,2)])]:
            _,idx=np.unique(np.column_stack(common+flags),axis=0,return_inverse=True)
            i,w,v=weighted(cpm,use,tg,ctrl,idx.ravel())
            assert (tg[i]==gg.index('Wwox')).all()
            litters=np.unique(lit[i])
            h=np.array([(w[:,None,None]*(lit[i]==l)[:,None,None]*v).sum(0) for l in litters])
            a=h.sum(0);left=a-h
            for ref,den in [('absolute_cpm',np.ones_like(a[:,0])),('HCN',a[:,genes.index('HCN')])]:
                d0=np.ones_like(left[:,:,0]) if ref=='absolute_cpm' else left[:,:,genes.index('HCN')]
                z=a/den[:,None];zz=left/d0[:,:,None]
                for j,label in [(1,'N'),(2,'S')]:
                    for k,g in enumerate(genes):
                        if z[j,k]<=0:continue
                        values=zz[zz[:,j,k]>0,:,k]
                        ratios=values[:,0]/values[:,j]
                        table.append([name,adj,ref,label,g,len(i),w.sum(),len(litters),int(raw[i,k].sum()),z[0,k]/z[j,k],min(ratios,default=np.nan),max(ratios,default=np.nan)])
    dump(out/'node290.tsv','line design denominator reference gene targeted weight litters raw_umi ratio min_litter_drop max_litter_drop',table)
if __name__=='__main__':evaluate(*map(Path,sys.argv[1:]))
