"""Cycle 103 read check. Run heldtest.py INPUT_DIRECTORY OUTPUT_DIRECTORY."""
from pathlib import Path
import numpy as np
import csv,sys,itertools
root,out=map(Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
def read(n):
    with (root/n).open() as f:return sorted(csv.DictReader(f,delimiter='\t'),key=lambda r:r['group'])
first,second,new=map(read,['editing_reads.tsv','editing_second.tsv','held_reads.tsv'])
assert all([a['group'] for a in v]==[a['group'] for a in first] for v in (second,new))
assert len(first)==len(set(a['group'] for a in first))==10
assert all(a['run']==b['run'] and a['sha256_sequence_lines']!=b['sha256_sequence_lines'] for a,b in zip(first,new))
k=np.array(['P47T' in x['group'] for x in first])
s=np.array(['_M' in x['group'] for x in first])
gr=[np.flatnonzero(s==h) for h in [0,1]]
assignments=[np.isin(np.arange(10),p+q) for p,q in itertools.product(*(itertools.combinations(g,sum(k[g])) for g in gr))]
summary=[]
def test(name,endpoint,x):
    def contrast(m,ix=np.ones(10,bool)):
        return np.mean([x[m&(s==h)&ix].mean()-x[~m&(s==h)&ix].mean() for h in (0,1)])
    obs=contrast(k)
    loo=[contrast(k,np.arange(10)!=j) for j in range(10)]
    tail=sum(abs(contrast(m))>=abs(obs)-1e-10 for m in assignments)
    separate=[x[k&(s==h)].mean()-x[~k&(s==h)].mean() for h in (0,1)]
    means=[np.mean([x[m&(s==h)].mean() for h in (0,1)]) for m in (~k,k)]
    summary.append([name,endpoint,*means,obs,min(loo),max(loo),*separate,x[k].mean()-x[~k].mean(),tail,len(assignments)])
for name,sets in [('initial',[first,second]),('new',[new])]:
    def get(label,base):
        return sum(np.array([int(y[label+'_'+base]) for y in data]) for data in sets)
    def score(key):
        g=get(key,'G')
        return g,g+get(key,'A')
    flip,df=score('RG_07745')
    flop,do=score('RG_75316')
    qr,dq=score('QR')
    # Secondary association contrast on a log scale. Skip if any of the four counts vanishes.
    if min(np.minimum.reduce([flip,flop,df-flip,do-flop]))>0:
        test(name,'log_odds',np.log(flip*(do-flop)/(flop*(df-flip))))
    else:summary.append([name,'log_odds']+['NA']*10)
    for ep,n,d in [('flip',flip,df),('flop',flop,do),('pooled',flip+flop,df+do),('flip_share',df,df+do),('pore',qr,dq),('gap',flip*do-flop*df,df*do)]:
        if np.all(d>0):test(name,ep,100*n/d)
        else:summary.append([name,ep]+['NA']*10)
with (out/'held_summary.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow('set endpoint ctrl mutant difference low_loo high_loo female male unbalanced tail total'.split())
    for row in summary:w.writerow([round(float(x),6) if isinstance(x,(float,np.floating)) else x for x in row])
