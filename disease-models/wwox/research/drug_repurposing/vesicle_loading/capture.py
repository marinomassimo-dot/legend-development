"""One juvenile pool per arm. Exact expected detection after equal-depth thinning."""
from common import *
from resources import *
from collections import defaultdict
import os,sys,contextlib
home=Path(__file__).parent.resolve()
sys.path.insert(0,str(home.parents[1]/'axonal_reserve_20261225'))
import astrostate
additional='LHX6 SST VIP ERBB4 DLX1 DLX2 DLX5 DLX6'.split()
targets=sorted({g.upper() for g in genes+extra})
astrostate.PANEL=list(set(astrostate.PANEL+additional+targets))
with contextlib.chdir(sys.argv[1]):
    r,paths,d,x,arm=astrostate.read()
def count(s):return sum((x[k]>0).astype(int) for k in s.split())
other=np.any([count(v)>=2 for k,v in r.CLASSES.items() if k!='inh'],axis=0)
for g,ts in panels.items():
    if all(t.upper() in x for t in ts.split()):x[g]=sum(x[t.upper()] for t in ts.split())
keys='SLC32A1 SLC38A1 SLC38A2 SLC16A7 GLS MPC1 MPC2 SLC6A1 ABAT PDXK PNPO SLC1A1 CKB CKMT1 ATP6V0C ATP6V0B ATP6V0A1 ATP6V1B2 ATP6V1A ATP6V1E1 v1 v0 sv GAD1 GAD2'.split()
def prob(c,depth,m):
    # Probability of at least one of c molecules in a without-replacement draw of m from depth.
    if not m:return float(c>0)
    if depth-c<m:return 1.
    if c==0:return 0.
    return -np.expm1(np.log1p(-m/(depth-np.arange(int(c)))).sum())
def ratio(y):return y[1]/y[0] if y[0]>0 else np.nan
rows=[]
for gate,sel in [('GAD',count('GAD1 GAD2')==2),('DLX',count(' '.join(additional))>=2)]:
 for th in [500,1000,2000,4000]:
    keep=(d>=th)&~other&sel
    st=np.searchsorted(np.quantile(d[keep],np.arange(1,6)/6),d)
    for mode in ['depth','state']:
        groups=defaultdict(lambda:[[],[]])
        for i in np.flatnonzero(keep):
            key=() if mode=='depth' else tuple(x[k][i]>0 for k in ('LHX6','SST','VIP'))
            groups[st[i],key][arm[i]].append(i)
        common=[v for v in groups.values() if all(v)]
        w=np.array([min(map(len,q)) for q in common])
        if not len(w):continue
        take=[np.concatenate([q[j] for q in common]) for j in range(2)]
        weights=[np.concatenate([np.full(len(q[j]),u/len(q[j])) for q,u in zip(common,w)]) for j in (0,1)]
        for g in keys:
            for m in (0,th):
                out=[]
                for idx,wt in zip(take,weights):
                    Y=x[g][idx];D=d[idx]
                    p=np.array([prob(c,k,m) for c,k in zip(Y,D)])
                    cp=Y/D*1e6
                    det=np.average(p,weights=wt)
                    cpm=np.average(cp,weights=wt)
                    out.append([det,cpm/det if det else np.nan,cpm,np.sum(p)])
                det,pos,cpm,N=np.array(out).T
                a,b,c=map(ratio,(det,pos,cpm))
                if np.isfinite(a*b):assert np.isclose(a*b,c,atol=1e-8)
                rows.append([gate,mode,th,m,g,*map(len,take),sum(w),*N,*det,*pos,a,b,c])
save('capture.tsv','gate method min_depth standardized gene control_n loss_n weight expected_ctl_n expected_loss_n detect_ctl detect_loss conditional_ctl conditional_loss positivity intensity total',rows)
