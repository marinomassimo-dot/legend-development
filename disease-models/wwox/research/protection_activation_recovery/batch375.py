"""Numerically equivalent grouped IRLS for the six strong375.py outcomes.
Unit weights only. Apply each training mask to statistics and both derivatives."""
import numpy as np
from scipy.special import expit
def together(x,n,g,w,targets,arr):
    assert np.all(w==1)
    y=np.stack([a for a,_ in targets])[:,None,:,None]
    ref=np.array([b for _,b in targets])
    weights=(np.arange(len(w))[:,None]!=g[None,:]).astype(float)
    wt=weights[:,:,None]
    nr=weights.sum(1,keepdims=True)
    ntest=len(g)-nr
    out=[]
    X=np.column_stack([x[:,:n],np.zeros(len(x)),x[:,n:]])
    pen=np.eye(X.shape[1]+1)*4
    pen[0,0]=.01
    mu=weights@X/nr
    Z=np.empty((len(w),len(g),X.shape[1]+1))
    Z[:,:,0]=1
    Z[:,:,1:]=X[None,:,:]-mu[:,None,:]
    scale=np.sqrt(np.sum((Z[:,:,1:n+1]**2)*wt,axis=1)/nr)
    Z[:,:,1:n+1]/=np.where(scale<1e-8,1,scale)[:,None,:]
    for v in arr:
        a=v[None,:]-(weights@v[:,None])/nr
        scale=np.sqrt(np.sum(a*a*weights,axis=1,keepdims=True)/nr)
        Z[:,:,n+1]=a/np.where(scale<1e-8,1,scale)
        beta=np.zeros((len(y),len(w),Z.shape[2],1))
        zt=Z.transpose(0,2,1)
        active=np.ones(beta.shape[:2],bool)
        for rep in range(60):
            prob=expit(Z@beta)
            hess=zt@(Z*(wt*prob*(1-prob)))+pen
            grad=zt@(wt*(y-prob))-pen@beta
            delta=np.linalg.solve(hess,grad)
            beta[active]+=delta[active]
            active&=np.abs(delta).max(axis=(-2,-1))>=1e-8
            if not active.any():break
        else:raise ValueError('no convergence')
        prob=expit(Z@beta)
        loss=(((prob-y)**2*(1-wt)).sum(axis=2)/ntest).mean(axis=1).ravel()
        out.append(ref-loss)
    return np.stack(out,axis=1).ravel()
