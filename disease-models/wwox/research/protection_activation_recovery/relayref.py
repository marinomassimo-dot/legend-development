"""HCN RNA, regional interaction by shared mouse tags and marker sensitivity.
From this directory run python3 relayref.py CACHE OUT with preservation.sha256 inputs.
"""
import csv,itertools,gzip,sys
from pathlib import Path
import numpy as np
from preservation import inputs,effect
cache,out=map(Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
with gzip.open(cache/'GSE215425_processed_data.csv.gz','rt') as f:
    ids=next(csv.reader(f,delimiter='\t'))[2:]
summary=[]
paired=[]
low=[]
features='HCN1 HCN2 HCN4 PEX5L ADRA1A ADRA2A ADRB1 ADRB2'.split()
gl=['HCN2/HCN4','HCN2/HCN1']
def stats(z,k,s):
    value=effect(z,k,s)
    ix=[np.where(s==a)[0] for a in np.unique(s)]
    alles=itertools.product(*(itertools.combinations(a,k[a].sum()) for a in ix))
    tail=total=0
    for picks in alles:
        t=np.isin(np.arange(len(z)),sum(picks,()))
        d=np.mean([z[r[t[r]]].mean()-z[r[~t[r]]].mean() for r in ix])
        total+=1
        tail+=int(abs(d)>=abs(np.log2(value[0]))-1e-10)
    return [*value,tail,total]
regions={}
for m,x,g,k,s in inputs(cache):
    mat=np.log2(x[x.min(axis=1)>0])
    offset=np.log2(np.median(2**(mat-mat.mean(1,keepdims=True)),axis=0))
    def available(t):return t in g and x[g.index(t)].min()>0
    def y(t):return np.log2(x[g.index(t)])-offset
    tests={t:[t] for t in features}
    for st in gl:
        tests[st]=st.split('/')
    for label,ls in tests.items():
        if not all(map(available,ls)):
            low.append([m,label,','.join(t for t in ls if not available(t))])
            continue
        z=y(ls[0])-(np.mean([y(t) for t in ls[1:]],axis=0) if len(ls)>1 else 0)
        summary.append([m,label,*stats(z,k,s),min(x[g.index(t)].min() for t in ls)])
    if m.startswith('P_'):
        tags=[u.rsplit('_',1)[-1] for u in ids if u.startswith(m[2:]+'_')]
        assert len(set(tags))==len(tags)==len(k)
        regions[m]={tag:(int(a),int(b),c,d) for tag,a,b,c,d in zip(tags,k,s,y('HCN2'),y('HCN4'))}
cb=regions['P_CB']
tags=sorted(cb)
k=np.array([cb[t][0] for t in tags],bool)
s=np.array([cb[t][1] for t in tags])
contrasts={}
for r,v in regions.items():
    assert all(v[t][:2]==cb[t][:2] for t in tags)
    x,y=np.array([v[t][2:] for t in tags]).T
    contrasts[r]=np.array([x,y,x-y])
a=contrasts.pop('P_CB')
contrasts['forebrain']=np.mean(list(contrasts.values()),axis=0)
for r,b in contrasts.items():
    for lab,z in zip(['HCN2','HCN4','HCN2/HCN4'],a-b):
        paired.append(['CB_vs_'+r,lab,*stats(z,k,s),*(2**(z[k&(s==i)].mean()-z[~k&(s==i)].mean()) for i in [0,1])])
for name,h,rows in [('regional','fold min_fixed max_fixed valid unbalanced extreme total minimum_input',summary),
                    ('paired','fold min_fixed max_fixed valid unbalanced extreme total female male',paired),
                    ('excluded','missing_or_nonpositive',low)]:
    with (out/('relayref_'+name+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(('model term '+h).split())
        for row in rows:w.writerow([round(float(y),6) if isinstance(y,(float,np.floating)) else y for y in row])
