"""Public WWOX cohorts. Run python3 covary245.py OUT from root.
Pinned inputs and symbol handling from cycles 176 and 178.
"""
import sys

if __name__ == "__main__" and any(arg in ("-h", "--help") for arg in sys.argv[1:]):
    print(__doc__)
    raise SystemExit(0)

import csv, gzip
from pathlib import Path
import numpy as np
from variant178 import counts, REGIONS, labels, PATH
from tissue176 import readtissue
from ph242 import save

A='ALDH1L1 GLUL AQP4 SOX9'.split()
B='ALDOC GJA1 SLC1A3 SLC1A2 ATP1A2'.split()
B.remove('GJA1')
others='HCAR2 CLEC7A APOE LPL CST7 AIF1 ITGAM TYROBP P2RY12 CX3CR1 SLC4A4 GJA1 GJB6'.split()

def logcenter(raw):
    a=np.log2(raw[(raw>0).all(1)])
    return np.median(a-a.mean(1,keepdims=True),0)

def corr(x,y):
    if min(x.std(),y.std())<1.e-10:return np.nan
    return np.corrcoef(x,y)[0,1]

def residual(x,m):
    return x-np.where(m,x[m].mean(),x[~m].mean())

def test(x,y,m):
    a,b=residual(x,m),residual(y,m)
    rank=lambda v:v.argsort(kind='stable').argsort().astype(float)
    drops=[]
    for i in range(len(x)):
        s=np.arange(len(x))!=i
        drops.append(corr(residual(x[s],m[s]),residual(y[s],m[s])))
    return [corr(x,y),corr(a,b),corr(rank(a),rank(b)),corr(x[~m],y[~m]),corr(x[m],y[m]),min(drops),max(drops)]

def run(out):
    names,data=counts()
    with gzip.open(PATH,'rt')as f:
        it=csv.reader(f,delimiter='\t')
        assert next(it)[2:]==names
        total=np.sum(np.array([r[2:] for r in it],float),axis=0)
    rows=[];cross=[];rel=[];context=[]
    for r in REGIONS:
        keep=np.array([s.startswith(r+'_')for s in names])
        ko,sex,w,k=labels(np.array(names)[keep])
        raw={g:a[keep] for g,a in data.items() if min(a[keep])>0}
        y=np.log2(np.array(list(raw.values())))
        center=logcenter(np.array(list(raw.values())))
        def fold(a):return a[...,ko].mean(-1)-a[...,~ko].mean(-1)
        for g in others:
            if g not in raw:continue
            u=np.log2(raw[g])
            m=u-center
            v=fold(m)
            nneigh=np.argsort(abs(y.mean(1)-u.mean()),kind='stable')
            ids=[j for j in nneigh[:101] if list(raw)[j]!=g][:100]
            pos=fold(y[ids]-center)>=v-1.e-9
            rows.append([r,g,raw[g][~ko].min(),raw[g][~ko].max(),raw[g][ko].min(),raw[g][ko].max(),
                2**fold(u),2**fold(u-np.log2(total[keep])),2**v,2**(w[k]@m),
                int((abs(w@m)>=abs(w[k]@m)-1.e-10).sum()),len(w),int(pos.sum())])
        x=np.log2(raw['SLC4A4']);z=np.log2(raw['GJA1'])
        panel=lambda genes:np.mean([np.log2(raw[g]) for g in genes],axis=0)
        a,b=panel(A),panel(B)
        for label,j,h in [('size',center,center),('shared-a',a,a),('shared-b',b,b),('split-ab',a,b),('split-ba',b,a)]:
            rel.append([r,label]+test(x-j,z-h,ko))
        reactive=panel('CLEC7A APOE LPL CST7'.split()) if all(g in raw for g in 'CLEC7A APOE LPL CST7'.split()) else None
        if reactive is not None:
            context.append([r,'reactive']+test(np.log2(raw['HCAR2'])-center,reactive-center,ko))
    save(out/'target245.tsv','region gene ctl_min ctl_max mut_min mut_max raw library median sex_matched allocations_ge all_allocations matched_ge_100',rows)
    cols='region panel pooled within rank_within control mutant within_leave_min within_leave_max'
    save(out/'within245.tsv',cols,rel)
    save(out/'reactive245.tsv',cols,context)
    for study,method,t,ctrl,mat in readtissue(others+['GPR109A','NIACR1','PUMA-G']):
        size=logcenter(mat)
        for g,a in t.items():
            fold='NA'
            if min(a)>0:
                x=np.log2(a)-size
                fold=2**(x[~ctrl].mean()-x[ctrl].mean())
            cross.append([study,method,g,ctrl.sum(),(~ctrl).sum(),(a[ctrl]>0).sum(),(a[~ctrl]>0).sum(),a[ctrl].mean(),a[~ctrl].mean(),fold])
    save(out/'replicate245.tsv','cohort scale gene n_ctl n_mut ctl_nonzero mut_nonzero mean_ctl mean_mut median_reference',cross)
if __name__=='__main__':run(Path(sys.argv[1]))
