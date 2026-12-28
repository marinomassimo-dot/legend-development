"""Cross-model GABA supply and uptake transcript ratios. Public matrices only."""
from pathlib import Path
import csv,sys,itertools
import numpy as np
from preservation import inputs,effect
cache,out=map(Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
panels={'syn':'SYN1 SNAP25 SYT1 MAP2','exc':'SLC17A7 CAMK2A SATB2','inh':'GAD1 GAD2 SLC32A1',
        'fast':'PVALB KCNC1 KCNC2','astro':'ALDH1L1 SOX9 HEPACAM','mature':'SLC1A2 KCNJ10 SLC4A4'}
ind='MAOB BEST1 ABAT ALDH5A1 GABRA5 GABRD GABRA4 GABRA1 GABRG2 SLC6A1 SLC6A11 SLC6A13 SLC6A12 GAD1 GAD2 SLC32A1 GLUL SLC38A3 SLC38A1 ADORA1 ADK ADORA2A SLC29A1 SLC29A2 NT5E'.split()
pair='SLC6A11/SLC6A1 GABRA5/GABRA1 GABRD/GABRG2 MAOB/ABAT SLC38A3/GLUL'.split()
summary=[];missing=[]
for m,x,g,k,s in inputs(cache):
    def ok(t):return t in g and x[g.index(t)].min()>0
    def val(t):return np.log2(x[g.index(t)])
    for name in pair+[a+'/'+b for b in panels for a in ind]:
        a,b=name.split('/')
        rr=panels.get(b,b).split()
        if a in rr:continue
        absent=[t for t in [a]+rr if not ok(t)]
        if absent:
            missing.append([m,name,','.join(absent)])
            continue
        z=val(a)-np.mean([val(t) for t in rr],axis=0)
        fold,lo,hi,n,un=effect(z,k,s)
        rows=[np.flatnonzero(s==h) for h in np.unique(s)]
        perms=itertools.product(*(itertools.combinations(ix,int(k[ix].sum())) for ix in rows))
        tail=total=0
        for perm in perms:
            kk=np.isin(np.arange(len(z)),sum(perm,()))
            contrast=np.mean([z[r[kk[r]]].mean()-z[r[~kk[r]]].mean() for r in rows])
            tail+=int(abs(contrast)>=abs(np.log2(fold))-1e-10)
            total+=1
        summary.append([m,name,int(sum(~k)),int(sum(k)),fold,lo,hi,int(n),un,tail,total])
for fn,header,data in [('ratios','model contrast ctrl loss fold omit_min omit_max valid_omissions unbalanced tail allocations',summary),('missing','model contrast absent_or_nonpositive',missing)]:
    with (out/('tonic_'+fn+'.tsv')).open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split())
        for row in data:writer.writerow([round(float(y),6) if isinstance(y,(float,np.floating)) else y for y in row])
