"""Cross-fit probe for distinguishability, not an estimator of an intervention effect."""
from tools_vt import *
import numpy as np
from itertools import combinations,product
from collections import defaultdict
names=['Gclc','Gclm','Atp6v1a','Atp6v0a1','Wwox']
markers=['Gss Gpx1 Gsr Glrx3 Prdx2 Slc25a39 G6pdx Pgd Txnrd1 Txn1',
         'Atp6v1f Atp6v1d Atp6v1e1 Atp6v1h Atp6v0c Atp6v0d1 Atp6v1b2 Atp6v1c1 Dmxl2 Wdr7',
         'Syp Sv2a Vamp2 Syn1 Gad1 Gad2 Slc32a1 Syt2 Syt1 Stxbp1']
genes=' '.join(markers).split()
assert len(set(genes))==30 and not set(genes)&set(names)

def feature(z,bins):
    mask=(z['sub'][z['cat'][:,3]]=='052 Pvalb Gaba')&z['cx']&z['inh']
    bands=np.quantile(z['dep'][mask],np.arange(1,bins)/bins)
    tag=z['names'][z['tag']]
    j=mask&np.isin(tag,names+['Non_target','Safe_target'])
    dep=z['dep'][j];labels=tag[j];litter=z['lit'][j]
    data=np.column_stack([z[g][j] for g in genes])*1e6/dep[:,None]
    strata=np.column_stack([z['cat'][j],np.searchsorted(bands,dep)])
    li=np.unique(litter)
    assert len(li)==8
    units=defaultdict(list)
    for k,row in enumerate(strata):units[tuple(row)].append(k)
    reps=np.zeros((5,8,3,30));size=np.zeros((5,8))
    for ix in units.values():
        idx=np.array(ix);rows=labels[idx]
        ctr=[idx[rows==k]for k in ('Non_target','Safe_target')]
        if not min(map(len,ctr)):continue
        l=np.searchsorted(li,litter[ix[0]])
        assert all(litter[ix]==li[l])
        for r,k in enumerate(names):
            same=idx[rows==k]
            if not len(same):continue
            groups=[same]+ctr;w=min(map(len,groups))
            size[r,l]+=w
            reps[r,l]+=w*np.array([data[a].mean(0) for a in groups])
    return reps,size

def predict(tr,y):
    # signed nearest-centroid rule. Use only estimable coordinates per comparison
    # and keep the held-out target independent from choice of every other test row.
    valid=np.isfinite(tr).all(axis=0)&np.isfinite(y)
    if sum(valid)<len(y)//2:return None,None,int(sum(valid))
    a,b=np.mean((tr[:,valid]-y[None,valid])**2,axis=1)
    return (1 if b>a else 0 if b<a else .5),b-a,int(sum(valid))

def main(cache):
    z=np.load(cache/'all_inh.npz')
    out=[];support=[];parts=[]
    for bins in (5,1,10):
        v,w=feature(z,bins)
        for i,k in enumerate(names):
            support.append([bins,k,w[i].sum(),(w[i]>0).sum(),min(w[i]),max(w[i])])
        for weight in ('mass','litter'):
            b=v if weight=='mass' else v/np.maximum(w,1)[:,:,None,None]
            for ref in ('pooled','NT','ST'):
                bg=b[:,:,1:].mean(2) if ref=='pooled' else b[:,:,1 if ref=='NT' else 2]
                for split,(p,q) in enumerate([((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]):
                    store=defaultdict(list)
                    for left in combinations(range(8),4):
                        right=sorted(set(range(8))-set(left))
                        def vec(kk):
                            t=b[:,kk,0,:].sum(1);c=bg[:,kk,:].sum(1)
                            with np.errstate(divide='ignore',invalid='ignore'):return (t-c)/(t+c)
                        train=vec(list(left));test=vec(right)
                        for i,j in product((0,1),repeat=2):
                            tr=train[[p[i],q[j]]]
                            for k in (p[1-i],q[1-j],4):
                                hit,d,n=predict(tr,test[k])
                                if hit is None:continue
                                store[k].append([hit,d,n])
                    score=lambda k:float(np.mean([x[0]for x in store[k]])) if store[k] else np.nan
                    first=np.mean(list(map(score,p)));second=1-np.mean(list(map(score,q)))
                    counts=[len(store[k])for k in range(5)]
                    ok=counts==[140,140,140,140,280]
                    out.append([bins,weight,ref,split,'+'.join(names[x]for x in p),'+'.join(names[x]for x in q),first,second,(first+second)/2,score(4),int(ok),min(u[2]for t in store.values()for u in t)])
                    for k in range(5):
                        parts.append([bins,weight,ref,split,names[k],len(store[k]),score(k)])
    write('path_support','bands label shared litters min_weight max_weight',support)
    write('path_test','bands method ref partition family_A family_B correct_A correct_B balanced Wwox_as_A complete min_dimensions',out)
    write('path_member','bands method ref partition target n held_as_A',parts)
    write('path_panel','block gene',[(i,k)for i,row in enumerate(markers)for k in row.split()])
if __name__=='__main__':main(Path(sys.argv[1]))
