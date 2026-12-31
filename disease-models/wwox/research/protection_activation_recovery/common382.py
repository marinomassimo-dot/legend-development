"""One fixed set for current, early count and late event detection. No cell-level export.
Same public cache as 381. python common382.py SCRATCH BLOCKS LO HI or SCRATCH BLOCKS OUT."""
from drive381 import *
def designs(b):
    a=sorted(subset(b,'exon',100,joint=True),key=lambda q:q['asset'])
    r=[]
    for q in a:
        t=json.load(open(b/'wavecache374'/(q['asset']+'.json')))['records']
        if not all(str(j)in t for j in [500,600,800]):continue
        q['rec']=t;r.append(q)
    ids,g=np.unique(col(r,'mouse'),return_inverse=True)
    x,n=features(r,'identity')
    terms=['log_neg','inverse_neg','negative_v','input_v','weak','entry']
    for p in (500,600,800):
        for d in (0,1,2):
            for q in r:
                lo=q['rec']['100']['0'][d]
                hi=q['rec'][str(p)]
                q.update(weak=np.log1p(lo),entry=float(lo>0),early=np.log1p(hi['0'][d]),latecount=hi['500'][d])
            y=(col(r,'latecount')>=3).astype(float)
            assert 0<y.sum()<len(y)
            extra=[[],['early'],['early','Kcnb1'],['early','Kcnc1']]
            ds=[extend(r,x,n,terms+t)for t in extra]
            yield p,d,g,y,ds
def calc(b,z,lo,hi):
    specs=list(designs(b));path=z/f'c382_{lo}_{hi}.tsv';tmp=path.with_suffix('.partial')
    t=time.monotonic()
    with tmp.open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            n=specs[0][2].max()+1
            w=np.bincount(np.random.default_rng(382010+i).integers(n,size=n),minlength=n)if i else np.ones(n)
            for p,d,g,y,ds in specs:
                vals=score(ds,g,y,w)
                assert np.isfinite(vals).all()
                wr([i,p,d,*np.round([vals[0],vals[1],vals[2]-vals[1],vals[3]-vals[1]],10)])
            if (i-lo)%50==0:print(i,round(time.monotonic()-t,1),flush=True)
    tmp.replace(path)
def report_all(b,z,out):
    v={}
    for file in sorted(z.glob('c382_*.tsv')):
        for i,p,d,*data in csv.reader(file.open(),delimiter='\t'):
            key=(int(p),int(d),int(i))
            assert key not in v
            v[key]=np.asarray(data,float)
    assert len(v)==9*2001
    rows=[];allz=[]
    for p,d,g,y,ds in designs(b):
        a=np.array([v[p,d,i]for i in range(2001)])
        allz.append(a)
        for k,tag in enumerate(['initial','Kcnb1','Kcnc1'],1):
            s=a[1:,k]
            rows.append([p,d,len(y),g.max()+1,int(y.sum()),tag,a[0,0],a[0,k],*np.quantile(s,[.025,.5,.975]),sum(s>0)])
    dump(out/'common382.tsv','pA detector cells mice target added loss gain lo median hi positive',rows)
    x=np.stack(allz)
    rows=[]
    for j,k in enumerate(['initial','Kcnb1','Kcnc1'],1):
        for ix,label in [([1,4,7],'all_inputs20'),([3,4,5],'all_detectors600'),(list(range(9)),'all')]:
            s=x[ix,:,j].min(0)
            rows.append([k,label,s[0],*np.quantile(s[1:],[.025,.5,.975]),sum(s[1:]>0)])
    dump(out/'minimum382.tsv','added scope gain lo median hi all_positive',rows)
if __name__=='__main__':
    b,z=map(Path,sys.argv[1:3])
    if len(sys.argv)==5:calc(b,z,*map(int,sys.argv[3:]))
    else:report_all(b,z,Path(sys.argv[3]))
