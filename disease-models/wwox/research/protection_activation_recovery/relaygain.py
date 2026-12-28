"""Cross-model adrenergic and HCN transcript ratios. Public matrices only."""
from pathlib import Path
import csv,sys,itertools
import numpy as np
from preservation import inputs,effect
cache,out=map(Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
panels={'syn':'SYN1 SNAP25 SYT1 MAP2','struct':'NEFL NEFM TUBB3 RBFOX3'}
ind='HCN1 HCN2 HCN4 PEX5L ADRA1A ADRA1B ADRA2A ADRB1 ADRB2 ADCY1 ADCY5 PDE4D'.split()
pair='HCN2/HCN1 HCN2/HCN4 HCN2/PEX5L ADRB1/ADRA1A ADRB1/ADRA2A ADRB2/ADRA2A'.split()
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
    with (out/('relaygain_'+fn+'.tsv')).open('w') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split())
        for row in data:writer.writerow([round(float(y),6) if isinstance(y,(float,np.floating)) else y for y in row])
