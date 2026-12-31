"""Public patch seq. Use the fixed361, external363, benchmark365 prepare workflow.
SCRATCH START END for fits. SCRATCH OUT to verify and report. One BLAS thread."""
from benchmark365 import np,sys,csv,Path,features,col,subset,extend,MODE,score,PULSES,FOCAL,dump,time
ADJ=['resistance','early']
EXTRA='Cth Cbs Gsr Gclm Gss Tst Grin1 Grin2a Grin2b Grin2d Nptxr Kcns3 Kcnb2'.split()
def jobs(b):
    ref=np.load(b/'all365.npz')['assets']
    for p in PULSES:
        r=sorted(subset(b,'exon',p,joint=True),key=lambda z:z['asset'])
        assert np.array_equal(col(r,'asset'),np.sort(ref))
        y=(col(r,'end')>0).astype(float)
        ids,g=np.unique(col(r,'mouse'),return_inverse=True)
        assert len(ids)==96
        w=np.ones(len(ids))
        x,n=features(r,'identity')
        for q in r:
            assert np.isclose(q['initial'],np.log1p(q['base'][3]))
            q.update(hit=float(q['initial']>0),loghit=q['initial'])
        for adj in ADJ:
            xx,j=extend(r,x,n,['log_neg','inverse_neg']+(['hit','loghit']if adj=='early'else []))
            base=score([(xx,j)],g,y,w)[0]
            yield xx,j,g,y,w,base
def block(b,lo,hi):
    data=np.load(b/'all365.npz')
    arr=data['val']
    specs=list(jobs(b))
    a=np.argsort(data['assets'])
    path=b/('late367_%05d_%05d.tsv'%(lo,hi))
    tmp=path.with_suffix('.partial')
    start=time.monotonic()
    assert 0<=lo<hi<=arr.shape[1] and not path.exists()
    with tmp.open('w')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            results=[]
            for x,n,g,y,w,base in specs:
                mats=[(np.column_stack([x[:,:n],arr[m,i,a],x[:,n:]]),n+1)for m in range(2)]
                s=score(mats,g,y,w)
                results.extend([base-s[0],base-s[0]+s[1]])
            write([i,*np.round(results,10)])
            if (i-lo)%50==0:
                f.flush()
                print(i,hi,round(time.monotonic()-start,1),flush=True)
    tmp.replace(path)
    print('done',lo,hi,round(time.monotonic()-start,1),flush=True)
def merge(b,out):
    d=np.load(b/'all365.npz')
    gs=list(d['genes'])
    k=d['stat']
    values={}
    for p in sorted(b.glob('late367_*tsv')):
        for a in csv.reader(p.open(),delimiter='\t'):
            i=int(a[0])
            assert i not in values
            values[i]=[float(x)for x in a[1:]]
    assert sorted(values)==list(range(len(gs)))
    z=np.array([values[i]for i in range(len(gs))]).reshape(len(gs),3,2,2)
    assert np.isfinite(z).all()
    specs=list(jobs(b))
    arr=d['val']
    a=np.argsort(d['assets'])
    check=[]
    for j,(x,n,g,y,w,base) in enumerate(specs):
        for s in ('Abcc8','Kcnj11','Kcnq5','Acan','Gpx1','Kcnb1'):
            i=gs.index(s)
            for m in range(2):
                new=np.column_stack([x[:,:n],arr[m,i,a],x[:,n:]])
                ans=score([(x,n),(new,n+1)],g,y,w)[1]
                assert abs(ans-z[i,j//2,j%2,m])<1.1e-8
        check.append([PULSES[j//2],ADJ[j%2],len(y),len(w),int(y.sum()),base])
    dump(out/'baseline367.tsv','pA adjustment n mice active loss',check)
    elig=np.rint(k[:,0]*233)>=20
    scale=k[elig].std(0)
    res=[]
    for gene in FOCAL+EXTRA:
        if gene not in gs:continue
        g=gs.index(gene)
        dif=np.linalg.norm((k-k[g])/scale,axis=1)
        ix=np.array([x for x in np.argsort(dif,kind='stable') if x!=g and elig[x]])
        for size in (500,len(ix)):
            sample=ix[:size]
            for j,name in enumerate(ADJ):
                v=z[:,:,j,:]
                for label,row in list(zip(PULSES,v.transpose(1,0,2)))+[('both',v[:,1:].min(1))]:
                    a=row.min(1)
                    res.append([gene,size,int(elig[g]),name,label,*row[g],a[g],int(sum(a[sample]>=a[g]-1e-10)),sum(a[sample]>0),*np.percentile(a[sample],[50,95,99])])
    dump(out/'last367.tsv','gene peers eligible reference pA exon total minimum at_least positive peer_median peer_p95 peer_p99',res)
if __name__=='__main__':
    if len(sys.argv)==4:block(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
    else:merge(*map(Path,sys.argv[1:]))
