"""Cross-model transfer of paired directions. Existing public GEO checksums."""
from pathlib import Path
import sys
import numpy as np
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axonal_reserve_20261225'))
import transition
from pv_transfer import save

GENES='Nptx1 Nptx2 Nptxr Arc Fos Egr1 Npas4 Slc12a5 Slc12a2 Syn1 Syt1 Snap25 Map2 Rbfox3 Slc17a7 Camk2a Gad1 Gad2 Slc32a1 Sst Pvalb Wwox'.split()


def contrasts(y,k):
    log=np.log2(y[y.min(1)>0])
    offset=np.log2(np.median(2**(log-log.mean(1,keepdims=True)),axis=0))
    def pool(keys):
        return np.log2(sum(y[k[g]] for g in keys.split()))
    raw={g:np.log2(y[k[g]])-offset for g in GENES if g in k and min(y[k[g]])>0}
    for a,b in [('Nptx2','Arc'),('Nptx2','Egr1'),('Nptx2','Fos'),('Nptx2','Nptxr'),
                ('Nptx2','Arc Egr1 Fos'),('Nptx2','Syn1 Syt1 Snap25'),
                ('Slc12a5','Syn1 Syt1 Snap25'),('Slc12a5','Map2 Rbfox3'),
                ('Slc12a5','Slc12a2'),('Slc32a1','Gad1 Gad2')]:
        if all(g in raw for g in (a+' '+b).split()):
            raw[a+'/'+b.replace(' ','+')]=pool(a)-pool(b)
    return raw


def calc(path,out):
    assert list(transition.inputs(path))==(transition.D/'transition.sha256').read_text().splitlines()
    transition.PANEL=GENES
    km={}
    rows=[]
    for f in transition.FILES:
        study=f.split('_')[0]
        for group,y,ko,k,sex in transition.read(path,study,km):
            strata=[np.ones(len(ko),bool)] if sex is None else [sex==s for s in ('M','F')]
            def coef(v,q):
                z=[]
                for s in strata:
                    p=q&s&v
                    c=q&s&~v
                    if not (p.any() and c.any()):return None
                    z.append(p/p.sum()-c/c.sum())
                return np.mean(z,axis=0)
            full=np.ones_like(ko)
            choices=[]
            for ids in combinations(range(len(ko)),int(ko.sum())):
                z=np.isin(np.arange(len(ko)),ids)
                if all(sum(s&z)==sum(s&ko) for s in strata):choices.append(coef(z,full))
            loo=[]
            for i in range(len(ko)):
                q=np.arange(len(ko))!=i
                if coef(ko,q) is None:continue
                loo.append((coef(ko,q),contrasts(y[:,q],k),q))
            for metric,v in contrasts(y,k).items():
                a=coef(ko,full)@v
                b=np.stack(choices)@v
                om=[2**(c[q]@e[metric]) for c,e,q in loo]
                means=[2**(v[s&ko].mean()-v[s&~ko].mean()) for s in strata]
                rows.append([study,group,metric,int((~ko).sum()),int(ko.sum()),2**a,min(om),max(om),
                             len(b),int(sum(abs(b)>=abs(a)-1e-10)),min(means),max(means)])
    save(out/'pairtime.tsv','study region metric n_control n_other fold low high allocations tail stratum_min stratum_max',rows)


if __name__=='__main__':
    calc(*map(Path,sys.argv[1:]))
