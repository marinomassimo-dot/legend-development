"""Refine unresolved states in predict224 by combining necessary inequalities.
python3 refine224.py . from this directory. No changed constraints.
"""
from predict224 import *
import predict224
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def dual(q):
    # q[box, inequality,vertex pair]. Only reject if a nonnegative sum
    # of necessary conditions is strictly negative at every vertex pair.
    u=q.reshape(len(q),q.shape[1],-1)
    u=u/np.maximum(np.abs(u).max(2,keepdims=True),1e-5)
    ix=np.arange(len(u))
    keep=np.ones(len(u),bool)
    # Choose multipliers against the vertex pair still hardest to rule out.
    agg=np.zeros_like(u[:,0])
    for step in range(18):
        if not len(ix):break
        worst=agg[ix].argmax(1)
        j=u[ix,:,worst].argmin(1)
        agg[ix]+=u[ix,j]
        possible=agg[ix].max(1)>=-1e-7*(step+1)
        keep[ix[~possible]]=False
        ix=ix[possible]
    return keep
def refine(x,target,ids,tol,lo,maxdepth=44,cap=200000):
    cond=conditions(x,target,ids,tol)
    dim=len(x);assert np.all(x>=0) and np.all(x[:,:7]>0) and dim*lo<1
    tri=(1-dim*lo)*np.eye(dim)+lo
    stack=[(np.stack([tri,tri])[None],0)]
    visited=0;deep=0
    null=[np.nan]*13
    limited=False
    while stack and visited<cap:
        pairs,depth=stack.pop()
        visited+=len(pairs);deep=max(deep,depth)
        k=pairs[:,0];c=pairs[:,1]
        z=(k[:,None]@cond[None])@c[:,None].transpose(0,1,3,2)
        keep=np.all(z.max((2,3))>=-1e-10,axis=1)
        if not np.any(keep):continue
        keep[keep]=dual(z[keep])
        if not keep.any():continue
        vals=z[keep].min(1)
        a,b,d=np.unravel_index(np.argmax(vals),vals.shape)
        pairs=pairs[keep]
        center=pairs.mean(2)
        v=np.stack([pairs[a,0,b],pairs[a,1,d]])
        mix=np.concatenate([v[None],center])
        pred=predicted(mix,x)
        with np.errstate(divide="ignore"):delta=np.max(abs(np.log2(pred[:,list(ids)]/target[list(ids)])),axis=1)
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
    data=[]
    for row in read('predict224.tsv'):
        if row['outcome']!='open':continue
        area=row['area'];label=row['gene'];group=row['panel']
        cc=['Pvalb','Sst','Vip','Other']
        mat=np.array([[float(r[g])for g in ['Gad2','Gad1','Slc6a1','Slc32a1','Pvalb','Sst','Kcnc1']]for r in read('profiles223.tsv')if r['area']==area and r['mode']=='reads'and r['subclass']in cc])
        extra=np.array([sum(float(r['cpm'])for r in read('marker224.tsv') if r['area']==area and r['cell']==cell and r['target']==group and int(r['rank'])<=5 and (label=='total'or label==r['gene']))for cell in cc])
        x=np.column_stack([mat,extra])/mat[:,3,None]
        y=np.r_[endpoints()['P47T',int(row['omit'])],float(row['observed'])]
        score=refine(x,y,list(range(5)),.1,float(row['floor']))
        data.append([group,label,area,row['floor'],row['omit'],*score])
    save(out,'refine','panel gene area floor omit outcome checked depth ko_pv ko_sst ko_vip ko_other wt_pv wt_sst wt_vip wt_other gad gat pv kv new',data)
if __name__=='__main__':run(Path(sys.argv[1]))
