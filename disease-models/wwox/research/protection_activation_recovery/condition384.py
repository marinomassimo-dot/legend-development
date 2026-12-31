"""Public M1 timing after count and weak response. Use 383 features and block syntax, up to 1001.
No waveforms or single-cell data exported."""
from clocks383 import *
from current363 import fit
def prepare(q,b):
    rows=sorted(subset(q,'exon',100,joint=True),key=lambda q:q['asset'])
    r=[k for k in rows if all(str(j)in json.load(open(q/'wavecache374'/(k['asset']+'.json')))['records']for j in (500,600,800))]
    for t in r:t['freq']=json.load(open(b/(t['asset']+'.json')))['features']
    x,n=features(r,'identity')
    for p,d,g,y,base in original(q):
        assert np.array_equal(g,np.unique(col(r,'mouse'),return_inverse=True)[1])
        for k,t in enumerate(r):
            w,a,_,_,_,_=t['freq']['100'][d]
            cnt,first,last,f,v,late=t['freq'][str(p)][d]
            assert (late>=3)==y[k]
            t.update(weak=np.log1p(w),entry=float(w>0),weak_ms=a,early=np.log1p(cnt),silent=float(cnt==0),quad=np.log1p(cnt)**2,front=f-cnt/2,first_ms=first,cnt=cnt)
            for h in (2,5,10,15):t['above'+str(h)]=max(0,cnt-h)
        features0=['log_neg','inverse_neg','negative_v','input_v','early','silent','quad','cnt','above2','above5','above10','above15','weak','entry','weak_ms']
        ds=[extend(r,x,n,features0+t)for t in [[],['first_ms'],['front'],['front','first_ms']]]
        assert all(np.isfinite(v[0]).all() for v in ds)
        tags=np.array([[t['cnt'],t['entry'],t['first_ms']]for t in r])
        # Exact within-count comparisons between cells from different mice, among early responders.
        dist=[]
        for policy in ('count','count_weak'):
            a,w,tm=tags.T
            ii,jj=np.where((g[:,None]!=g)&(a[:,None]==a)&(a[:,None]>0)&(tm[:,None]<tm))
            if policy=='count_weak':
                good=w[ii]==w[jj];ii,jj=ii[good],jj[good]
            dist.append((ii,jj))
        yield p,d,g,y,ds,dist
def estimate(v,y,weight):
    x,n=v
    center=np.average(x,weights=weight,axis=0)
    z=center.copy();z[n-1]+=1
    pr=fit(np.vstack([x,center,z]),n,np.r_[y,0,0],np.r_[weight,0,0])[-2:]
    return np.diff(np.log(pr/(1-pr)))[0]
def calc384(q,b,z,lo,hi):
    specs=list(prepare(q,b));path=z/f'c384_{lo}_{hi}.tsv';tmp=path.with_suffix('.partial')
    t=time.monotonic()
    with tmp.open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            n=specs[0][2].max()+1
            w=np.bincount(np.random.default_rng(384010+i).integers(n,size=n),minlength=n)if i else np.ones(n)
            for p,d,g,y,ds,dist in specs:
                vals=score(ds,g,y,w)
                beta=[estimate(ds[k],y,w[g])for k in [1,3]]
                compare=[]
                for l,r in dist:
                    a=w[g[l]]*w[g[r]]
                    compare.append(np.average(y[l]-y[r],weights=a)if a.sum() else np.nan)
                assert np.isfinite(vals).all() and np.isfinite(beta).all()
                wr([i,p,d,*np.round([*vals,vals[3]-vals[2],*beta,*compare],10)])
            if (i-lo)%50==0:print(i,round(time.monotonic()-t,1),flush=True)
    tmp.replace(path)
def report384(q,b,z,out):
    v={}
    for file in sorted(z.glob('c384_*.tsv')):
        for i,p,d,*data in csv.reader(file.open(),delimiter='\t'):
            key=(int(p),int(d),int(i))
            assert key not in v
            v[key]=np.asarray(data,float)
    assert len(v)==9*1001
    rows=[];pair=[]
    for p,d,g,y,ds,dist in prepare(q,b):
        a=np.array([v[p,d,i]for i in range(1001)])
        for k,tag in enumerate(['initial','first','front','both','first_over_front','beta','beta_over_front','exact','exact_with_weak']):
            s=a[1:,k];s=s[np.isfinite(s)]
            rows.append([p,d,len(y),g.max()+1,int(y.sum()),tag,a[0,k],*np.quantile(s,[.025,.5,.975]),sum(s>0),len(s)])
        for tag,(l,r) in zip(['count','count_weak'],dist):
            idx=np.unique(np.r_[l,r])
            pair.append([p,d,tag,len(idx),len(np.unique(g[idx])),len(l),sum(y[l]>y[r]),sum(y[l]<y[r]),(y[l]-y[r]).mean()])
    dump(out/'condition384.tsv','pA detector cells mice target metric estimate lo median hi positive valid',rows)
    dump(out/'pairs384.tsv','pA detector matching cells mice comparisons earlier_only later_only delta',pair)
if __name__=='__main__':
    q,b,z=map(Path,sys.argv[1:4])
    if len(sys.argv)==6:calc384(q,b,z,*map(int,sys.argv[4:]))
    else:report384(q,b,z,Path(sys.argv[4]))
