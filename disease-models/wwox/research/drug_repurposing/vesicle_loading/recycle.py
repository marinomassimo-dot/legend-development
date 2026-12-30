"""Descriptive joint detection by pool with within-stratum marginal expectations."""
import sys
from collections import defaultdict
from common import *
from nuclear_balance import gate
m=np.load(Path(sys.argv[1])/'nuclear.npz')
z,d,names,arm=(m[k] for k in ('z','d','names','arm'));names=names.tolist()
genes='SLC1A1 SLC6A1 SLC1A2 SLC1A3 SLC6A11 GLUL SLC32A1 GAD2 SLC38A1 GLS'.split()
assert all(names.count(g)==1 for g in genes)
r={g:z[names.index(g)] for g in genes}
pairs=['SLC1A1 SLC6A1','SLC1A1 SLC32A1','SLC6A1 SLC32A1','SLC38A1 GLS','SLC1A2 GLUL','SLC1A2 SLC6A11','SLC1A1 GAD2']
from nuclear_balance import DLX,groups
def pos(group):
    return sum((z[names.index(g)]>0).astype(int) for g in group.split())>=2
single=[];double=[]
for info,w in gate(z,d,names,arm):
    name,depth,method,nc,nk,support=info
    if name not in ('GAD','DLX','astro','exc'):continue
    if name!='astro' and method!='state':continue
    cls='inh' if name in ('GAD','DLX') else name
    start=pos(dict(groups,GAD='GAD1 GAD2',DLX=DLX)[name])&(d>=depth)
    start&=~np.any([pos(s) for k,s in groups.items() if k!=cls],axis=0)
    bands=np.searchsorted(np.quantile(d[start],np.arange(1,6)/6),d)
    marks=() if cls=='astro' else ('LHX6 SST VIP' if cls=='inh' else 'DCX SOX11 CALB1 PROX1 WFS1 GRIK4').split()
    strata=defaultdict(lambda:[[],[]])
    for i in np.flatnonzero(start):
        strata[bands[i],tuple(z[names.index(a),i]>0 for a in marks)][arm[i]].append(i)
    for k in (0,1):
        keep=np.flatnonzero(w[:,k])
        groups2=[p[k] for p in strata.values() if all(p)]
        assert set(keep)==set(sum(groups2,[]))
        for g,v in r.items():
            single.append([*info,k,g,v[keep].sum(),(v[keep]>0).sum(),1e6*w[:,k]@(v/d)])
        for p in pairs:
            s,t=p.split()
            x=r[s]>0;y=r[t]>0
            both=x&y
            pred=0;flex=0
            for ids in groups2:
                pred+=w[ids,k].sum()*x[ids].mean()*y[ids].mean()
                if 0<x[ids].mean()<1 and 0<y[ids].mean()<1: flex+=w[ids,k].sum()
            a=w[:,k]@both
            double.append([*info,k,s,t,len(keep),x[keep].sum(),y[keep].sum(),both[keep].sum(),a,(w[:,k]@x)*(w[:,k]@y),pred,a-pred,flex])
cols='gate depth method control loss support arm '
save('recycle.tsv',cols+'gene umi detected cpm',single)
save('recycle_joint.tsv',cols+'gene1 gene2 retained positive1 positive2 both weighted marginal conditional delta variable_mass',double)
