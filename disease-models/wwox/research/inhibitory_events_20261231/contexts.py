"""Cross-fit gap and repeat patterns under exactly paired training support."""
from identify import *
def split(y,idx,fold):
    i,j=idx[:2]
    run=np.cumsum(y!=np.roll(y,1))
    assert np.all(run[i]!=run[j]) and np.all(run[idx[:2]]==run[idx[2:4]]) and np.all(run[idx[:2]]==run[idx[4:]])
    splits=[]
    for b in range(5):
        e=fold[i]==b
        h=np.unique(run[idx[:2,e]])
        ok=~np.isin(run[idx[:2]],np.r_[h-1,h,h+1]).any(axis=0)
        assert not np.any(ok&e) and np.bincount(y[i[ok]],minlength=8).min()>0
        splits.append((np.flatnonzero(e),np.flatnonzero(ok)))
    return splits
def counts(z,reg,n,idx,k,starts,width=100):
    # anchor at next displayed image. Sample shape: [block, gap or repeat, pair, time, unit]
    marks=z['start_time'][idx[None,2:4,:]+np.array([0,k])[:,None,None]]
    t=marks[...,None]+np.array(starts)/1000.
    return np.stack([s.searchsorted(t+width/1000)-s.searchsorted(t) for s in (z[reg+str(q)] for q in range(n))],axis=-1).astype('i2')
def decode(x,y,folds,full=False):
    #x is history × pair × temporal bin × cell. Two centroid sets are fit independently.
    #outputs train history × test history × training time × testing time × true image × predicted image
    h,l,t,n=x.shape
    assert h==2
    z=np.eye(8)[y];weights=z/z.sum(axis=0)
    out=np.zeros((h,h,t,t if full else 1,8,8))
    for e,f in folds:
        q=z[f];q=q/q.sum(axis=0)
        mu=np.einsum('ic,hitn->htcn',q,x[:,f])
        s=x[:,f].std(axis=1).clip(min=.1)**-2
        for a in range(2):
            u=s[a,:,None,:]*mu[a];b=(u*mu[a]).sum(axis=-1)
            if full:
                dist=2*np.einsum('acn,hien->hiaec',u,x[:,e],optimize=True)-b[:,None,:]
            else:
                dist=(2*np.einsum('acn,hian->hiac',u,x[:,e])-b)[:,:,:,None,:]
            gain=dist>=dist.max(axis=-1,keepdims=True)-1e-10
            out[a]+=np.einsum('hiaec,id->haedc',gain/gain.sum(axis=-1,keepdims=True),weights[e],optimize=True)
    assert np.allclose(out.sum(axis=-1),1)
    return out
def diagacc(out):
    return np.trace(out,axis1=-2,axis2=-1)/8
def scores(v):
    gg,gn,ng,nn=v[0,0],v[0,1],v[1,0],v[1,1]
    return dict(GG=gg,GN=gn,NG=ng,NN=nn,same=gg-nn,Gfit=gg-gn,Nfit=ng-nn,Gcost=gg-ng,Ncost=nn-gn,swap=(gg+nn-ng-gn)/2)
def control(out,seed):
    # randomly reassign all class names jointly after holding out the task.
    # Adjacent repeats in either history are never assigned different labels.
    rng=np.random.default_rng(seed)
    q=np.array([rng.permutation(8)for j in range(512)])
    v=out[...,np.arange(8),q].mean(axis=-1)
    emp=diagacc(out)
    return (v>=emp[...,None]-1e-10).mean(axis=-1),v.mean(axis=-1)
def run(out,n):
    data=[];support=[]
    for r in roster():
        for z,m in datasets(r,'reserve' if n==16 else ''):
            k,idx,y,fold,_=events(z);spl=split(y,idx,fold)
            q=y[idx[0]]
            for j,(e,f) in enumerate(spl):
                support.append(dict(file=r['file'],mouse=r['mouse'],first=r['first'],units=n,fold=j,train=len(f),test=len(e),smallest=min(np.bincount(q[f],minlength=8))))
            times=[-1470,-720,-170,30]
            for reg in areas:
                c=counts(z,reg,n,idx,k,times)
                for j,b in enumerate(blocks):
                    head=dict(file=r['file'],mouse=r['mouse'],first=r['first'],units=n,area=reg,block=b)
                    for style in ('pattern','total','any','relative'):
                        x=transform(c[j].reshape(-1,n),style).reshape(*c[j].shape[:-1],-1)
                        u=decode(x,q,spl)
                        v=scores(diagacc(u)[:,:,:,0])
                        p,null=control(u,int(r['file'])+n)
                        v.update(permG=null[0,0,:,0],permN=null[1,1,:,0],tailG=p[0,0,:,0],tailN=p[1,1,:,0])
                        for l,t in enumerate(times):
                            data.append(dict(**head,style=style,ms=t,**{a:round(float(w[l]),8)for a,w in v.items()}))
    dump(out/f'folds{n}.tsv',support)
    dump(out/f'crossfit{n}.tsv',data)
    g=defaultdict(list)
    for r in data:
        for key in v:g[r['first'],r['area'],r['block'],r['style'],r['ms'],key].append(r[key])
    dump(out/f'crossfit_summary{n}.tsv',[dict(first=f,area=reg,block=b,style=s,ms=t,measure=a,**summary(x))for (f,reg,b,s,t,a),x in g.items()])
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
