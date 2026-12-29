"""Aggregate public Wwox models. See plan251.md before reading directions.
Run python3 transfer251.py OUT from root. No smoothing, imputation or sample extrapolation.
"""
import numpy as np
from pathlib import Path
import junction215 as j
from covary245 import logcenter
import mix179 as pools
from interaction249 import dump
import sys
TARGETS='KCNQ5 GPX1 GSS GCLC GCLM GSR KCNQ2 KCNQ3 HCN1 HCN2 KCNJ4 KCNJ6 KCNJ11 ABCC8 ATP1A3 ATP1A2 KCNJ10 SLC4A4 GJA1 GJB6 CHRM1 PVALB SST VIP'.split()
REFS={'GABA':'GAD1 GAD2 SLC32A1','neuron':'SYN1 SNAP25 SYT1 MAP2','astro':'AQP4 ALDH1L1 SOX9 HEPACAM'}
genes=TARGETS+sum((v.split()for v in REFS.values()),[])
def fold(v,ctrl):
    if not np.isfinite(v).all():return [np.nan]*3
    k=np.arange(len(v))
    def f(i):
        ok=(k!=i)
        return 2**(v[ok&~ctrl].mean()-v[ok&ctrl].mean())
    loo=[f(i)for i in k]
    return [f(-1),min(loo),max(loo)]
def tissue(out):
    old=j.genes
    j.genes=genes
    rows=[]
    try:
        for model,layer,x,c,allrows,q,k in j.datasets():
            with np.errstate(divide='ignore',invalid='ignore'):
                lg={g:np.log2(t)for g,t in x.items()}
                refs={'raw':np.zeros(len(c)),'median':logcenter(allrows)}
                for ref,panel in REFS.items():
                    refs[ref]=np.mean([lg[h] for h in panel.split()],axis=0)
                for gene in TARGETS:
                    for ref,v in refs.items():
                        vv=lg[gene]-v
                        vals=fold(vv,c)
                        sex=2**(q[k]@vv) if q is not None and np.isfinite(vv).all() else np.nan
                        rows.append([model,layer,gene,ref,c.sum(),(~c).sum(),min(x[gene]),*vals,sex])
    finally:j.genes=old
    dump(out/'tissue251.tsv','model layer gene ref ctrl loss min_input fold omit_min omit_max sex_balanced',rows)
def pooled(out):
    old=pools.PANEL
    pools.PANEL=TARGETS
    try:d,a,x,h=pools.read()
    finally:pools.PANEL=old
    q=1e6*x/d[:,None]
    rows=[]
    for group in ['Inh','Exc','Astro']:
        for min_hits in [2,3]:
            ok=(h[group]>=min_hits)&(np.stack([hits for v,hits in h.items()if v!=group]).max(0)<2)
            for name in ['class','Pvalb_detected','Sst_detected','neither']:
                if group!='Inh'and name!='class':continue
                pick=ok.copy()
                if name=='Pvalb_detected':pick&=x[:,TARGETS.index('PVALB')]>0
                if name=='Sst_detected':pick&=x[:,TARGETS.index('SST')]>0
                if name=='neither':pick&=(x[:,TARGETS.index('PVALB')]+x[:,TARGETS.index('SST')])==0
                for nbin in [1,5,10]:
                    if not pick.any():continue
                    bins=np.searchsorted(np.quantile(d[pick],np.arange(1,nbin)/nbin),d)
                    raw=np.zeros((2,len(TARGETS)));weight=0
                    avg=np.zeros_like(raw)
                    size=[0,0]
                    for s in np.unique(bins[pick]):
                        both=[np.flatnonzero(pick&(a==i)&(bins==s))for i in [0,1]]
                        w=min(map(len,both))
                        if not w:continue
                        weight+=w
                        for i,ix in enumerate(both):
                            raw[i]+=x[ix].sum(0)
                            avg[i]+=w*q[ix].mean(0)
                            size[i]+=len(ix)
                    if weight:avg/=weight
                    for i,g in enumerate(TARGETS):
                        rows.append([group,min_hits,name,nbin,g,(pick&(a==0)).sum(),(pick&(a==1)).sum(),*size,weight,*raw[:,i],
                                     *avg[:,i],avg[1,i]/avg[0,i]if avg[0,i]>0 else np.nan])
    dump(out/'nuclei251.tsv','group hits label bins gene control_all loss_all control loss weight molecules_C molecules_K cpm_C cpm_K ratio',rows)
if __name__=='__main__':
    dest=Path(sys.argv[1])
    tissue(dest);pooled(dest)
