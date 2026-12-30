"""Specificity and sensitivity, unrelated guides are a reference distribution, not nulls."""
import numpy as np
from pathlib import Path
import sys
from perturb import load,write
T,ids,tags,cat,lit,age,dep,cols,sels=load(Path(sys.argv[1]),True)
genes='Wwox Syt2 presyn release active3 kv sodium axon3 Adora1 Slc12a5 target girk Ckmt1 Ckb Slc6a8 Mpc1 Mpc2 Slc16a7'.split()
ratios=[('Syt2','presyn'),('release','active3'),('Syt2','active3'),('Ckmt1','Slc6a8'),('Ckmt1','Ckb'),('Mpc2','Mpc1'),('Slc12a5','target'),('Adora1','girk')]
labels=genes+[a+'/'+b for a,b in ratios]
def compute(x):
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.concatenate([x,np.stack([x[...,genes.index(a)]/x[...,genes.index(b)] for a,b in ratios],axis=-1)],axis=-1)
def ratio(a,b):
    with np.errstate(divide='ignore',invalid='ignore'):return compute(a)/compute(b)
rows=[]; adjusted=[]
for area in ('ctxPV','ctxOtherInh','hipEx','ctxEx'):
 ii=np.flatnonzero(sels[area])
 for bins in [1,5,10]:
    baseline=ii[np.isin(tags[ii],ids)]
    q=np.searchsorted(np.quantile(dep[baseline],np.arange(1,bins)/bins),dep[ii])
    st,gi=np.unique(np.column_stack([cat[ii],q]),axis=0,return_inverse=True)
    gi=gi.ravel()
    y=tags[ii]
    controls=[]
    for arm in ids[1:]:
        ix=y==arm
        n=np.bincount(gi[ix],minlength=len(st))
        z=np.stack([np.bincount(gi[ix],weights=cols[g][ii[ix]]/dep[ii[ix]],minlength=len(st)) for g in genes],axis=1)
        controls.append((n,z/np.maximum(1,n[:,None])))
    n0=np.minimum(controls[0][0],controls[1][0])
    valid=(y>=4)&(n0[gi]>0)
    a=ii[valid]
    k=gi[valid]
    lab=y[valid]
    order=np.argsort(lab,kind='stable')
    lab,k,a=lab[order],k[order],a[order]
    x=np.stack([cols[g][a] for g in genes],axis=1)/dep[a,None]
    idx,start,count=np.unique(lab,return_index=True,return_counts=True)
    estimates=[]; ns=[]
    for j,t in enumerate(idx):
        b=slice(start[j],start[j]+count[j])
        key,inv,n=np.unique(k[b],return_inverse=True,return_counts=True)
        weights=np.minimum(n0[key],n)
        wt=weights[inv.ravel()]/n[inv.ravel()]
        observed=wt@x[b]
        control=[weights@z[key] for _,z in controls]
        estimates.append(ratio(observed,np.mean(control,axis=0)))
        ns.append(weights.sum())
    est=np.asarray(estimates)
    ns=np.array(ns)
    i=np.where(idx==ids[0])[0][0]
    for factor in (1.25,2.0):
        use=(ns>=ns[i]/factor)&(ns<=ns[i]*factor)&(idx!=ids[0])
        # Treat every eligible perturbation as if it were the index case.
        # Compare the larger of the two lower-tail ranks to the two lowest of all screened readouts.
        # This is a conservative selection stress test, not a null distribution or a p value.
        for pool in [genes[1:], labels[1:]]:
            z=est[:,[labels.index(g) for g in pool]]
            keep=(use|(idx==ids[0]))&np.isfinite(z).all(axis=1)
            offset=np.flatnonzero(idx[keep]==ids[0])[0]
            vals=z[keep]
            ranks=np.stack([np.searchsorted(np.sort(col),col,side="right") for col in vals.T],axis=1)
            for k1,k2 in [('Ckmt1','Mpc2'),('Ckmt1/Slc6a8','Mpc2/Mpc1')]:
                if k1 not in pool:continue
                maximum=ranks[:,[pool.index(k1),pool.index(k2)]].max(axis=1)
                best=np.partition(ranks,1,axis=1)[:,1]
                adjusted.append([area,bins,factor,k1,k2,len(pool),len(vals)-1,maximum[offset],
                                 int(sum(maximum<=maximum[offset])-1),int(sum(best<=maximum[offset])-1)])
        for j,s in enumerate(labels):
            ok=use&np.isfinite(est[:,j])
            comp=est[ok,j]
            v=est[i,j]
            rows.append([area,bins,s,factor,ns[i],float(v),len(comp),int(sum(comp<=v)),int(sum(comp>=v)),*[float(z) for z in np.quantile(comp,[.05,.5,.95])]])
        for first,second in [('Ckmt1/Slc6a8','Mpc2/Mpc1'),('Ckmt1','Mpc2'),('Syt2','kv')]:
            z=est[:,[labels.index(first),labels.index(second)]]
            ok=use&np.isfinite(z).all(axis=1)
            rows.append([area,bins,first+'_'+second,factor,ns[i],'joint',sum(ok),sum((z[ok]<=z[i]).all(axis=1)),sum((z[ok]>=z[i]).all(axis=1)),'NA','NA','NA'])
write('background','site depth_bins metric support_factor overlap ratio others lower_or_equal higher_or_equal q05 median q95',rows)
write('multiplicity','site bins support_factor left right readouts others index_worse_rank both_at_least_as_extreme any_two_at_least_as_extreme',adjusted)
