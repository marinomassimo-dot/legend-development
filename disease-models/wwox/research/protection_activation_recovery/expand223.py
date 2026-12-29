"""Cross-study challenge with a larger nonnegative mixture. Run from here.
python3 expand223.py .
"""
from bound222 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def profiles():
    by=defaultdict(dict)
    for r in read('profiles223.tsv'):
        v=np.array([float(r[k])for k in genes])
        by[r['area'],r['mode']][r['subclass']]=v/v[3]
    return by
def bisect(x):
    delta=x[:,:,None,:]-x[:,None,:,:]
    i,j=np.unravel_index((delta**2).sum(3).reshape(len(x),-1).argmax(1),x.shape[1:3])
    k=np.arange(len(x))
    mid=(x[k,i]+x[k,j])/2
    h=x.copy();t=x.copy();h[k,i]=mid;t[k,j]=mid
    return h,t
def evaluate(x,target,ids,tol,lo,maxdepth=44,cap=300000):
    cond=conditions(x,target,ids,tol)
    dim=len(x);assert np.all(x>0) and dim*lo<1
    tri=(1-dim*lo)*np.eye(dim)+lo
    stack=[(np.stack([tri,tri])[None],0)]
    visited=0;deep=0
    null=[np.nan]*12
    limited=False
    while stack and visited<cap:
        pairs,depth=stack.pop()
        visited+=len(pairs);deep=max(deep,depth)
        k=pairs[:,0];c=pairs[:,1]
        z=(k[:,None]@cond[None])@c[:,None].transpose(0,1,3,2)
        keep=np.all(z.max((2,3))>=-1e-10,axis=1)
        if not np.any(keep):continue
        vals=z[keep].min(1)
        a,b,d=np.unravel_index(np.argmax(vals),vals.shape)
        pairs=pairs[keep]
        center=pairs.mean(2)
        v=np.stack([pairs[a,0,b],pairs[a,1,d]])
        mix=np.concatenate([v[None],center])
        pred=predicted(mix,x)
        delta=np.max(abs(np.log2(pred[:,list(ids)]/target[list(ids)])),axis=1)
        j=np.argmin(delta)
        if delta[j]<=tol-1e-10:
            assert np.min(mix[j])>=lo-1e-10 and np.allclose(mix[j].sum(1),1)
            w=np.zeros((2,4));w[:,:dim]=mix[j]
            return ['witness',visited,deep,*w.ravel(),*pred[j]]
        if depth==maxdepth:
            limited=True;continue
        pairs=pairs[np.argsort(delta[1:])[::-1]]
        left,right=bisect(pairs[:,0]),bisect(pairs[:,1])
        new=np.concatenate([np.stack([u,v],axis=1) for u,v in product(left,right)])
        if len(new)>384:
            z=np.max(abs(np.log2(predicted(new.mean(2),x)[:,list(ids)]/target[list(ids)])),axis=1)
            new=new[np.argsort(z)[::-1]]
        for k in range(0,len(new),384):stack.append((new[k:k+384],depth+1))
    return ['open' if limited or stack else 'excluded',visited,deep,*null]
def run(out):
    result=[];t=endpoints()
    masks=[(0,1,2,3),(0,1),(1,2,3),(0,2,3),(0,1,3),(0,1,2)]
    for (area,mode),v in profiles().items():
        for dim in [3,4]:
            x=np.stack([v[z]for z in ['Pvalb','Sst','Vip','Other'][:dim]])
            for model,lo in product(['P17','P47T'],[.05,0]):
                for ids in masks if lo>0 else masks[:2]:
                    if mode!='reads'and ids!=masks[0]:continue
                    y=t[model,-1]
                    r=evaluate(x,y,ids,.1,lo)
                    if dim==3 and mode=='reads':
                        b=solve(x,y,ids,.1,lo)
                        assert r[0]==b[0]or'open'in [r[0],b[0]]
                        if r[0]=='open' and b[0]!='open':r=[*b[:6],0,*b[6:9],0,*b[9:]]
                    result.append([area,mode,dim,model,lo,''.join(str(i+1)for i in ids),*r])
    save(out,'expanded','area mode dim model floor constraints outcome checked depth ko_pv ko_sst ko_vip ko_other wt_pv wt_sst wt_vip wt_other gad gat pv kv',result)
if __name__=='__main__':run(Path(sys.argv[1]))
