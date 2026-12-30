"""Litter balance, holdouts and post-selection stability in a fixed exploratory family."""
from common import *
from assembly import new
import sys
from itertools import combinations
def fc(a):
    with np.errstate(divide='ignore',invalid='ignore'):
        return a[:,0,:]/a[:,1:,:].mean(1)
def ranks(x):
    out=[]
    for y in x.T:
        mask=np.isfinite(y)
        out.append(np.where(mask,np.searchsorted(np.sort(y[mask]),y,'right')/mask.sum(),np.nan))
    return np.stack(out,axis=-1)
rows=[];examine=[];freq=[]
for state in range(2):
 z=np.load(Path(sys.argv[1])/f'PV{state}_factors.npz')
 k=list(z['labels']).index('Wwox')
 ids=[list(z['genes']).index(g) for g in new]
 u=z['u'];a=z['a'][:,:,:,ids]
 mask=(u.min(1)>0)&(u.sum(1)>=u[k].sum()/2)&(u.sum(1)<=u[k].sum()*2)
 j=mask[:k].sum();assert mask[k]
 n=u[mask]
 t=a[mask]/n[:,:,None,None]
 draws=[]
 for group in combinations(range(8),4):
    ch=np.isin(np.arange(8),group)
    train=ranks(fc(t[:,ch].mean(1)))
    test=fc(t[:,~ch].mean(1));review=ranks(test)
    choices=np.argsort(train,axis=1,kind='stable')[:,:2]
    selected=lambda x:np.take_along_axis(x,choices,axis=1)
    measures=np.c_[selected(review).mean(1),np.sum(selected(test)<1,1),np.sum(selected(review)<.1,1)]
    draws.append(measures)
    picks=[new[i] for i in choices[j]]
    rows.append([state,'+'.join(str(i+2) for i in group),len(t),*picks,*selected(train)[j],*selected(review)[j],*selected(test)[j],*measures[j]])
 summary=np.mean(draws,axis=0)
 for k,x in enumerate(('mean_rank','below_one','bottom_tenth')):
    v=summary[:,k];v=v[np.isfinite(v)]
    examine.append([state,x,summary[j,k],len(v),*np.quantile(v,[.05,.5,.95]),np.mean(v<=summary[j,k])])
 for w in [0,.5,1.]:
    for cut in (1,5,8,10):
        keep=n>=cut
        weight=(n**w)*keep
        ix=(keep.sum(1)>=4)
        value=fc((t*weight[:,:,None,None]).sum(1))
        q=ranks(value[ix])
        assert ix[j]
        for g in ['Wdr7','Vma21']:
            h=new.index(g)
            freq.append([state,w,cut,g,keep[j].sum(),value[j,h],q[ix[:j].sum(),h],ix.sum()])
save('held.tsv','state training_litters labels first second train1 train2 test1 test2 fold1 fold2 mean_rank lower bottom_tenth',rows)
save('held_summary.tsv','state statistic observed labels p05 median p95 fraction_le',examine)
save('factor_weights.tsv','state support_power cutoff gene litters fold rank labels',freq)
