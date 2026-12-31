"""Full time × time transfer. 100 ms overlapping bins, starts every 50 ms.
Cache only per-session accuracy and probability summaries. No best-bin test.
"""
from contexts import *
starts=np.arange(-770,481,50)
def render(row,z,n):
    k,idx,y,fold,_=events(z)
    s=split(y,idx,fold);lab=y[idx[0]]
    for reg in areas:
        c=counts(z,reg,n,idx,k,starts)
        for bi,b in enumerate(blocks):
            x=np.sqrt(c[bi].astype('d'))
            a=diagacc(decode(x,lab,s,True))
            v=diagacc(decode(x,lab,s,False))[:,:,:,0]
            assert np.allclose(v,np.diagonal(a,axis1=2,axis2=3))
            if reg=='VISp' and bi==0:
                # The two key offsets must reproduce the short calculation
                for m in (-170,30):
                    assert m in starts
            u=(c[bi]>0).mean(axis=(1,3))
            yield dict(file=row['file'],mouse=row['mouse'],first=row['first'],units=n,area=reg,block=b),a,u
def execute(n):
    dest=root/('time'+str(n));dest.mkdir(exist_ok=True)
    for r in roster():
        path=dest/(r['file']+'.npz')
        if path.exists():continue
        for z,nu in datasets(r,'reserve' if n==16 else ''):
            h,a,u=map(list,zip(*render(r,z,n)))
            tmp=path.with_suffix('.tmp.npz')
            np.savez(tmp,head=json.dumps(h),a=np.array(a),u=np.array(u))
            tmp.replace(path)
            print(stamp(),n,r['file'],flush=True)
def load(n):
    dest=root/('time'+str(n))
    for r in roster():
        path=dest/(r['file']+'.npz')
        if not path.exists():continue
        with np.load(path)as z:
            for head,a,u in zip(json.loads(str(z['head'])),z['a'],z['u']):yield head,a,u
def aggregate(out,n):
    allr=[];t=defaultdict(list);sz=len(starts)
    assert (starts==30).any() and (starts==-170).any()
    c={(r['file'],r['area'],r['block'],r['ms']):r for r in read(out/f'crossfit{n}.tsv') if r['style']=='pattern'}
    for head,a,u in load(n):
        diag=scores(np.diagonal(a,axis1=2,axis2=3))
        for j,m in enumerate(starts):
            if m in (-170,30):
                q=c[head['file'],head['area'],head['block'],str(m)]
                assert max(abs(w[j]-float(q[k]))for k,w in diag.items())<1e-7
            allr.append(dict(**head,ms=m,prob=round(u[0,j]-u[1,j],8),**{k:round(v[j],8) for k,v in diag.items()}))
        t[head['first'],head['area'],head['block']].append((a,u))
    assert len(allr)==(98 if n==8 else 86)*4*sz
    dump(out/f'time{n}.tsv',allr)
    curves=[];grids=[]
    for (f,reg,b),arrays in t.items():
        a,u=map(np.asarray,zip(*arrays));l=len(a)
        h=dict(first=f,area=reg,block=b,mice=l)
        r=scores(a.mean(axis=0))
        for j,m in enumerate(starts):
            for i,v in enumerate(starts):
                grids.append(dict(**h,train_ms=m,test_ms=v,**{k:round(w[j,i],7) for k,w in r.items() if k in ['GG','NN','NG','GN','same','swap']}))
        vals=scores(np.diagonal(np.moveaxis(a,0,2),axis1=-2,axis2=-1))
        vals['prob']=u[:,0]-u[:,1]
        rng=np.random.default_rng(128090+n)
        weights=rng.multinomial(l,[1/l]*l,size=10000)/l
        for key,x in vals.items():
            mu=x.mean(axis=0)
            bs=weights@x;err=bs-mu
            band=np.quantile(np.max(np.abs(err),axis=1),.95)
            for i,m in enumerate(starts):
                lo,hi=np.quantile(bs[:,i],[.025,.975])
                curves.append(dict(**h,measure=key,ms=m,up=int((x[:,i]>1e-10).sum()),median=round(float(np.median(x[:,i])),7),mean=round(mu[i],7),low=round(lo,7),high=round(hi,7),radius=round(band,7)))
    dump(out/f'curves{n}.tsv',curves);dump(out/f'grids{n}.tsv',grids)
if __name__=='__main__':
    n=int(sys.argv[2])
    if 'collect' in sys.argv:execute(n)
    if 'build' in sys.argv:aggregate(Path(sys.argv[1]),n)
