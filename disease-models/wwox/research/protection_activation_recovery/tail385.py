"""Post hoc decomposition of a paired count into first three events and excess.
Same pre-defined pairs as transfer385. VIS SCRATCH LOW OUT. No individual outputs."""
from transfer385 import *
def split(vis,q,b,out):
    log=[];curve=[]
    for src,(data,g)in [('VIS',(load(vis),np.arange(362))),('M1',m1(q,b))]:
        size=g.max()+1
        gen=np.random.default_rng(385572)
        w=np.array([np.bincount(v,minlength=size)for v in gen.integers(size,size=(4000,size))],float)
        for d in (0,1,2):
            for lock in (0,1):
                wide=[];cross=[];pull=[];loo=[]
                for p in range(300,401,20):
                    ids=np.array([k for k,v in enumerate(data) if p in v])
                    z=np.stack([data[k][p][d]for k in ids])
                    t,c,y=z[:,0],z[:,1],z[:,2]
                    gg=g[ids]
                    keep=t<100
                    i,j=np.where(keep[:,None]&keep&(gg[:,None]!=gg)&(t[:,None]+1e-8<t)&((c[:,None]==c)if lock else True))
                    assert len(i)>0
                    a=np.stack([y,np.minimum(y,3),np.maximum(y-3,0),(y==0),y>=3,y>=10,y>=15,np.minimum(y,12)],1)
                    assert np.all(a[:,0]==a[:,1]+a[:,2])
                    comp=(a[i]-a[j])
                    wide.append(np.stack([a[i].mean(0),a[j].mean(0),comp.mean(0)]))
                    tab=np.array([np.mean((y[i]>=k)*1-(y[j]>=k)*1)for k in range(1,102)])
                    assert abs(tab.sum()-comp[:,0].mean())<1e-6
                    cross.append(tab)
                    # Remove one donor from all strengths at a time
                    idx=gg[i];jdx=gg[j]
                    tot=np.bincount(idx,minlength=size)+np.bincount(jdx,minlength=size)
                    part=np.stack([np.bincount(idx,v,minlength=size)+np.bincount(jdx,v,minlength=size)for v in comp.T],1)
                    loo.append((comp.sum(0)-part)/(len(i)-tot[:,None]))
                    # Re-evaluate the direction after bounding any single output at 12 events.
                    used=np.unique(np.r_[idx,jdx]);n=len(used)
                    k=np.searchsorted(used,idx)*n+np.searchsorted(used,jdx)
                    a=w[:,used]
                    def rec(v):return ((a @ np.bincount(k,v,minlength=n*n).reshape(n,n))*a).sum(1)
                    den=rec(np.ones(len(i)));den[den==0]=np.nan
                    pull.append(np.stack([rec(v)/den for v in comp.T]))
                draw=np.array(pull).mean(0);rm=np.array(loo).mean(0)
                for k,metric in enumerate('mean at_most3 beyond3 zero at_least3 at_least10 at_least15 cap12'.split()):
                    log.append([src,d,lock,metric,*np.mean(wide,0)[:,k],*np.nanquantile(draw[k],[.025,.975]),rm[:,k].min(),rm[:,k].max(),np.isfinite(draw[k]).sum()])
                for j,v in enumerate(np.mean(cross,0)):
                    curve.append([src,d,lock,j+1,v])
    dump(out/'tail385.tsv','source detector matched metric earlier later diff lo hi omit_min omit_max valid',log)
    dump(out/'curve385.tsv','source detector matched threshold difference',curve)
if __name__=='__main__':split(*map(Path,sys.argv[1:]))
