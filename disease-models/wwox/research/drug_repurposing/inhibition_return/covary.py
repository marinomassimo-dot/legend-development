"""Common versus local variability. Reuse shared stimuli from IR4, preserving pair identities."""
import sys
import itertools
from collections import defaultdict
import numpy as np
from transfer import read,write

def coupled(x,i,stable):
    shared=defaultdict(list)
    for k in np.flatnonzero(stable&(i[:,7]=='PV-ex')&(i[:,10]=='250')):
        shared[tuple(x[k,:,3].astype(int))].append(k)
    both=defaultdict(list)
    for ids,v in shared.items():
        for a,b in itertools.combinations(sorted(v,key=lambda j:int(i[j,0])),2):
            assert i[a,1]==i[b,1] and i[a,3]==i[b,3] and i[a,5]==i[b,5] and i[a,2]!=i[b,2]
            assert np.array_equal(x[a,:,9],x[b,:,9])
            both[tuple(i[a,[3,1,0]])+(i[b,0],)].append((a,b))
    out=[(k,np.array(v)) for k,v in sorted(both.items()) if len(v)>=4]
    assert len(out)==len({k[0] for k,v in out})==6
    return [v for k,v in out]

def test(path):
    x,i,g,_,_,s=read(path)
    samples=coupled(x,i,s)
    rng=np.random.default_rng(4110)
    permutations=[rng.random((20000,len(idx))).argsort(1) for idx in samples]
    rows=[]
    for field in ('response','fit','noise'):
        a=g[field]
        for name,y in [('delta',a[:,8]-a[:,0]),('initial',a[:,0]),('return',a[:,8]),
                       ('late',(a[:,9:]-a[:,1:4]).mean(1))]:
            corr=[]
            null=[]
            for idx,shuffle in zip(samples,permutations):
                z=y[idx]
                z=z-z.mean(0)
                den=np.sqrt((z*z).sum(0))
                assert (den>0).all()
                u,v=(z/den).T
                corr.append((u*v).sum())
                null.append((u*v[shuffle]).sum(1))
            n=np.mean(null,axis=0)
            r=np.array(corr)
            loo=(r.sum()-r)/(len(r)-1)
            rows.append([field,name,len(r),sum(map(len,samples)),r.mean(),np.median(r),int((r>0).sum()),
                         loo.min(),loo.max(),*np.quantile(n,[.025,.975]),(1+(n>=r.mean()).sum())/(1+len(n))])
    write('covary','field slot prefixes paired_sweeps mean_r median_r positive omit_min omit_max shuffled_low shuffled_high tail_ge',rows)

if __name__=='__main__':test(sys.argv[1])
