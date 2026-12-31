"""Exploratory support after balancing the observed ninth, within connection. CACHE OUT."""
from carry387 import *
def pair(x,y,tx,ty,rule):
    t=ty[None,:]-tx[:,None]
    amp=max(.1,np.median(abs(np.r_[x[:,0],y[:,0]]))*.5)
    delta=abs(x[:,2,None]-y[None,:,2])
    with np.errstate(divide='ignore',invalid='ignore'):
        cost=[abs(t)/120.,abs(np.log2(x[:,10,None])-np.log2(y[None,:,10])),abs(x[:,11,None]-y[None,:,11])/3]
        for k in (0,1):cost.append(abs(x[:,k,None]-y[None,:,k])/amp)
    cost.append(delta/rule)
    ok=(np.max(cost,axis=0)<=1)&(t!=0)
    i,j=linear_sum_assignment(np.where(ok,np.sum(cost,axis=0),1+len(cost)*(len(x)+len(y))))
    return i[ok[i,j]],j[ok[i,j]]
def vectors(x,y,tx,ty,i,j):
    a=x[i];b=y[j];c=b-a
    return np.column_stack([c[:,0],c[:,1],c[:,2],c[:,3],c[:,3]-c[:,13],b[:,7:10].min(1)-a[:,7:10].min(1),ty[j]-tx[i]])
def run(c,out):
    gs=(125,4000);panel=defaultdict(list)
    for a,z in data(c,clock(c),gs):
        if not a['main']or a['label']not in ('pvalb_E','E_pvalb','sst_E','E_sst'):continue
        x,tx,_=z[125];y,ty,_=z[4000]
        if min(len(x),len(y))<3:continue
        ix,jx=paired(x,y,tx,ty,'joint')
        if len(ix)<2:continue
        u=vectors(x,y,tx,ty,ix,jx)
        for tag in [.025,.05,.1,'balance']:
            if tag=='balance':
                h=u[:,2]>0
                if h.all()or not h.any():continue
                l,r=u[h].mean(0),u[~h].mean(0)
                v=(l*r[2]-r*l[2])/(r[2]-l[2]);assert abs(v[2])<1e-8
                n=len(u)
            else:
                i,j=pair(x,y,tx,ty,tag)
                if len(i)<2:continue
                m=vectors(x,y,tx,ty,i,j)
                assert abs(m[:,2]).max()<=tag
                v=m.mean(0);n=len(m)
            panel[a['label'],str(tag)].append((a['slice_id'],n,np.stack([u.mean(0),v])))
    rows=[]
    for keys,points in sorted(panel.items()):
        s,k,a=zip(*points)
        v=np.stack([np.mean([w for i,w in zip(s,a)if i==j],axis=0)for j in np.unique(s)])
        rng=np.random.default_rng(387100)
        ci=np.quantile(v[rng.integers(len(v),size=(12000,len(v)))].mean(1),[.025,.975],axis=0)
        for i,tag in enumerate('first late ninth follow correctedF minimum seconds'.split()):
            if not np.all(np.isfinite(v[:,:,i])):continue
            rows.append([*keys,tag,len(points),len(v),sum(k),np.mean(v[:,0,i]),np.mean(v[:,1,i]),*ci[:,1,i],sum(v[:,1,i]>0)])
    dump(out/'caliper387.tsv','path rule tag connections slices support baseline delta low high positive',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
