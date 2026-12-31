"""Public M1 whole-transcript specificity check. SCRATCH LO HI then SCRATCH OUT.
Use one BLAS thread. Uses outputs prepared by fixed361, external363, benchmark365 and excursion374."""
from last367 import np,sys,csv,Path,features,col,subset,extend,MODE,score,FOCAL,EXTRA,time
from work373 import dump
import json
genes=list(dict.fromkeys(FOCAL+EXTRA+'Kcnc1 Kcnc2 Kcnc3 Kcnc4 Scn1a Scn8a Hcn1 Hcn2 Kcnma1 Glrx Txn Slc7a11'.split()))
defs=['cross','local20','local40']
def jobs(b,pa=600):
    d=np.load(b/'all365.npz',allow_pickle=False)
    ref=list(d['assets'])
    r=sorted(subset(b,'exon',joint=True),key=lambda z:z['asset'])
    assert len(r)==233 and list(col(r,'asset'))==sorted(ref)
    rr=[];counts=[];ix=[]
    for q in r:
        z=json.loads((b/'wavecache374'/(q['asset']+'.json')).read_text())['records']
        if str(pa)not in z:continue
        rr.append(q)
        ix.append(ref.index(q['asset']))
        counts.append(z[str(pa)]['500'][:3])
    arr=d['val'][:,:,ix]
    assert arr.shape==(2,15409,len(rr))
    names=list(d['genes'])
    for k in ('Kcnq5','Kcnj11','Gpx1','Kcnc1'):
        assert np.allclose(arr[0,names.index(k)],col(rr,k))
    x,n=features(rr,'identity')
    x,n=extend(rr,x,n,['negative_v','log_neg','inverse_neg'])
    mice,g=np.unique(col(rr,'mouse'),return_inverse=True)
    w=np.ones(len(mice))
    targets=[]
    for y in (np.array(counts)>=3).T.astype(float):
        targets.append((y,score([(x,n)],g,y,w)[0]))
    return x,n,g,w,targets,arr,names
def block(b,lo,hi):
    x,n,g,w,targets,arr,names=jobs(b)
    assert 0<=lo<hi<=len(names)
    f=b/f'strong375_{lo:05}_{hi:05}.tsv'
    tmp=f.with_suffix('.partial')
    assert not f.exists()
    t=time.monotonic()
    # A stopped batch may resume from its last complete row in an unchanged scratch run.
    offset=lo
    if tmp.exists():
        existing=tmp.read_text()
        assert existing.endswith('\n')
        for row in csv.reader(existing.splitlines(),delimiter='\t'):
            assert int(row[0])==offset and len(row)==7 and np.all(np.isfinite(np.array(row[1:],float)))
            offset+=1
        assert offset<=hi
    with tmp.open('a')as stream:
        put=csv.writer(stream,delimiter='\t',lineterminator='\n').writerow
        for i in range(offset,hi):
            from batch375 import together
            results=together(x,n,g,w,targets,arr[:,i])
            if (i-lo)%100==0 or i+1==hi:
                audit=[]
                for y,base in targets:
                    for m in range(2):
                        v=np.column_stack([x[:,:n],arr[m,i],x[:,n:]])
                        audit.append(score([(x,n),(v,n+1)],g,y,w)[1])
                assert np.allclose(audit,results,atol=1.1e-8,rtol=0)
            assert np.isfinite(results).all()
            put([i,*np.round(results,10)])
            if (i-lo)%50==0:
                stream.flush()
                print(i,hi,round(time.monotonic()-t,1),flush=True)
    tmp.replace(f)
    print('done',lo,hi,round(time.monotonic()-t,1),flush=True)
def aggregate(b,out):
    x,n,g,w,targets,arr,names=jobs(b)
    baseline=[[label,len(y),len(w),int(y.sum()),float(base)] for label,(y,base) in zip(defs,targets)]
    data={}
    for path in sorted(b.glob('strong375_*.tsv')):
        for line in csv.reader(path.open(),delimiter='\t'):
            i=int(line[0]);assert i not in data
            data[i]=[float(q)for q in line[1:]]
    assert sorted(data)==list(range(len(names)))
    z=np.array([data[i]for i in range(len(names))])
    assert z.shape==(15409,6) and np.isfinite(z).all()
    for gene in ['Kcnq5','Abcc8','Kcnj11','Kcnc1','Gpx1','Kcnb1']:
        i=names.index(gene)
        for j,(y,base) in enumerate(targets):
            for m in range(2):
                new=np.column_stack([x[:,:n],arr[m,i],x[:,n:]])
                gain=score([(x,n),(new,n+1)],g,y,w)[1]
                assert abs(gain-z[i,2*j+m])<1.1e-8
    stat=np.column_stack([v.T for v in [(arr>0).mean(2),arr.mean(2),arr.std(2)]])
    elig=np.rint(stat[:,0]*len(g))>=20
    scale=stat[elig].std(0)
    gains=z.min(1)
    results=[]
    for gene in genes:
        if gene not in names:
            print('not in screen',gene)
            continue
        i=names.index(gene)
        dif=np.linalg.norm((stat-stat[i])/scale,axis=1)
        ix=np.array([k for k in np.argsort(dif,kind='stable') if k!=i and elig[k]])
        for size in (500,len(ix)):
            sample=ix[:size]
            results.append([gene,size,int(elig[i]),int((arr[0,i]>0).sum()),*z[i],gains[i],sum(gains[sample]>=gains[i]-1e-10),sum(gains[sample]>0),*np.percentile(gains[sample],[50,95,99])])
    dump(out/'focal375.tsv','gene peers eligible detected cross_exon cross_total moderate_exon moderate_total strict_exon strict_total minimum at_least positive p50 p95 p99',results)
    dump(out/'strong375.tsv','endpoint n mice observed brier',baseline)
    dump(out/'counts375.tsv','group n positive',[[k,sum(t),sum(gains[t]>0)] for k,t in [('all',np.ones(len(z),bool)),('eligible',elig),('focal',np.isin(names,genes)),('focal_eligible',np.isin(names,genes)&elig)]])
if __name__=='__main__':
    if len(sys.argv)==4:block(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
    else:aggregate(*map(Path,sys.argv[1:]))
