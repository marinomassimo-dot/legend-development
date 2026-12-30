"""Finite conditional randomization diagnostic. Neither exchangeability nor absence of selection is claimed."""
from perturb import *
from features import pan
def columns(p):
    groups={k:v for k,v in pan.items() if k not in ('other',)and len(v)>=2 and set(v)<=set(p.genes)}
    names=['m_'+k for k in groups]
    vs=[p.cpm[:,[p.genes.index(g) for g in v]].sum(1)for v in groups.values()]
    return p.genes+names,np.column_stack([p.cpm,*vs])
def permute(pool,k,n,rng):
    # Uniform k-subsets, preserving whole rows without replacement.
    if k==1:return pool[rng.integers(len(pool),size=n)]
    out=np.zeros((n,pool.shape[1]))
    for start in range(0,n,512):
        sl=slice(start,min(n,start+512))
        pick=np.argpartition(rng.random((sl.stop-start,len(pool))),k-1,axis=1)[:,:k]
        out[sl]=pool[pick].sum(1)
    return out/k
def distribution(p,site,side,n,rng,cols,base=False):
    dif=np.zeros((n,cols.shape[1]))
    mean=np.zeros((2,cols.shape[1]));var=np.zeros(cols.shape[1]);ret=0;cells=0
    for key,w,ix in p.pairs(site,5):
        h=ix[0];j=ix[side]
        k=len(h)
        if base and (len(j)<=k or len(ix[3-side])<=k):continue
        ref=cols[j] if base else cols[np.r_[h,j]]
        count=len(ref)
        ret+=w;cells+=len(h)
        var+=w**2*(1/k+1/(count-k))*ref.var(0,ddof=1)
        mean+=w*np.stack([cols[h].mean(0),cols[j].mean(0)])
        avg=ref.mean(0)
        dif+=w*(permute(ref,k,n,rng)-avg)*(count/(count-k))
    assert ret>0
    return mean/ret,ratio(mean[0]-mean[1],np.sqrt(var)),ratio(dif,np.sqrt(var)),ret,cells
def main(cache,n,seed):
 p=Perturb(cache)
 names,cols=columns(p)
 out=[];ranks=[]
 for i,site in enumerate(['PV','SST','cortex_I','cortex_E','hip_I','hip_E']):
    for j in (1,2):
        for base in (False,True) if i==0 else (False,):
            rng=np.random.default_rng(seed+100*i+2*j+int(base))
            u,y,sim,w,count=distribution(p,site,j,n,rng,cols,base)
            for family,idx0 in [('gene',range(len(p.genes))),('module',range(len(p.genes),len(names)))]:
                idx=[h for h in idx0 if np.isfinite(y[h])]
                high=np.max(np.abs(sim[:,idx]),axis=1)
                rank=sorted(idx,key=lambda h:-abs(y[h]))
                for r,h in enumerate(rank,1):
                    feat=names[h]
                    if r<=3:ranks.append([site,j,int(base),family,r,feat,y[h],sum(high>=abs(y[h])-1e-10),n])
                    if family=='gene' and feat not in selected:continue
                    f=float(u[0,h]/u[1,h]) if u[1,h]>0 else None
                    raw=int(np.count_nonzero(np.abs(sim[:,h])>=abs(y[h])-1e-10))
                    multi=int(np.count_nonzero(high>=abs(y[h])-1e-10))
                    out.append([site,j,int(base),family,feat,w,count,len(idx),r,*u[:,h],f,y[h],raw,multi,n,(raw+1)/(n+1),(multi+1)/(n+1)])
            print(site,j,base,w,count,flush=True)
 write('label_screen','site control controls_only family feature weight n_w tested rank mean_W mean_ctrl ratio z hits max_hits permutations raw_tail max_tail',out)
 write('label_top','site control controls_only family rank feature z max_hits permutations',ranks)
if __name__=='__main__':main(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
