"""Public Hcar2 follow-up. Exploratory, initiated after the regional signal.
Run python3 receptor244.py OUT from root with cycle 242 inputs.
"""
from pathlib import Path
import sys
import numpy as np
from variant178 import counts, REGIONS, labels
from ph242 import save
import mix179

PANELS = {
    'resident':'P2RY12 TMEM119 CX3CR1 HEXB',
    'myeloid':'ITGAM AIF1 TYROBP CSF1R',
    'neuronal':'SNAP25 SYT1 SYN1 RBFOX3',
    'reactive':'CLEC7A APOE LPL CST7',
}
CHANNELS = 'HCAR2 KCNJ3 KCNJ6 KCNJ11 ABCC8 KCNQ2 KCNQ3 KCNMA1'.split()


def bulk(out):
    names,data = counts()
    rows = []
    for r in REGIONS:
        keep = np.array([s.startswith(r+'_') for s in names])
        ko,_,weights,obs = labels(np.array(names)[keep])
        a = np.log2(data['HCAR2'][keep])
        assert np.isfinite(a).all()
        def effect(v,drop=-1):
            m = np.arange(len(ko))!=drop
            return v[m&ko].mean()-v[m&~ko].mean()
        def report(panel,name,v):
            if v is None:
                rows.append([r,panel,name]+['NA']*6)
                return
            z=a-v
            drops=[effect(z,j) for j in range(len(ko))]
            rows.append([r,panel,name,2**effect(v),2**effect(z),2**min(drops),2**max(drops),
                         2**(weights[obs]@z),2**(np.median(z[ko])-np.median(z[~ko]))])
        report('none','none',np.zeros_like(a))
        for p,genes in PANELS.items():
            raw=np.stack([data[g][keep] for g in genes.split()])
            for g,v in zip(genes.split(),raw):
                report(p,g,np.log2(v) if v.min()>0 else None)
            report(p,'panel',np.log2(raw).mean(0) if raw.min()>0 else None)
    save(out/'hcar244.tsv','region group ref ref_fold relative min_drop max_drop sex_adjusted median_relative',rows)


def nuclear(out):
    mix179.PANEL=CHANNELS
    d,arm,x,h= mix179.read()
    rows=[]
    for group in ['all','Exc','Inh','Astro','Myeloid']:
        use=np.ones(len(d),dtype=bool)
        if group!='all':
            for key,y in h.items():
                use &= (y>=2) if key==group else (y<2)
        for k in [0,1]:
            i = use & (arm==k)
            for name,v in zip(CHANNELS,x[i].T):
                rows.append([group,k,name,i.sum(),(v>0).sum(),v.sum(),float((v/d[i]).mean()*1e6)])
    save(out/'sites244.tsv','group loss gene profiles detected umi mean_cpm',rows)


if __name__=='__main__':
    bulk(Path(sys.argv[1]))
    nuclear(Path(sys.argv[1]))
