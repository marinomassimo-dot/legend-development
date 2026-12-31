"""Public UCSC matched profile diagnostic. CACHE OUT. Compare each reference arm on common support.
Set BLAS to one thread. Randomization is conditional, not a population test for the knockout."""
from pathlib import Path
import math,csv,sys
import numpy as np
from arms359 import load
from balance227 import support

M='Mdh2 Sdha Cox4i1 Ndufs1 Uqcrc2'.split()
TARGET='Mpst Ethe1 Kcnq5 Kcnj11 Kcnb1 Abcc8 Gpx1'.split()
def data(cache):
    if cache.suffix=='.npz':
        return dict(np.load(cache))
    genes,_,arm,depth,raw,animal,litter,cat,ctx,hip,exc,inh,pv,th,nn=load(cache)
    use=ctx|hip|th
    return dict(genes=np.array(genes),arm=arm[use],depth=depth[use],raw=raw[use],
                animal=animal[use],litter=litter[use],cat=cat[use],ctx=ctx[use],hip=hip[use],
                exc=exc[use],inh=inh[use],pv=pv[use],th=th[use])
def datasets(d):
    return {'E':d['ctx']&d['exc'],'PV':d['ctx']&d['pv'],'otherI':d['ctx']&d['inh']&~d['pv'],
            'hipE':d['hip']&d['exc'],'th':d['th']}
def draw(ns,m,n,rng):
    # Uniform ordered samples without replacement using rejection per column.
    if m==ns:return np.broadcast_to(np.arange(m),(n,m))
    ids=np.empty((n,m),int)
    for k in range(m):
        t=rng.integers(ns,size=n)
        if k:
            dup=(ids[:,:k]==t[:,None]).any(1)
            while dup.any():
                t[dup]=rng.integers(ns,size=sum(dup))
                dup=(ids[:,:k]==t[:,None]).any(1)
        ids[:,k]=t
    return ids

def observed(sets,x,ref,lit):
    by={}
    for z in sets:
        m=min(map(len,z))
        l=lit[z[0][0]]
        by.setdefault(l,np.zeros((2,x.shape[1])))
        by[l]+=m*np.array([x[z[i]].mean(0) for i in [0,ref]])
    val=np.stack(list(by.values()))
    return np.concatenate([val.sum(0)[None],val.sum(0)[None]-val])

def shuffle(sets,x,ref,n,rng):
    # Keep g0+g1 counts, stratum weights and library composition fixed, preserving gene covariance.
    r=np.zeros((n,2,x.shape[1]))
    for z in sets:
        a,b=z[0],z[ref]
        s=min(map(len,z))
        u=x[np.r_[a,b]]
        if len(a)<=len(b):
            k,t=0,len(a)
        else:k,t=1,len(b)
        sel=draw(len(u),t,n,rng)
        sub=u[sel].sum(1)
        r[:,k]+=s*sub/t
        r[:,1-k]+=s*(u.sum(0)-sub)/(len(u)-t)
    return r
def stats(v,g):
    a=1e6*v[:,:,:-1]/v[:,:,[-1]]
    m=a[:,:,[g.index(k)for k in M]]
    assert (m>0).all()
    scale=np.exp(np.log(m).mean(-1))
    return {'cpm':a, 'mito':a/scale[:,:,None]}
def tabulate(f,g,sets,d,ref,region,bins,rng,n):
    x=np.column_stack([d['raw'],d['depth']])
    v=observed(sets,x,ref,d['litter'])
    null=shuffle(sets,x,ref,n,rng)
    alt=stats(v,g)
    ix=np.concatenate([q[0]for q in sets])
    for unit,a in stats(null,g).items():
        val=alt[unit]
        dev=a[:,0]-a[:,1]
        sd=dev.std(0)
        active=sd>1e-12
        z=np.divide(dev,sd,out=np.zeros_like(dev),where=active)
        m=np.abs(z).max(1)
        delta=val[0,0]-val[0,1]
        for j,gene in enumerate(g):
            if gene not in TARGET or not active[j]:continue
            u=val[:,0,j]
            b=val[:,1,j]
            ratio=np.divide(u,b,out=np.full_like(u,np.nan),where=b>0)
            s=abs(delta[j])/sd[j]
            tail=(1+sum(np.abs(dev[:,j])>=abs(delta[j])-1e-10))/(n+1)
            family=(1+sum(m>=s-1e-10))/(n+1)
            score=[u[0],b[0],delta[j],ratio[0],np.nanmin(ratio[1:]),np.nanmax(ratio[1:]),sd[j],tail,family]
            f([region,bins,'NS'[ref-1],unit,gene,len(sets),len(ix),len(np.unique(d['animal'][ix])),
               len(v)-1,int(x[ix,j].sum()),active.sum(),n,*[round(float(e),7)if np.isfinite(e)else 'NA' for e in score]])
def main(cache,out,n=19999):
    d=data(cache)
    g=list(d['genes'])
    with (out/'screen360.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('region bins control unit gene strata tagged animals litters raw_umi features draws value ref delta ratio omit_min omit_max null_sd tail max_tail'.split())
        for i,(region,mask) in enumerate(datasets(d).items()):
            for bins in (5,1,10):
                sets=support(mask,d['cat'],d['arm'],d['depth'],bins)
                for ref in (1,2):
                    rng=np.random.default_rng(3600000+i*1000+bins*10+ref)
                    tabulate(write,g,sets,d,ref,region,bins,rng,n)
                print(region,bins,flush=True)
                f.flush()
if __name__=='__main__':main(*map(Path,sys.argv[1:3]),*map(int,sys.argv[3:]))
