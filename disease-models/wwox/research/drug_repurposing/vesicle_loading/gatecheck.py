"""Lineage sensitivity. Descriptive only, same nuclear pools and same three later arms."""
import sys
from collections import defaultdict
from common import *
from panels import panels
from nuclear_balance import groups,DLX
from match import Screen
folder=Path(sys.argv[1])
m=np.load(folder/'nuclear.npz')
z,d,names,arm=(m[k] for k in ('z','d','names','arm'));names=names.tolist()
ix={s:i for i,s in enumerate(names)}
def genes(s):
    return z[[ix[k.upper()] for k in s.split()]]
def hits(s):return (genes(s)>0).sum(0)
v0,v1=panels['v0'],panels['v1']
# Predefined RNA contrasts and both absolute components.
pairs={'A':('Slc38a1','Slc16a7'),'B':('Gls','Mpc1'),'C':(v0,v1),'D':('Slc32a1','Gad2'),'E':('Slc1a1','Slc6a1')}
vec=np.column_stack([genes(s).sum(0)*1e6/d for l in pairs.values() for s in l])
def ratio(row):
    x,y=row[0::2],row[1::2]
    return np.divide(x,y,out=np.full_like(x,np.nan),where=y>0)
def diff(row):
    return np.divide(row[1],row[0],out=np.full_like(row[0],np.nan),where=row[0]>0)
rec=[]
glial=(hits(groups['astro'])>=2)
exclude=(hits(groups['exc'])>=2)|(hits(groups['oligo'])>=2)
ext=hits(groups['astro']+' Slc1a2')
st=hits('Lhx6')>0
for name,g in [('GAD','Gad1 Gad2'),('DLX',DLX)]:
    sel=(hits(g)>=2)&~exclude
    for depth in (500,2000):
        base=sel&(d>=depth)
        bin_=np.searchsorted(np.quantile(d[base&~glial],np.arange(1,6)/6),d)
        for label,test in [('primary',~glial),('relax',np.ones(d.shape,bool)),('a2only',~glial&(hits('Slc1a2')==0)),('extra',ext<2),('none',ext==0),('lhx6',~glial&st),('lhx6extra',(ext<2)&st)]:
            use=base&test
            data=defaultdict(lambda:[[],[]])
            for i in np.flatnonzero(use):
                state=tuple(genes('Lhx6 Sst Vip')[:,i]>0)
                data[bin_[i],state][arm[i]].append(i)
            common=[a for a in data.values() if all(a)]
            if not common:raise ValueError(label)
            w=np.zeros((len(arm),2))
            for a in common:
                for i,ids in enumerate(a):w[ids,i]=min(map(len,a))/len(ids)
            kept=w.sum(1)>0
            counts=[sum(mask&(arm==j)) for mask in (use,kept) for j in [0,1]]
            v=[np.array([np.mean(vec[mask&(arm==j)],axis=0) for j in (0,1)]) for mask in (use,kept)]
            v.append((w/w.sum(0)).T@vec)
            vals=np.stack([diff(np.stack([ratio(row) for row in a])) for a in v])
            ab=diff(v[-1])
            for k,code in enumerate(pairs):
                rec.append([name,depth,label,*counts,int(round(w.sum(0)[0])),len(common),code,*vals[:,k],*ab[2*k:2*k+2]])
save('gatecheck.tsv','gate depth exclusion start_c start_k kept_c kept_k support strata route initial shared matched numerator denominator',rec)
s=Screen(folder/'mosaic/routes.npz')
inh=np.load(folder/'mosaic/routes.npz')['inh']
s.sites.update(all=s.cx&inh,hip=~s.cx&inh)
# Missing features must be visible rather than silently treated as absent.
avail={k:[a for a in g.split() if a in s.c] for k,g in enumerate(sum(pairs.values(),()))}
save('gatecheck_coverage.tsv','component features',[(i,','.join(gg)) for i,gg in avail.items()])
s.cols=np.column_stack([sum(s.c[g] for g in gg) for gg in avail.values()])*1e6/s.dep[:,None]
rows=[]
for site in ('PV','SST','all','hip'):
    for state in (0,1):
        s.strata(site,5,state)
        ids,w=s.matched('Wwox')
        a,n=s.by_litter(ids,w)
        keep=n[0]>0
        means=a[:,keep]/n[:,keep,None]
        for j,ref in enumerate(['non','safe'],1):
            def metric(ok):
                b=means[[j,0]][:,ok].mean(1)
                return diff(np.stack([ratio(val) for val in b])),diff(b)
            r,ab=metric(keep[keep])
            drops=np.stack([metric(np.arange(keep.sum())!=i)[0] for i in range(keep.sum())])
            for k,code in enumerate(pairs):
                rows.append([site,state,ref,len(ids[0]),len(set(s.cat[ids[0],0])),keep.sum(),code,r[k],*ab[2*k:2*k+2],drops[:,k].min(),drops[:,k].max()])
save('gatecheck_mosaic.tsv','site state reference profiles mice litters route fold numerator denominator low high',rows)
