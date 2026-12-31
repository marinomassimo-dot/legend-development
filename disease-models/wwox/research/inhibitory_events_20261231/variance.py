"""A technical sensitivity for one six-library panel. No biological inference.
Use only one worker. Random draws are artificial read diagnostics, never extra libraries."""
from pathlib import Path
import numpy as np
from scipy.special import expit,xlogy
from scipy.optimize import minimize
from mixture_fit import axes,tags,rows,save
from itertools import product
import sys,math
def fit(z,y,n,extended=False):
    # Equivalent odds to the linear fractional form at both ends, with log ratios.
    lz=np.log(z)-np.log(z).mean()
    def f(p,query=False):
        a,b,c,k=p
        x=lz+b
        u=lz+c
        odds=a+np.logaddexp(x,0)-np.logaddexp(u,0)
        q=np.stack([odds,odds+k])
        err=n*expit(q)-y
        total=err.sum(axis=0)
        if query:return expit(q)
        return (n*np.logaddexp(q,0)-y*q).sum(), np.array([total.sum(),total@expit(x),-total@expit(u),err[1].sum()])
    a=np.log((y.sum(1)+.5)/((n-y).sum(1)+.5))
    candidates=[(a[0],0.,0.,a[1]-a[0]),(a[0]-3.,2.,-3.,a[1]-a[0]),(a[0]+3.,-4.,2.,a[1]-a[0])]
    def trial(seeds):
        return [minimize(f,p,method='L-BFGS-B',bounds=[(-38,38)]*4,jac=True,
                         options={'ftol':1e-12,'gtol':1e-7,'maxiter':240})for p in seeds]
    results=trial(candidates)
    if extended:results.extend(trial([(a[0]-max(b,0)+max(c,0),b,c,a[1]-a[0])for b,c in product((-10,-4,0,4,10),repeat=2)]))
    best=min(results,key=lambda v:v.fun)
    q=f(best.x,True)
    return q,dev(y,n,q),int(not best.success),max(0,min(i.fun for i in results[:3])-best.fun)
def dev(y,n,p):
    return float(2*(xlogy(y,y/(n*p))+xlogy(n-y,(n-y)/(n*(1-p)))).sum())
def free(y,n):
    # Six separate proportions with one common difference of log odds between edges.
    def f(par):
        a=np.array([par[:6],par[:6]+par[6]])
        e=n*expit(a)-y
        return (n*np.logaddexp(a,0)-y*a).sum(),np.r_[e.sum(axis=0),e[1].sum()]
    b=minimize(f,np.zeros(7),method='BFGS',jac=True)
    return dev(y,n,expit(np.array([b.x[:6],b.x[:6]+b.x[6]])))
def run(reps):
    ax={r['axis']:np.array([float(r[k])for k in tags])for r in rows('ordinal_levels.tsv')if r['axis']in axes}
    choice={(r['quality'],r['contrast'].split('_')[-1]):r for r in rows('choices.tsv')if 'SNAP'in r['contrast']}
    lines=[];pred=[]
    for rule in ['exact','Q20']:
        y,v=[np.array([[int(choice[rule,q][name+'_'+k]) for k in tags]for q in ('entry','exit')])for name in ('selected','alternative')]
        n=y+v
        for ai,name in enumerate(axes):
            p,d,fail,optim=fit(ax[name],y,n,True)
            for i,edge in enumerate(('entry','exit')):
                for j,k in enumerate(tags):pred.append([rule,name,edge,k,y[i,j],n[i,j],p[i,j],y[i,j]-n[i,j]*p[i,j]])
            for ri,rho in enumerate((0,.01,.05)):
                seed=310920+1000*ai+10*ri+int(rule=='exact')
                rng=np.random.default_rng(seed)
                values=[];nonconv=0;gap=0
                for it in range(reps):
                    k=1/rho-1 if rho else None
                    q=rng.beta(p*k,(1-p)*k) if rho else p
                    _,val,issue,bias=fit(ax[name],rng.binomial(n,q),n,it%50==0)
                    values.append(val)
                    nonconv+=issue
                    gap=max(gap,bias)
                tail=sum(x>=d for x in values)
                r=(tail+1)/(len(values)+1)
                lines.append([rule,name,rho,seed,reps,d,free(y,n),tail,r,math.sqrt(r*(1-r)/reps),
                              *np.quantile(values,[.5,.95]),fail,optim,nonconv,gap])
                print(*lines[-1][:9],flush=True)
    save('variance.tsv','rule axis rho seed draws deviance free_shift_deviance as_large fraction MCse median q95 observed_fit_warning extra_gain draw_warnings max_spot_gain',lines)
    save('variance_fit.tsv','rule axis junction sample selected n fitted_share residual_reads',pred)
if __name__=='__main__':run(int(sys.argv[1])if len(sys.argv)>1 else 1024)
