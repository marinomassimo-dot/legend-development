"""Reassign Wwox versus NT or ST only. The complementary control supplies the fixed reference templates."""
from recognition import *
from random_check import sets,permute
def rand(d,z,c,mode,side,N,rng):
    arms=sets(z,c,mode)
    names,w,b=matrix(d,mode,c)
    lit,litkey=np.unique(z.lit,return_inverse=True)
    s=splits()
    ix=[list(names).index(g)for g in refs]
    cross=3-side
    responses=norm(transform(np.einsum('ml,flhr->fmhr',s,b[ix[1:]]),cross))[:,::-1]
    obs=norm(transform(np.einsum('ml,lhr->mhr',s,b[ix[0]]),side))
    def score(y):
        return np.median(np.einsum('pmr,qmr->pqm',y,responses),axis=2)
    truth=score(obs[None])[0]
    # verify two reconstructions of the original contrasts before label randomization
    l=load('recognition_links.tsv','mode site refs guide')
    tag='NT_ST' if side==1 else 'ST_NT'
    assert np.allclose(truth,[float(l[mode,c,tag,g]['median'])for g in refs[1:]],atol=1e-8)
    emp=np.zeros((8,2,len(readouts)));weight=np.zeros(8)
    prep=[]
    for m in sorted(arms):
        for h,a in arms[m]:
            j=litkey[m]
            x=np.r_[a[0],a[side]]
            k=len(a[0])
            v=z.y[x]
            cols=np.column_stack([v[:,[prepare.features.index(g) for g in genes.split()]].sum(1)for genes in readouts.values()])
            emp[j,0]+=h*cols[:k].mean(0);emp[j,1]+=h*cols[k:].mean(0)
            weight[j]+=h
            prep.append((h,j,k,cols,cols.sum(0)))
    assert np.array_equal(weight,w[ix[0]]) and np.allclose(emp,b[ix[0]][:,[0,side]])
    store=[]
    for first in range(0,N,512):
        n=min(N-first,512)
        val=np.zeros((n,8,2,len(readouts)))
        for h,j,k,v,sm in prep:
            mean=permute(v,k,n,rng);val[:,j,0]+=h*mean
            val[:,j,1]+=h*(sm-k*mean)/(len(v)-k)
        data=np.einsum('ml,plhr->pmhr',s,val,optimize=True)
        a=norm(transform(data,1))
        store.append(score(a))
    dist=np.concatenate(store);mx=dist.max(1)
    for i,g in enumerate(refs[1:]):
        yield [mode,c,tag,g,N,truth[i],np.sum(dist[:,i]>=truth[i]),np.sum(mx>=truth[i]),np.median(dist[:,i]),np.quantile(dist[:,i],.95),np.quantile(mx,.95)]
def run(d,N):
    z=init(d)
    out=[];rng=np.random.default_rng(13201106)
    for mode,c,side in product(('guide','state'),('PV','I','E'),(1,2)):
        out.extend(rand(d,z,c,mode,side,N,rng));print(mode,c,side,out[-12][5:8],flush=True)
    write('recognition_null','mode site refs guide n median raw_ge max15_ge null_median null95 max95',out)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
