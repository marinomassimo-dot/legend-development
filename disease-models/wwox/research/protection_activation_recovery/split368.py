"""Public mosaic. All 70 balanced litter splits. Run CACHE SCRATCH LO HI then SCRATCH OUT.
Subset before matching, both controls retained. No common cuts across training and test."""
from pv366 import *
from opposed import animals
from interaction249 import dump
import time
SPLITS=list(itertools.combinations(range(8),4))
def prep(cache):
    manifest=Path(__file__).with_name('opposed.sha256')
    h,=[l.split()[0]for l in manifest.read_text().splitlines()if l.endswith('media-3.xlsx')]
    assert hashlib.sha256((cache/'media-3.xlsx').read_bytes()).hexdigest()==h
    info=animals(cache/'media-3.xlsx')
    fields={v['name']:v for v in json.load(open(cache/'dataset.json'))['metaFields']}
    def meta(k):
        return np.frombuffer(gzip.decompress((cache/(k+'.gz')).read_bytes()),fields[k]['arrType'].lower())
    def names(k):return [s for s,n in fields[k]['valCounts']]
    def sel(k,v):return meta(k)==names(k).index(v)
    keep=sel('region_level2','Isocortex')&sel('neuron_type','GABA')&sel('predicted_subclass','052 Pvalb Gaba')&(meta('gene_target')>=2)
    src=meta('source')[keep]
    lt,idx=np.unique([info[q][0]for q in names('source')],return_inverse=True)
    litter=idx[src]
    assert len(lt)==8
    ctx=next(context(cache,'pv366.sha256',['CTX_PV']))
    assert np.array_equal(ctx[5],meta('gene_target')[keep])
    return ctx,litter
def blocks(cache,z,lo,hi):
    ctx,litter=prep(cache)
    region,targets,genes,depth,y,codes,keys,ctrl,pools=ctx
    z.mkdir(exist_ok=True,parents=True)
    for i in range(lo,hi):
        path=z/f'focus368_{i:02d}.npz'
        if path.exists():continue
        start=time.monotonic()
        sel=np.isin(litter,SPLITS[i])
        reduced=(*ctx[:7],ctrl[sel[ctrl]],[a[sel[a]]for a in pools])
        counts=np.zeros(len(targets))
        values=np.zeros((len(targets),3,len(genes)))
        for t,ix,a,w in aligned(reduced,5):
            assert sel[ix].all()
            counts[t]=w.sum()/3
            values[t]=np.stack([(w[a==j,None]*y[ix[a==j]]).sum(0)/counts[t] for j in range(3)])
        tmp=path.with_suffix('.partial.npz')
        np.savez(tmp,counts=counts,values=values,genes=genes,focal=targets.index('Wwox'))
        tmp.replace(path)
        print(i,round(time.monotonic()-start,1),flush=True)

def merge(z,out):
    allrows=[];results=[]
    pair=list(itertools.combinations(range(7),2))
    def read(i):
        d=np.load(z/f'focus368_{i:02d}.npz')
        return int(d['focal']),d['counts'],d['values'],d['genes']
    for i,b in enumerate(SPLITS):
        j=SPLITS.index(tuple(sorted(set(range(8))-set(b))))
        wt,w,a,labels=read(i)
        t,u,v,g=read(j)
        assert np.array_equal(labels,g) and wt==t and list(g[:2])==['Kcnq5','Gpx1']
        assert w[wt]>0 and u[wt]>0
        for support in [1.5,2]:
            # Peer pool defined solely on training support. Test coverage filter is separate.
            select=(np.arange(len(w))>=4)&(w+1e-8>=w[wt]/support)&(w<=w[wt]*support+1e-8)
            for tag,index in [('N',[1]),('S',[2]),('avg',[1,2])]:
                def effect(x,metric):
                    ref=x[:,index].mean(1)
                    if metric=='diff':return x[:,0]-ref
                    with np.errstate(divide='ignore',invalid='ignore'):
                        return np.log2(x[:,0]/ref)
                for metric in ('logratio','diff'):
                    x=effect(a,metric);y=effect(v,metric)
                    train=select&np.isfinite(x).all(1)
                    ok=train&(u>0)&np.isfinite(y).all(1)
                    assert ok[wt]
                    keep=np.flatnonzero(train)
                    def contrasts(x):
                        with np.errstate(invalid='ignore'):
                            return np.column_stack([x[:,r]-x[:,s]for r,s in pair])
                    xx=contrasts(x);yy=contrasts(y)
                    peer=keep[keep!=wt]
                    center=np.median(xx[peer],0)
                    sigma=np.median(abs(xx[peer]-center),0)
                    assert np.all(sigma>0)
                    aZ=(xx-center)/sigma
                    bZ=(yy-center)/sigma
                    k=np.abs(aZ).argmax(1)
                    sign=np.where(aZ[np.arange(len(k)),k]>0,1,-1)
                    obs=bZ[np.arange(len(k)),k]*sign
                    oo=obs[wt]
                    # Freeze selection and scale in training. The same peer never contributes to its own test fold via litter.
                    use=ok.copy();use[wt]=False
                    n=int(sum(use))
                    r,s=pair[k[wt]]
                    if sign[wt]<0:r,s=s,r
                    allrows.append([i,j,support,tag,metric,w[wt],u[wt],len(keep)-1,n,
                                    x[wt,0],x[wt,1],y[wt,0],y[wt,1],g[r],g[s],
                                    int(y[wt,0]>0 and y[wt,1]<0),int(y[wt,r]>0 and y[wt,s]<0),
                                    aZ[wt,0],bZ[wt,0],oo,sum(bZ[use,0]>=bZ[wt,0]),sum(obs[use]>=oo),
                                    sum(obs[use]>=bZ[wt,0])])
    h='train test support control metric train_weight test_weight train_peers complete train_K train_G test_K test_G selected_up selected_down signed_fixed signed_selected train_z test_z selected_z peer_fixed peer_selected peer_vs_fixed'
    dump(out/'litter368.tsv',h,allrows)
    for fac,ref,metric in itertools.product([1.5,2],['N','S','avg'],['logratio','diff']):
        rows=[a for a in allrows if a[2:5]==[fac,ref,metric]]
        assert len(rows)==70
        a=np.array([r[15:20]for r in rows])
        q=np.array([r[20:23] for r in rows])/np.array([r[8] for r in rows])[:,None]
        stats=lambda v:[v.min(),np.median(v),v.max()]
        results.append([fac,ref,metric,len(rows),sum(r[13:15]==['Kcnq5','Gpx1']for r in rows),
                        sum(a[:,0]),sum(a[:,1]),sum(a[:,3]>0),sum(a[:,4]>0),
                        *stats(a[:,3]),*stats(a[:,4]),*np.percentile(q,[0,50,100],axis=0).T.ravel()])
    h='support control metric splits chose_fixed fixed_both_signs selected_both_signs fixed_z_positive selected_z_positive'
    h+=' '+' '.join(label+'_'+term for label in ('fixed_z','selected_z','peer_fixed','peer_selected','peer_vs_fixed')for term in ('min','median','max'))
    dump(out/'predict368.tsv',h,results)
if __name__=='__main__':
    if len(sys.argv)==5:blocks(Path(sys.argv[1]),Path(sys.argv[2]),*map(int,sys.argv[3:]))
    else:merge(*map(Path,sys.argv[1:]))
