"""Public M1 somatic responses, cycle 381. Use one BLAS thread, 363/374 scratch.
python drive381.py SCRATCH BLOCKS LO HI, then SCRATCH BLOCKS OUT."""
from current363 import np,col,features,extend,subset,score,Path,sys,csv,time
from work373 import dump
import json
genes=['Kcnb1','Kcnc1','Kcns3','Abcc8']
def make(b,pa,det,mode):
    a=sorted(subset(b,mode,100,joint=True),key=lambda r:r['asset'])
    r=[]
    for q in a:
        t=json.load(open(b/'wavecache374'/(q['asset']+'.json')))['records']
        if str(pa) not in t:continue
        hi=t[str(pa)]
        lo=t['100']['0'][det]
        q.update(early=np.log1p(hi['0'][det]),weak=np.log1p(lo),entry=float(lo>0),late=hi['500'][det])
        r.append(q)
    ids,g=np.unique(col(r,'mouse'),return_inverse=True)
    y=np.array([v['late']>=3 for v in r],float)
    assert 0<y.sum()<len(y)
    x,n=features(r,'identity')
    terms=['log_neg','inverse_neg','negative_v','input_v','weak','entry']
    for adj,extra in [('weak',[]),('initial',['early'])]:
        ds=[extend(r,x,n,terms+extra+t)for t in [[]]+[[k]for k in genes]]
        yield adj,g,y,ds
def run(b,z,lo,hi):
    specs=[(m,a,g,y,ds)for m in ['exon','sum']for a,g,y,ds in make(b,600,1,m)]
    t=time.monotonic()
    path=z/f'm381_{lo}_{hi}.tsv';tmp=path.with_suffix('.partial')
    with tmp.open('w')as f:
        wr=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            for m,a,g,y,ds in specs:
                n=g.max()+1
                w=np.bincount(np.random.default_rng(381000+i).integers(n,size=n),minlength=n)if i else np.ones(n)
                val=score(ds,g,y,w)
                assert np.isfinite(val).all()
                wr([i,m,a,*np.round(val,10)])
            if (i-lo)%20==0:print(i,round(time.monotonic()-t,2),flush=True)
    tmp.replace(path)
def report(b,z,out):
    d={}
    for p in z.glob('m381_*.tsv'):
        for i,m,a,*v in csv.reader(p.open(),delimiter='\t'):
            key=(m,a,int(i))
            assert key not in d
            d[key]=np.asarray(v,float)
    assert len(d)==4*2001
    rows=[];summary=[]
    for m in ['exon','sum']:
        for p in [500,600,800]:
            for det in [0,1,2,3]:
                for a,g,y,ds in make(b,p,det,m):
                    s=score(ds,g,y,np.ones(g.max()+1))
                    rows.append([m,p,det,a,len(y),g.max()+1,int(y.sum()),*s])
                    if p!=600 or det!=1:continue
                    assert np.allclose(d[m,a,0],s)
                    x=np.stack([d[m,a,i]for i in range(1,2001)])
                    for k,gene in enumerate(genes,1):
                        summary.append([m,a,gene,s[0],s[k],*np.quantile(x[:,k],[.025,.5,.975]),sum(x[:,k]>0),sum(x[:,k]>x[:,1])])
    dump(out/'drive381.tsv','mode pA detector adjustment cells mice hit base '+' '.join(genes),rows)
    dump(out/'boot381.tsv','mode adjustment gene loss gain low median high positive exceedsKcnb1',summary)
if __name__=='__main__':
    b,z=map(Path,sys.argv[1:3])
    if len(sys.argv)==5:run(b,z,*map(int,sys.argv[3:]))
    else:report(b,z,Path(sys.argv[3]))
