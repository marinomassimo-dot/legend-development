"""Can held-out litters AND unseen targets recover a mechanistic family?"""
from calibrate import *
import time
def read(directory,site):
    a,w,keys,lab,ll,mice=get(directory,site)
    classes=[g for g in groups if len(groups[g])>1]
    cols=[keys.index(g) for g in genes if g in keys and g not in targets]
    train=sum([groups[c] for c in classes],[])
    idx=[lab.index(g) for g in train+['Wwox','Slc32a1']]
    obs=np.repeat(np.arange(len(classes)),[len(groups[g]) for g in classes])
    assert len(obs)==15
    background=[i for i in range(4,len(lab)) if i not in idx and (w[i]>0).sum()==8 and w[i].sum()>=w[idx[0]].sum()/2]
    selected=idx+background
    return a[selected][:,:,:,cols],w[selected],classes,train,obs,[keys[k] for k in cols]
def folds(a,w,ref,scale):
    pair=np.array(list(combinations(range(8),4)))
    part=np.zeros((len(pair),8))
    part[np.arange(len(pair))[:,None],pair]=1
    means=(part @ a.reshape(len(w),8,-1)).reshape(len(w),len(pair),3,-1)/(w @ part.T)[:,:,None,None]
    ctrl=means[:,:,ref] if ref else means[:,:,1:].mean(2)
    # Require expression in at least 95 percent of background guides in each training split.
    d=np.log2((1+means[:,:,0])/(1+ctrl))
    assert np.isfinite(d).all()
    use=np.quantile(ctrl[17:],.05,axis=0)>=5
    scale_factor=np.std(d[17:],axis=0) if scale else np.ones_like(d[0])
    x=d[:15]*np.where(use,1/np.maximum(scale_factor,.02),0)
    y=d[:17,::-1]*np.where(use,1/np.maximum(scale_factor,.02),0)
    # Cross-fitted difference vectors only, normalize each before pooling by class.
    x/=np.linalg.norm(x,axis=2,keepdims=True)
    y/=np.linalg.norm(y,axis=2,keepdims=True)
    return np.einsum('ipg,jpg->pij',y,x[:15]),np.einsum('ipg,jpg->pij',x[:15],x[:15]),use.sum(axis=1)
def predict(mask,mats):
    sim,gram,_=mats
    n=len(mask)
    out=np.empty((n,len(sim),17,4))
    eye=np.arange(15)
    for k in range(4):
        z=(mask==k).astype(float)
        # Centroid for class k without test target, evaluated on opposite litters.
        dot=(z @ sim.reshape(-1,15).T).reshape(n,len(sim),17)
        gg=(z @ gram.reshape(-1,15).T).reshape(n,len(sim),15)
        den=np.broadcast_to(np.sum(gg*z[:,None],axis=-1)[:,:,None],dot.shape).copy()
        den[:,:,:15]+=z[:,None,:]*(1-2*gg)
        dot[:,:,:15]-=z[:,None,:]*sim[:,eye,eye]
        out[:,:,:,k]=dot/np.sqrt(np.maximum(den,1e-12))
    return np.argmax(out,axis=-1)
def evaluate(masks,pred):
    # Equal weight per family, per training target within each family, then per split.
    counts=np.bincount(masks[0])
    return ((pred[:,:,:15]==masks[:,None,:])/counts[masks][:,None,:]).sum(2)/4
def classify(folder,N):
    rows=[];details=[]
    rng=np.random.default_rng(20261230)
    for site in ('all','PV','SST'):
        a,w,classes,train,o,k=read(folder,site)
        assert np.all(w.sum(1)>0)
        for ref,scale in [(0,1),(1,1),(2,1),(0,0)]:
            m=folds(a,w,ref,scale)
            p=predict(o[None],m)
            val=evaluate(o[None],p)[0]
            null=[]
            # Reuse a single class partition throughout all folds of a draw.
            if ref==0 and scale==1:
                for j in range(0,N,100):
                    q=np.stack([rng.permutation(o) for _ in range(min(100,N-j))])
                    null.extend(evaluate(q,predict(q,m)).mean(1))
            rows.append([site,ref,scale,min(m[2]),max(m[2]),val.mean(),np.quantile(val,.1),np.quantile(val,.9),
                         len(null),np.mean(null) if null else np.nan,np.mean(null>=val.mean()-1e-10) if len(null) else np.nan])
            for i,g in enumerate(train+['Wwox','Slc32a1']):
                details.append([site,ref,scale,g,classes[o[i]] if i<len(o) else 'held_out',*np.bincount(p[0,:,i],minlength=4)])
            print(rows[-1],flush=True)
    save('validation.tsv','site ref scale min_genes max_genes balanced split_p10 split_p90 partitions random_mean random_ge',rows)
    save('predictions.tsv','site ref scale query identity '+' '.join(classes),details)
if __name__=='__main__':classify(sys.argv[1],int(sys.argv[2]))
