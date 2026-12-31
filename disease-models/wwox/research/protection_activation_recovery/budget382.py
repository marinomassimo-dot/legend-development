"""Public Visual Behavior, 10-unit and all-unit matched spike count sensitivity.
SCRATCH BLOCKS LO HI, then BLOCKS OUT. One BLAS thread."""
from decode382 import *
def data(q,s):
    with np.load(q/f'{s}.npz') as f:d=dict(f)
    a,p,m,_,_=pairs(d)
    img,om=m.T
    x=d['image_name'][a];miss=d['omitted'][a]==1
    names,lab=np.unique(x[~miss],return_inverse=True)
    y=np.full(len(x),-1);y[~miss]=lab
    target=y[img];assert np.array_equal(target,y[om+1])
    good=(~miss)&(d['is_change'][a]==0)
    for k in [-2,-1,1,2]:good&=np.roll(x,k)==x
    good[:5]=good[-5:]=False
    for pos in [-1,0,1,2]:good[m.ravel()+pos]=False
    t=np.arange(len(a));fold=t*5//len(t)
    keys=np.sort(fold[m],axis=1)
    fit=[]
    for b in np.unique(keys,axis=0):
        test=np.all(keys==b,axis=1)
        ix=~np.isin(fold,b)
        train=good&(np.convolve(ix.astype(int),np.ones(11,int),'same')==11)
        assert not train[m[test].ravel()].any()
        assert np.min(np.bincount(y[train],minlength=8))>=5
        fit.append((train,test))
    def params(block):
        mat=d['counts'][:,block,3].T.astype(float)
        ret=[]
        for train,test in fit:
            mu=mat[train].mean(0);sd=np.maximum(mat[train].std(0),.2)
            center=np.stack([mat[train&(y==i)].mean(0) for i in range(8)])
            # Nearest centroid in training-standardized space, writing the squared-distance contrast as a linear model.
            ret.append((test,2*center.T/(sd[:,None]**2),-(center/sd)**2))
        return mat[m[:,:,None]+np.array([-1,1,2])].astype(int),ret
    return target,params(a),params(p)
def thin(x,rng):
    # Uniformly retain m spikes per side without replacement for each matched pair.
    z=x.copy()
    want=x.sum(-1).min(1)
    for j in [0,1]:
        t=x[:,j]
        xx,yy=np.where(t.sum(-1)>want)
        v=t[xx,yy]
        if len(v)==0:continue
        row=np.repeat(np.arange(len(v)),v.sum(1))
        cell=np.repeat(np.tile(np.arange(v.shape[1]),len(v)),v.ravel())
        idx=np.lexsort((rng.random(len(row)),row))
        take=np.arange(len(row))-(np.cumsum(v.sum(1))-v.sum(1))[row]<want[xx,yy][row]
        z[xx,j,yy]=np.bincount(row[take]*v.shape[1]+cell[idx][take],minlength=v.size).reshape(v.shape)
    assert np.all(z<=x) and np.all(z.sum(-1)==want[:,None,:])
    return z
def trial(d,idx,rng):
    y=d[0];ans=[]
    for mat,pars in d[1:]:
        obs=mat[:,:,:,idx]
        a=np.stack([obs,thin(obs,rng)])
        result=np.zeros(a.shape[:-1],int)
        for t,weights,terms in pars:
            result[:,t]=(a[:,t]@weights[idx]+terms[:,idx].sum(1)).argmax(-1)
        ans.append((result==y[None,:,None,None]).mean(1))
    return np.array(ans)
def block(q,z,lo,hi):
    sessions,b=pop(q)
    path=z/f'b382_{lo}_{hi}.npz'
    whole=[];small=[]
    for i,s in enumerate(sorted(sessions),1):
        d=data(q,s);n=len(b[s]);assert n>=10
        a=[];c=[]
        for j in range(lo,hi):
            rng=np.random.default_rng([382120,i,j])
            idx=np.sort(rng.choice(n,10,replace=False))
            a.append(trial(d,np.arange(n),rng))
            c.append(trial(d,idx,rng))
        whole.append(a);small.append(c)
        print(lo,i,flush=True)
    with path.with_suffix('.tmp').open('wb')as f:np.savez(f,x=np.stack([whole,small]))
    path.with_suffix('.tmp').replace(path)
def report(z,out):
    data=[]
    for lo in range(0,2000,100):
        with np.load(z/f'b382_{lo}_{lo+100}.npz')as f:data.append(f['x'])
    x=np.concatenate(data,axis=2)
    assert x.shape==(2,17,2000,2,2,2,3)
    assert np.allclose(x[0,:,:,0,0,:,1].mean(0),[.873885,.895358],atol=1e-6)
    rng=np.random.default_rng(38225)
    samples=rng.integers(17,size=(2000,17))
    overall=x.mean(axis=1)
    resamp=x[:,samples,np.arange(2000)[:,None]].mean(axis=2)
    rows=[]
    for ix,q in enumerate(['all','ten']):
        for j,block in enumerate(['active','replay','interaction']):
            for k,method in enumerate(['raw','thinned','removed']):
                for l,pos in enumerate([-1,1,2]):
                    def stat(x):
                        d=x[ix,...,l]
                        a=d[:,j] if j<2 else d[:,0]-d[:,1]
                        b=a[:,k]if k<2 else a[:,0]-a[:,1]
                        return np.c_[b,b[:,1]-b[:,0]]
                    u=stat(overall);w=stat(resamp)
                    rows.append([q,block,method,pos,*np.round(u.mean(0),7),*np.round(np.quantile(u[:,2],[.025,.975]),7),*np.round(np.quantile(w[:,2],[.025,.975]),7),sum(w[:,2]>0)])
    with (out/'budget382.tsv').open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow('panel block method pos reference gap delta conditional_lo conditional_hi mouse_lo mouse_hi positive'.split());wr.writerows(rows)
if __name__=='__main__':
    if len(sys.argv)==5:block(*map(Path,sys.argv[1:3]),*map(int,sys.argv[3:]))
    else:report(*map(Path,sys.argv[1:]))
