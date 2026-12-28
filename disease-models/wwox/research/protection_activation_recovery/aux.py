"""Descriptive within-class comparisons of public mouse GSE158684. Run from repository root with OUT."""
import sys, csv
from pathlib import Path
import numpy as np
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axonal_reserve_20261225'))
import astrostate

out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
genes='CACNG8 CACNG2 CNIH2 CNIH3 GSG1L SHISA6 SHISA9 PRRT1 GRIA1 GRIA2 GRIA3 GRIA4 NPTX2 NPTXR NPTN IQSEC2 DLG4 PVALB KCNC1'.split()
labels='DCX SOX11 CALB1 PROX1 WFS1 GRIK4 LHX6 SST VIP'.split()
astrostate.PANEL=sorted(set(genes+labels+astrostate.PANEL))
r,paths,d,x,a=astrostate.read()
assert all(g in x for g in genes+labels)
def marks(s):return np.stack([x[g]>0 for g in s.split()],1)
bits={k:marks(v) for k,v in r.CLASSES.items()}
multi=sum((b.sum(1)>=2).astype(int) for b in bits.values())>1
rows=[];joint=[]
for k in ['exc','inh']:
    b=bits[k]
    state=np.c_[marks('DCX SOX11').any(1),marks('CALB1 PROX1 WFS1 GRIK4' if k=='exc' else 'LHX6 SST VIP')]
    for minhits in [2,3]:
        valid=(b.sum(1)>=minhits)&~multi&(d>=500)
        if not valid.any():continue
        depth=np.searchsorted(np.quantile(d[valid],np.arange(1,10)/10),d)
        for policy in ['all','depth','state']:
            bins=defaultdict(lambda:[[],[]])
            for i in np.flatnonzero(valid):
                h=() if policy=='all' else (depth[i],) if policy=='depth' else (depth[i],*b[i],*state[i])
                bins[h][a[i]].append(i)
            support=[pair for pair in bins.values() if all(pair)]
            if not support:continue
            w=np.array([min(map(len,pair)) for pair in support])
            take=[np.concatenate([pair[arm] for pair in support]) for arm in [0,1]]
            prefix=[k,minhits,policy,sum(w),*map(len,take)]
            def mean(v,arm):
                return np.average([v[pair[arm]].mean() for pair in support],weights=w)
            for g in genes:
                cc=[mean(x[g]*1.e6/d,t) for t in (0,1)]
                rows.append(prefix+[g,*[int(x[g][i].sum()) for i in take],*cc,cc[1]/cc[0] if cc[0]>0 else 'NA'])
            for g in ['CACNG2','CNIH2','GRIA1','GRIA2','GRIA4','PVALB']:
                y=x['CACNG8']>0;z=x[g]>0
                for arm,idx in enumerate(take):
                    expected=sum(y[p[arm]].mean()*z[p[arm]].sum() for p in support)
                    joint.append(prefix+[g,arm,sum(y[idx]),sum(z[idx]),sum(y[idx]&z[idx]),expected])
for fn,fields,data in [('means','gene umi_c umi_k mean_c_cpm mean_k_cpm relative',rows),
                       ('overlap','partner arm n_Cacng8 n_partner both expected_independent_detection',joint)]:
    with (out/('aux_'+fn+'.tsv')).open('w') as stream:
        writer=csv.writer(stream,delimiter='\t',lineterminator='\n')
        writer.writerow(('class required strata weight ctrl ko '+fields).split())
        for row in data:writer.writerow([round(float(y),6) if isinstance(y,(float,np.floating)) else y for y in row])
