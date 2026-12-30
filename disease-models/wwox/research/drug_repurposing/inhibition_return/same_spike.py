"""Cross-fitted target contrast conditional on initial response. Exploratory."""
from divergence import read,write,sys,itertools,np,defaultdict


def endpoints(r):
    # trials x target x position. Remove matched-trial products for cross-sweep version.
    n=len(r)
    m=r.mean(axis=0)
    v=m[0,1]*m[1,0]-m[1,1]*m[0,0]
    diag=(r[:,0,1]*r[:,1,0]-r[:,1,1]*r[:,0,0]).mean()
    return np.array([m[0,0]-m[1,0],(m[0,1]-m[0,0])-(m[1,1]-m[1,0]),v,(n*v-diag)/(n-1)])


def splits(r):
    n=len(r);assert 4<=n<=18
    metrics=[]
    for group in itertools.combinations(range(n),n//2):
        a=np.zeros(n,dtype=bool);a[list(group)]=True
        if n%2==0 and not a[0]:continue
        u,w=endpoints(r[a]),endpoints(r[~a])
        metrics.append(np.array([u*w>0,(np.sign(u)*w+np.sign(w)*u)/2,u*w]))
    return np.mean(metrics,axis=0),len(metrics)


def run(path):
    x,i,g,complete,direct,stable=read(path)
    out=[]
    for choice,mask in [('stable',stable),('complete',complete)]:
        shared=defaultdict(list)
        for k in np.flatnonzero(mask&(i[:,7]=='PV-ex')):
            shared[tuple(x[k,:,3].astype(int))].append(k)
        both=defaultdict(list)
        for ids,kk in shared.items():
            for a,b in itertools.combinations(sorted(kk,key=lambda j:int(i[j,0])),2):
                assert i[a,1]==i[b,1] and i[a,3]==i[b,3] and i[a,5]==i[b,5] and i[a,2]!=i[b,2]
                assert i[a,10]==i[b,10] and np.array_equal(x[a,:,9],x[b,:,9])
                both[tuple(i[a,[3,1,0]])+(i[b,0],i[a,10])].append((a,b))
        for name,val in [('response',g['response']),('alternative',g['fit']),('noise',g['noise']),('corrected',g['response']-g['noise'])]:
            for label in ('125','250','500','1000','2000','4000','all'):
                samples=defaultdict(lambda:defaultdict(list));trials=0;sources=set();twins=set();ns=0
                for (pre,cell,a,b,delay),vv in both.items():
                    if label not in ('all',delay) or len(vv)<4:continue
                    r=val[np.array(vv)][:,:,[0,8]]
                    if not np.isfinite(r).all():continue
                    result,n=splits(r)
                    samples[pre][cell].append(result)
                    sources.add((pre,cell));twins.add((a,b));trials+=len(vv);ns+=n
                if len(samples)<2:continue
                avg=np.stack([np.mean([np.mean(q,0) for q in rec.values()],0) for rec in samples.values()])
                for j,contrast in enumerate(['initial','deficit','cross','cross_separate']):
                    agree,signed,product=avg[:,:,j].T
                    leave=(signed.sum()-signed)/(len(avg)-1)
                    out.append([choice,name,contrast,label,len(avg),len(sources),len(twins),trials,ns,
                                *map(float,[agree.mean(),np.median(agree),signed.mean(),product.mean(),min(leave),max(leave)]),
                                int(sum(agree>.75)),int(sum(signed>0))])
    write('same_spike','filter metric contrast gap prefixes cells pair_of_pairs pair_trials split_count mean_agree median_agree orient_mean product_mean orient_omit_min orient_omit_max prefixes_above_075 prefixes_positive',out)


if __name__=='__main__':run(sys.argv[1])
