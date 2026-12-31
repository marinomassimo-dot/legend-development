"""Vectorized version of current363.score for identical held-out units. Test against original before use."""
import numpy as np
from scipy.special import expit
def one(x,n,g,y,weights,ids,alpha=4.):
    # All selected cells, with the held-out mouse zero weighted in every training quantity.
    select=weights[g]>0
    q=x[select];y=y[select];g=g[select];test=(ids[:,None]==g)
    w=weights[g][None,:]*(~test)
    avg=w/w.sum(1,keepdims=True)
    mu=avg@q
    z=q[None,:,:]-mu[:,None,:]
    scale=np.sqrt(np.einsum('ij,ijk,ijk->ik',avg,z[:,:,:n],z[:,:,:n]))
    scale[scale<1e-8]=1
    z[:,:,:n]/=scale[:,None,:]
    z=np.concatenate((np.ones(z.shape[:2]+(1,)),z),axis=2)
    beta=np.zeros((len(ids),z.shape[2],1))
    ridge=np.eye(z.shape[2])*alpha;ridge[0,0]=.01
    t=z.swapaxes(1,2)
    for _ in range(60):
        prob=expit((z@beta)[:,:,0])
        change=np.linalg.solve((t*(w*prob*(1-prob))[:,None,:])@z+ridge,t@(w*(y-prob))[:,:,None]-ridge@beta)
        beta+=change
        if abs(change).max()<1e-8:break
    else:raise ValueError('no convergence')
    err=expit((z@beta)[:,:,0])-y
    return weights[ids]@((test*err**2).sum(1)/test.sum(1))/weights.sum()
def score(designs,g,y,w):
    ids=np.flatnonzero(w)
    loss=np.array([one(x,n,g,y,w,ids)for x,n in designs])
    return np.r_[loss[0],loss[0]-loss[1:]]
