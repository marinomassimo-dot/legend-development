"""Secondary tail audit of the IT KATP gain in cycle 278. Mouse is the resampling unit.
Usage OPENBLAS_NUM_THREADS=1 python3 tail279.py M1_CACHE OUT [resamples=500]
Group summaries only. Outcome-selected control and diagnostic trimming are not prediction rules.
"""
from fold278 import *
def removal(y,p,z,m,mask):
    take=np.where(mask)[0];w=weights(m[take])
    b=(y[take]-p[take]);c=(y[take]-z[take])
    if len(b)==0:return [0,0,np.nan,np.nan,np.nan,np.nan]
    return [len(b),len(np.unique(m[take])),1-w@(c*c)/(w@(b*b)),w@(np.abs(b)-np.abs(c)),w@((np.minimum(2,np.abs(b))**2)-(np.minimum(2,np.abs(c))**2)),w@(np.abs(c)<np.abs(b))]
def boot(x,y,m,counts,lam=.1):
    # Refit scalers and both models within every split, sharing bootstrapped mouse multiplicities.
    valid=np.flatnonzero(counts)
    h=np.array([np.sum(m==g) for g in range(len(counts))])
    ww=counts[m]/h[m]
    total=counts.sum()
    delta=np.zeros(4)
    for left in valid:
        j=(m==left)
        w=ww*(~j)/(total-counts[left])
        obs=np.isfinite(x)
        mu=(w @ np.where(obs,x,0))/np.maximum(w @ obs,1e-12)
        z=np.where(obs,x-mu,0)
        scale=np.sqrt(w@(z*z))
        z/=np.where(scale<1e-9,1,scale)
        c=w@y
        mat=(z.T*w)@z+lam*np.eye(x.shape[1])
        vec=z.T@(w*(y-c))
        def predict(k):
            return c+z[j,:k]@np.linalg.solve(mat[:k,:k],vec[:k])
        b=y[j]-predict(-2);p=y[j]-predict(None)
        delta+=counts[left]*np.array([(b*b).mean(),(p*p).mean(),np.abs(b).mean(),np.abs(p).mean()])/total
    return 1-delta[1]/delta[0],delta[2]-delta[3]
def run(q,out,n):
    results=[];loo=[];bootstrap=[]
    for mode in ['exon','sum']:
        rows=load(q,mode)
        for family in ['IT','Pvalb','Sst']:
            for gap in (20,0,100):
                r=[v for v in rows if v['group']==family and v['gap']==gap and v['prep']=='room']
                m=ids(r);N=len(set(m))
                x=features(r,'work');y=table(r,['dlate']).ravel()
                ref=predict(x,y,m,.1)
                for tag in ('katp','hcn'):
                    mark=table(r,axes[tag]);full=np.c_[x,mark]
                    alt=predict(full,y,m,.1)
                    error=np.abs(ref-y)
                    masks=[('whole',np.ones(len(r),bool)),('quiet',np.array([v['quiet'] for v in r])),('both',(mark>0).all(1))]
                    for th in [90,95,98]:
                        masks.append(('trim_reference_'+str(th),error<=np.percentile(error,th)))
                        masks.append(('trim_outcome_'+str(th),np.abs(y)<=np.percentile(np.abs(y),th)))
                    for cut,mask in masks:
                        results.append([mode,family,gap,tag,cut,(mark[:,0]>0).sum(),(mark[:,1]>0).sum(),*removal(y,ref,alt,m,mask)])
                    if gap!=20:continue
                    gain=boot(full,y,m,np.ones(N))
                    assert np.allclose(gain,removal(y,ref,alt,m,m>=0)[2:4],atol=1e-9)
                    z=np.array([boot(full,y,m,1-(np.arange(N)==g)) for g in range(N)])
                    loo.append([mode,family,tag,N,*gain,*z.min(0),*z.max(0),*np.sum(z>0,0)])
                    if family=='IT' and n>0:
                        rng=np.random.default_rng(792)
                        xy=np.array([boot(full,y,m,w) for w in rng.multinomial(N,[1/N]*N,n)])
                        for i,metric in enumerate(('mse_fraction','mae_mV')):
                            bootstrap.append([mode,family,tag,metric,N,n,gain[i],*np.quantile(xy[:,i],[.025,.25,.5,.75,.975]),np.mean(xy[:,i]>0)])
                    print(mode,family,tag,flush=True)
    dump(out/'tail279.tsv','counts group gap tag subset first_pos second_pos cells mice mse_fraction mae_gain clipped2_sq_gain cell_win',results)
    dump(out/'refit279.tsv','counts group tag mice mse_fraction mae_gain mse_low mae_low mse_high mae_high positive_mse positive_mae',loo)
    if bootstrap:dump(out/'boot279.tsv','counts group tag metric mice n base lo q25 median q75 hi share_positive',bootstrap)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else 500)
