"""Between-cell comparison during a continuous stimulus, 384 cell selection and detector definitions.
SCRATCH FEATURES REL BLOCKS LO HI, or SCRATCH FEATURES REL BLOCKS OUT, one BLAS thread."""
from drive381 import *
from current363 import score,fit
def designs(q,feat,rel):
    r=sorted([u for u in subset(q,'exon',100,joint=True)if (rel/(u['asset']+'.json')).exists()],key=lambda u:u['asset'])
    r=[k for k in r if all(str(j)in json.load(open(q/'wavecache374'/(k['asset']+'.json')))['records']for j in (500,600,800))]
    m,g=np.unique(col(r,'mouse'),return_inverse=True)
    assert (len(r),len(m))==(227,94)
    for t in r:
        z=json.load(open(rel/(t['asset']+'.json')))
        s=json.load(open(feat/(t['asset']+'.json')))
        assert z['digest']==s['digest']
        t['spikes']=z['features'];t['weak']=s['features']
    x,n=features(r,'identity')
    terms=['log_neg','inverse_neg','negative_v','input_v','weak_count','entry','early','silent','quad','mass','first']
    for p in (500,600,800):
        for d in (0,1,2):
            z=[np.array(t['spikes'][str(p)][d])for t in r]
            bins=np.array([np.histogram(k,bins=np.arange(7)*100)[0]for k in z])
            assert all(np.all(np.diff(v)>0)for v in z)
            h=bins[:,:4].sum(1)
            for i,t in enumerate(r):
                w=t['weak']['100'][d][0]
                u=z[i][z[i]<400]
                assert len(u)==h[i]
                t.update(weak_count=np.log1p(w),entry=float(w>0),early=np.log1p(len(u)),silent=float(not len(u)),quad=np.log1p(len(u))**2,mass=len(u),
                         first=np.log1p(u[0])if len(u)else 0.,rest=np.log1p(400-u[-1])if len(u)else 0.,
                         last100=np.log1p(bins[i,3]),early100=np.log1p(bins[i,0]),second100=np.log1p(bins[i,1]))
            ds=[extend(r,x,n,terms+t)for t in [[],['rest'],['last100','early100','second100'],['last100','early100','second100','rest']]]
            assert all(np.isfinite(v[0]).all()for v in ds)
            lag=col(r,'rest')
            i,j=np.where((g[:,None]!=g)&(h[:,None]==h)&(h[:,None]>0)&(lag[:,None]>lag))
            for k in [4,5]:
                yield p,d,k,g,bins[:,k],ds,(i,j),h,lag
def calc(q,f,r,b,lo,hi):
    specs=list(designs(q,f,r));path=b/f'pause_{lo}_{hi}.tsv';tmp=path.with_suffix('.partial')
    t=time.monotonic()
    with tmp.open('w')as file:
        wr=csv.writer(file,delimiter='\t',lineterminator='\n').writerow
        for seq in range(lo,hi):
            n=94
            w=np.bincount(np.random.default_rng(387250+seq).integers(n,size=n),minlength=n)if seq else np.ones(n)
            for p,d,k,g,a,ds,(i,j),h,lag in specs:
                y=(a>=3).astype(float)
                vals=score(ds,g,y,w)
                assert np.isfinite(vals).all()
                more=[]
                for good in [np.ones(len(i),bool),lag[i]>np.log1p(50)]:
                    l,m=i[good],j[good]; weights=w[g[l]]*w[g[m]]
                    for x in [a,(a==0).astype(float),y]:
                        more.append(np.average(x[l]-x[m],weights=weights) if weights.sum()else np.nan)
                wr([seq,p,d,k,*np.round([*vals,vals[3]-vals[2],*more],10)])
            if (seq-lo)%20==0:print(seq,round(time.monotonic()-t,1),flush=True)
    tmp.replace(path)
def report(q,f,r,b,out):
    dct={}
    for file in sorted(b.glob('pause_*.tsv')):
        for seq,p,d,k,*dat in csv.reader(file.open(),delimiter='\t'):
            key=tuple(map(int,[p,d,k,seq]))
            assert key not in dct
            dct[key]=np.asarray(dat,float)
    assert len(dct)==18*1001
    rows=[]
    for p,d,k,g,a,ds,(i,j),h,lag in designs(q,f,r):
        b0=np.array([dct[p,d,k,l]for l in range(1001)])
        for j0,key in enumerate('baseline rest bins both rest_after_bins count zero reach count50 zero50 reach50'.split()):
            u=np.array([True]*len(i))if j0<8 else lag[i]>np.log1p(50)
            eligible=np.unique(np.r_[i[u],j[u]]) if j0>=5 else np.arange(len(g))
            x=b0[1:,j0];x=x[np.isfinite(x)]
            ci=np.quantile(x,[.025,.975])if len(x)else ['NA','NA']
            rows.append([p,d,k*100,key,len(eligible),len(np.unique(g[eligible])),sum(u)if j0>=5 else 0,int(sum(a>=3)),b0[0,j0],*ci,len(x)])
    dump(out/'pause387.tsv','pA detector window metric cells mice pairs reached_all estimate low high defined',rows)
if __name__=='__main__':
    args=list(map(Path,sys.argv[1:5]))
    if len(sys.argv)==7:calc(*args,*map(int,sys.argv[5:]))
    else:report(*args,Path(sys.argv[5]))
