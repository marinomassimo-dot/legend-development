"""Cross-system anchors and activity controls with a fixed comparison panel."""
from pathlib import Path
import tempfile,sys,gzip
from itertools import combinations
import numpy as np
from split import read,save
import pairtime

GENES='Rgs7bp Rgs7 Gnb5 Gpr158 Rgs6 Rgs9 Rgs11 Kctd12 Kctd16 Adora1 Gabbr1 Gabbr2 Kcnj6 Hcn2 Syn1 Syt1 Snap25 Map2'.split()
PAIRS=[('Rgs7bp','Rgs7'),('Rgs7bp','Gnb5'),('Rgs7bp','Gpr158'),('Rgs7bp','Syn1 Syt1 Snap25 Map2'),
       ('Gpr158','Rgs7'),('Gnb5','Rgs7'),('Adora1','Rgs7'),('Adora1','Syn1 Syt1 Snap25 Map2')]

def ratios(raw):
    for a,b in PAIRS:
        if all(g in raw for g in [a]+b.split()):
            yield a+'/'+b.replace(' ','+'),raw[a]-np.mean([raw[g] for g in b.split()],axis=0)

def relative(y,k):
    log=np.log2(y[y.min(1)>0])
    offset=np.log2(np.median(2**(log-log.mean(1,keepdims=True)),axis=0))
    raw={g:np.log2(y[k[g]])-offset for g in GENES if g in k and min(y[k[g]])>0}
    raw.update(dict(ratios(raw)))
    return raw

def run(cache,out):
    rows=[]
    def report(ac,ko,v):
        for k,r in v.items():
            def delta(mask,omit=-1):
                q=np.arange(len(mask))!=omit
                return r[mask&q].mean()-r[(~mask)&q].mean()
            d=delta(ko)
            others=[delta(ko,i) for i in range(len(ko))]
            alloc=[delta(np.isin(np.arange(len(ko)),c)) for c in combinations(range(len(ko)),int(ko.sum()))]
            rows.append([ac,k,sum(~ko),sum(ko),2**d,2**min(others),2**max(others),len(alloc),sum(abs(t)>=abs(d)-1e-10 for t in alloc)])
    for ac,ko,x in read(Path('.'),GENES):
        raw={g:sum(v for gene,_,v in x.values() if gene==g) for g in GENES}
        z={g:np.log2(v) for g,v in raw.items() if isinstance(v,np.ndarray) and min(v)>0}
        z.update(dict(ratios(z)))
        report(ac,ko,z)
    with gzip.open(next(Path('files/geo/GSE156243').glob('*Salmon*gz')),'rt') as f:
        assert next(f).split()=='gene cko1 cko2 cko3 cko4 cwt1 cwt2'.split()
        raw={r[0]:np.array(r[1:],float) for r in map(str.split,f)}
        all_counts=np.array(list(raw.values())).sum(0)
        z={g:np.log2(raw[g.upper()]*1e6/all_counts) for g in GENES if g.upper() in raw and min(raw[g.upper()])>0}
        z.update(dict(ratios(z)))
        report('156243',np.arange(6)<4,z)
    save(out/'anchors.tsv','gse metric ctrl ko fold low high allocations extreme',rows)
    pairtime.contrasts=relative
    pairtime.GENES=GENES
    with tempfile.TemporaryDirectory(dir=out) as folder:
        pairtime.calc(cache,Path(folder))
        (Path(folder)/'pairtime.tsv').replace(out/'anchors_time.tsv')

if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
