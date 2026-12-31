"""Resample mice, then solve all paired assignment problems again. CACHE SCRATCH OUT [start] [end]."""
from work373 import *
import time
def draw(m,q,o,start=0,end=2000):
    a=rows(m,q)
    a=[t for t in a if t['prep']=='room']
    ids,mid=features(a)
    sets=jobs(a,'room')
    print(len(a),len(ids),len(sets),flush=True)
    rep=q/'bootstrap373'
    rep.mkdir(exist_ok=True)
    assert 0<=start<end<=2000 and start%25==0
    z=time.monotonic()
    for b in range(start,end,25):
        dest=rep/f'b{b}.npy'
        if dest.exists():
            assert np.load(dest,allow_pickle=False).shape==(25,len(sets),4)
            continue
        out=np.full((25,len(sets),4),np.nan)
        for j in range(25):
            r=np.random.default_rng([373,b+j,20261231])
            weights=r.multinomial(len(ids),np.ones(len(ids))/len(ids))[mid]
            for i,(_,_,block) in enumerate(sets):
                x=match(block,weights)
                if x is not None:out[j,i,:]=x
        tmp=rep/f'temp{b}.npy'
        np.save(tmp,out,allow_pickle=False);tmp.replace(dest)
        if b%125==0:print(b+25,time.monotonic()-z,flush=True)
    if end==2000 and all((rep/f'b{b}.npy').exists()for b in range(0,2000,25)):
        x=np.concatenate([np.load(rep/f'b{b}.npy',allow_pickle=False) for b in range(0,2000,25)])
        agg=[]
        assert x.shape==(2000,len(sets),4)
        for i,(key,den,block) in enumerate(sets):
            take=x[:,i,:];take=take[np.isfinite(take[:,0])]
            v=np.quantile(take,[.025,.5,.975],axis=0).T.flatten()if len(take)else np.full(12,np.nan)
            agg.append([*key,len(take),*v])
        dump(o/'cluster373.tsv','prep comparator pA conditioning initial nonempty '+' '.join(k+'_'+str(p) for k in ('n','dlate','dearly','dprob')for p in ('lo','mid','hi')),agg)
if __name__=='__main__':draw(*map(Path,sys.argv[1:4]),*map(int,sys.argv[4:]))
