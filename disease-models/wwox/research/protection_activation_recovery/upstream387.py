"""Public M1 as offset387. SCRATCH OFF REL BLOCKS LO HI, then SCRATCH OFF REL BLOCKS OUT."""
from offset387 import *
from current363 import score
def specs(q,off,rel):
    r,g=load(q,off,rel)
    x,n=features(r,'identity')
    terms=['log_neg','inverse_neg','negative_v','input_v','weak_count','entry','early','silent','quad','mass','first','last100','early100','second100']
    for p in (500,600,800):
        assert all(t['series'][str(p)]['valid'] and t['series']['100']['valid']for t in r)
        for d in (0,1,2):
            z=[np.array(t['series'][str(p)]['series'][d])for t in r]
            bins=np.array([np.histogram(k,bins=np.arange(7)*100)[0]for k in z])
            for i,t in enumerate(r):
                w=sum(v<100 for v in t['series']['100']['series'][d])
                u=z[i][z[i]<400]
                v=t['series'][str(p)]['window'][3]
                t.update(weak_count=np.log1p(w),entry=float(w>0),early=np.log1p(len(u)),silent=float(not len(u)),quad=np.log1p(len(u))**2,mass=len(u),
                         first=np.log1p(u[0])if len(u)else 0.,rest=np.log1p(400-u[-1])if len(u)else 0.,
                         last100=np.log1p(bins[i,3]),early100=np.log1p(bins[i,0]),second100=np.log1p(bins[i,1]),
                         v50=v[0],v5=v[1],v95=v[2],sd=v[3])
            vs=['v50','v5','v95','sd']
            ds=[extend(r,x,n,terms+t)for t in [[],['rest'],vs,vs+['rest']]]
            assert all(np.isfinite(v[0]).all()for v in ds)
            for k in (4,5):yield p,d,k,g,(bins[:,k]>=3).astype(float),ds
def calc(q,f,r,b,lo,hi):
    designs=list(specs(q,f,r));path=b/f'volt_{lo}_{hi}.tsv';tmp=path.with_suffix('.partial')
    t=time.monotonic()
    with tmp.open('w')as file:
        wr=csv.writer(file,delimiter='\t',lineterminator='\n').writerow
        for seq in range(lo,hi):
            n=94
            w=np.bincount(np.random.default_rng(387250+seq).integers(n,size=n),minlength=n)if seq else np.ones(n)
            for p,d,k,g,y,ds in designs:
                vals=score(ds,g,y,w)
                assert np.isfinite(vals).all()
                wr([seq,p,d,k,*np.round([*vals,vals[3]-vals[2],vals[3]-vals[1]],10)])
            if (seq-lo)%20==0:print(seq,round(time.monotonic()-t,1),flush=True)
    tmp.replace(path)
def report_all(q,f,r,b,out):
    dct={}
    for file in sorted(b.glob('volt_*.tsv')):
        for seq,p,d,k,*dat in csv.reader(file.open(),delimiter='\t'):
            key=tuple(map(int,[p,d,k,seq]))
            assert key not in dct
            dct[key]=np.asarray(dat,float)
    assert len(dct)==18*501
    rows=[]
    for p,d,k,g,y,ds in specs(q,f,r):
        b0=np.array([dct[p,d,k,l]for l in range(501)])
        for j0,key in enumerate('baseline rest voltage both rest_after_voltage voltage_after_rest'.split()):
            x=b0[1:,j0]
            rows.append([p,d,k*100,key,len(y),len(np.unique(g)),int(sum(y)),b0[0,j0],*np.quantile(x,[.025,.975]),sum(x>0)])
    dump(out/'upstream387.tsv','pA detector window metric cells mice positive estimate low high above',rows)
if __name__=='__main__':
    args=list(map(Path,sys.argv[1:5]))
    if len(sys.argv)==7:calc(*args,*map(int,sys.argv[5:]))
    else:report_all(*args,Path(sys.argv[5]))
