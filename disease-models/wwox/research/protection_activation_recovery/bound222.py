"""Bound compatibility of two continuous mixtures at stored precision.
From this directory python3 bound222.py .
"""
from gad220 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
from itertools import combinations
features=['gad','gat','pv','kv']
genes=['Gad2','Gad1','Slc6a1','Slc32a1','Pvalb','Sst','Kcnc1']
def references():
    data=defaultdict(list)
    for row in read('basis221.tsv'):
        data[row['light'],row['method']].append([float(row[g])for g in genes])
    return {k:np.array(x) for k,x in data.items()}
def endpoints():
    return {(r['model'],int(r['omit'])):np.array([float(r[k])for k in features])for r in read('excluded221.tsv')}
def predicted(w,x):
    val=w@x
    v=val[...,[0,2,4,6]]/val[...,[1,3,5,5]]
    return v[...,0,:]/v[...,1,:]
def pieces():
    a,b,c=np.eye(3);d=(a+b)/2;e=(b+c)/2;f=(c+a)/2
    pts=np.array([[a,d,f],[d,b,e],[f,e,c],[d,e,f]])
    return np.stack((np.repeat(pts,4,axis=0),np.tile(pts,(4,1,1))),axis=1)
sub=pieces()
def conditions(x,t,ids,tol):
    # Each inequality is w_loss^T dot A dot w_control >= 0.
    # Since mixtures and matrix entries are nonnegative the denominators are positive.
    out=[]
    def add(i,j,r,h):
        a,b=np.outer(x[:,i],x[:,j]),np.outer(x[:,j],x[:,i])*r
        for c in (a*2**h-b,b*2**h-a):
            out.append(c/np.max(np.abs(c)))
    for k in ids:add([0,2,4,6][k],[1,3,5,5][k],t[k],tol)
    if 2 in ids and 3 in ids:add(4,6,t[2]/t[3],2*tol)
    return np.asarray(out)
def solve(x,target,ids,tol,lo=0,maxdepth=15,cap=200000):
    cond=conditions(x,target,ids,tol)
    tri=(1-3*lo)*np.eye(3)+lo
    stack=[(np.stack([tri,tri])[None],0)]
    visited=0;deep=0
    null=[np.nan]*10
    # An entire product of triangles is pruned only if at least one
    # inequality fails at every vertex pair. Interior values are convex
    # combinations of those nine values under barycentric weights.
    unresolved=False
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
            return ['witness',visited,deep,*mix[j].ravel(),*pred[j]]
        if depth==maxdepth:
            unresolved=True;continue
        # Search promising children first without discarding other cells.
        order=np.argsort(np.minimum(delta[1:],2.0))[::-1]
        for k in range(0,len(order),48):
            cand=pairs[order[k:k+48]]
            stack.append(((sub[:,None]@cand[None]).reshape(-1,2,3,3),depth+1))
    return ['open' if stack or unresolved else 'excluded',visited,deep,*null]
def run(out):
    x=references();t=endpoints()
    done={}
    def one(case,method,model,j,ids,tol,lo=0):
        k=case,method,model,j,''.join(str(i+1)for i in ids),tol,lo
        if k not in done:done[k]=solve(x[case,method],t[model,j],ids,tol,lo)
    for case,method in x:
        for model in ['P17','P47T']:
            for tol in [.1,.2]:
                one(case,method,model,-1,(0,1,2,3),tol)
    for model,j in t:
        for k in range(1,5):
            if j!=-1 and k!=4:continue
            for ids in combinations(range(4),k):
                one('all','mean',model,j,ids,.1)
                if j==-1:one('all','mean',model,j,ids,.1,.05)
    for model in ['P17','P47T']:
        for tol in [.05,.125,.15,.175,.225,.25,.3,.4]:
            one('all','mean',model,-1,(0,1,2,3),tol)
    save(out,'continuous','light method model omit constraints tolerance min_weight outcome visits depth loss_pv loss_sst loss_vip control_pv control_sst control_vip gad gat pv kv',[list(k)+v for k,v in done.items()])
if __name__=='__main__':run(Path(sys.argv[1]))
