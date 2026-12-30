"""One P17 hippocampal pool per arm. Replay the two outcome-independent gates of cycle 130."""
from common import *
from resources import *
import os,sys,contextlib
from collections import defaultdict
home=Path(__file__).parent.resolve()
sys.path.insert(0,str(home.parents[1]/'axonal_reserve_20261225'))
import astrostate
additional='LHX6 SST VIP ERBB4 DLX1 DLX2 DLX5 DLX6'.split()
targets=sorted({g.upper() for g in genes+extra})
astrostate.PANEL=list(set(astrostate.PANEL+additional+targets))
with contextlib.chdir(sys.argv[1]):
    r,paths,d,x,arm=astrostate.read()
print('unavailable',sorted(set(targets)-set(x)))
def count(s):return sum((x[k]>0).astype(int) for k in s.split())
other=np.any([count(v)>=2 for k,v in r.CLASSES.items() if k!='inh'],axis=0)
keys=[g for g in targets if g in x]
for g,ts in panels.items():
    if all(t.upper() in x for t in ts.split()):
        x[g]=sum(x[t.upper()] for t in ts.split())
        keys.append(g)
rows=[];checked=0
baseline=list(csv.DictReader(open('../../protection_activation_recovery/vpack_nuc.tsv'),delimiter='\t'))
for gate,sel in [('GAD',count('GAD1 GAD2')==2),('DLX',count(' '.join(additional))>=2)]:
 keep=(d>=500)&~other&sel
 st=np.searchsorted(np.quantile(d[keep],np.arange(1,6)/6),d)
 for label in ('depth','state'):
    groups=defaultdict(lambda:[[],[]])
    for i in np.flatnonzero(keep):
        state=() if label=='depth' else tuple(x[k][i]>0 for k in ('LHX6','SST','VIP'))
        groups[st[i],state][arm[i]].append(i)
    common=[v for v in groups.values() if all(v)]
    w=np.array([min(map(len,q)) for q in common])
    take=[np.concatenate([q[j] for q in common]) for j in range(2)]
    def fold(v):return v[1]/v[0] if v[0] else np.nan
    for g in keys:
        v=x[g]*1e6/d
        a=np.array([[v[q[j]].mean() for q in common] for j in (0,1)])
        avg=np.average(a,weights=w,axis=1)
        omit=[fold(np.average(a,weights=w*(np.arange(len(w))!=j),axis=1)) for j in range(len(w))]
        if g=='SLC32A1':
            ref=next(k for k in baseline if k['gate']==gate and k['match']==label and k['metric']=='Slc32a1')
            assert abs(float(ref['fold'])-fold(avg))<1e-6 and int(ref['support'])==sum(w)
            checked+=1
        rows.append([gate,label,g,*map(len,take),sum(w),len(w),*[x[g][j].sum() for j in take],*[(x[g][j]>0).sum() for j in take],*avg,fold(avg),np.min(omit),np.max(omit)])
assert checked==4
save('pooled.tsv','gate method gene n_control n_loss support strata control_umi loss_umi control_detect loss_detect controlCPM lossCPM ratio omit_min omit_max',rows)
