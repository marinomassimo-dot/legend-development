"""Public M1 timing vs initial count on matched recordings. See design383.md.
Run single BLAS thread. SCRATCH FEATURES BLOCKS LO HI, then SCRATCH FEATURES BLOCKS OUT."""
from common382 import designs as original
from drive381 import *
NAMES=['last_ms','first_ms','front','v80','both','last_after_v']
def models(q,b):
    a=sorted(subset(q,'exon',100,joint=True),key=lambda q:q['asset'])
    r=[k for k in a if all(str(j)in json.load(open(q/'wavecache374'/(k['asset']+'.json')))['records']for j in (500,600,800))]
    assert len(r)==227
    for t in r:t['freq']=json.load(open(b/(t['asset']+'.json')))['features']
    x,n=features(r,'identity')
    terms=['log_neg','inverse_neg','negative_v','input_v','weak','entry','early','silent','quad']
    for p,d,g,y,base in original(q):
        assert np.array_equal(g,np.unique(col(r,'mouse'),return_inverse=True)[1])
        for k,t in enumerate(r):
            w=t['freq']['100'][d][0]
            cnt,first,last,f,v,late=t['freq'][str(p)][d]
            assert (late>=3)==y[k]
            t.update(weak=np.log1p(w),entry=float(w>0),early=np.log1p(cnt),silent=float(cnt==0),quad=np.log1p(cnt)**2,front=f-cnt/2,first_ms=first,last_ms=last,v80=v)
        assert np.allclose(extend(r,x,n,terms[:-2])[0],base[1][0])
        extra=[[],['last_ms'],['first_ms'],['front'],['v80'],['v80','last_ms']]
        ds=[extend(r,x,n,terms+t)for t in extra]
        assert all(np.isfinite(v[0]).all() for v in ds)
        yield p,d,g,y,ds
def calc(q,b,z,lo,hi):
    specs=list(models(q,b));path=z/f'c383_{lo}_{hi}.tsv';tmp=path.with_suffix('.partial')
    t=time.monotonic()
    with tmp.open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            n=specs[0][2].max()+1
            w=np.bincount(np.random.default_rng(383010+i).integers(n,size=n),minlength=n)if i else np.ones(n)
            for p,d,g,y,ds in specs:
                vals=score(ds,g,y,w)
                assert np.isfinite(vals).all()
                wr([i,p,d,*np.round([*vals,vals[5]-vals[4]],10)])
            if (i-lo)%50==0:print(i,round(time.monotonic()-t,1),flush=True)
    tmp.replace(path)
def report_all(q,b,z,out):
    v={}
    for file in sorted(z.glob('c383_*.tsv')):
        for i,p,d,*data in csv.reader(file.open(),delimiter='\t'):
            key=(int(p),int(d),int(i))
            assert key not in v
            v[key]=np.asarray(data,float)
    assert len(v)==9*2001
    rows=[];allz=[]
    for p,d,g,y,ds in models(q,b):
        a=np.array([v[p,d,i]for i in range(2001)])
        allz.append(a)
        for k,tag in enumerate(NAMES,1):
            s=a[1:,k]
            rows.append([p,d,len(y),g.max()+1,int(y.sum()),tag,a[0,0],a[0,k],*np.quantile(s,[.025,.5,.975]),sum(s>0)])
    dump(out/'clocks383.tsv','pA detector cells mice target added loss gain lo median hi positive',rows)
    x=np.stack(allz)
    rows=[]
    for j,k in enumerate(NAMES,1):
        for ix,label in [([1,4,7],'inputs20'),([3,4,5],'detectors600'),(list(range(9)),'all')]:
            s=x[ix,:,j].min(0)
            rows.append([k,label,s[0],*np.quantile(s[1:],[.025,.5,.975]),sum(s[1:]>0)])
    dump(out/'minimum383.tsv','added scope gain lo median hi all_positive',rows)
if __name__=='__main__':
    q,b,z=map(Path,sys.argv[1:4])
    if len(sys.argv)==6:calc(q,b,z,*map(int,sys.argv[4:]))
    else:report_all(q,b,z,Path(sys.argv[4]))
