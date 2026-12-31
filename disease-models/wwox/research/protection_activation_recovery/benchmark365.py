"""Public M1 exhaustive transcript comparison, Plan design365.md.
CACHE SCRATCH prepare, SCRATCH START END for fits (end excluded), SCRATCH OUT for summaries.
Prior fixed361.py and external363.py required. One BLAS thread."""
from current363 import np,sys,csv,Path,features,col,subset,extend,MODE,score,PULSES
from collections import Counter
import gzip,json,hashlib,time
from interaction249 import dump
FOCAL='Abcc8 Kcnj11 Kcnq2 Kcnq3 Kcnq5 Kcnb1 Trpm4 Mpst Sqor Ethe1 Gpx1 Gclc Acan Pvalb Nptx2 Gria4'.split()
ADJUST={'identity':[],'R':['log_neg','inverse_neg']}

def prepare(q,b):
    idx={}
    for p in sorted(q.glob('data8*.json')):
        for x in json.load(open(p))['results']:
            idx[x['asset_id']]=x['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
    ref=dict(t.split()[::-1]for t in Path(__file__).with_name('join265.sha256').read_text().splitlines())
    rows=subset(b,'exon',joint=True)
    names=[idx[z['asset']]for z in rows]
    assert len(set(names))==len(rows)==233
    def load(what):
        z=q/('m1_patchseq_'+what+'_counts.csv.gz')
        assert hashlib.sha256(z.read_bytes()).hexdigest()==ref[z.name]
        ans={}
        with gzip.open(z,'rt')as f:
            a=f.readline().strip().split(',')[1:]
            order=[a.index(j)for j in names]
            lib=np.zeros(len(order),float)
            for s in f:
                k,row=s.strip().split(',',1)
                v=np.fromstring(row,sep=',',dtype=np.int64)
                assert len(v)==len(a)
                v=v[order]
                lib+=v
                ans[k]=v if k not in ans else None
        return ans,lib
    ex,u=load('exon')
    it,v=load('intron')
    good=[k for k in sorted(ex)if ex[k] is not None and (k not in it or it[k] is not None)]
    gs=[k for k in good if np.count_nonzero(ex[k])>=20 or k in FOCAL]
    X=np.stack([ex[k]for k in gs])
    Y=np.stack([ex[k]+it.get(k,0)for k in gs])
    # Include genes with no intron row as exon counts in total abundance.
    val=np.stack([np.log1p(1e6*X/u),np.log1p(1e6*Y/(u+v))])
    for j,m in enumerate(MODE):
        r=subset(b,m,joint=True)
        assert [idx[z['asset']] for z in r]==names
        for g in ('Abcc8','Kcnj11','Kcnq5','Acan'):
            assert np.allclose(val[j,gs.index(g)],col(r,g))
    stat=np.column_stack([k.T for k in [(val>0).mean(2),val.mean(2),val.std(2)]])
    print(len(gs),len(good),[g for g in FOCAL if g not in gs],flush=True)
    np.savez(b/'all365.npz',genes=gs,val=val,stat=stat,assets=col(rows,'asset'))

def fit_block(b,lo,hi):
    data=np.load(b/'all365.npz')
    arr=data['val']
    jobs=[]
    for p in PULSES:
        r=subset(b,'exon',p,joint=True)
        r=sorted(r,key=lambda z:z['asset'])
        assert np.array_equal(col(r,'asset'),np.sort(data['assets']))
        y=(col(r,'initial')>0).astype(float)
        ids,g=np.unique(col(r,'mouse'),return_inverse=True)
        assert len(ids)==96
        w=np.ones(len(ids))
        x,n=features(r,'identity')
        for adj,more in ADJUST.items():
            xx,j=extend(r,x,n,more)
            base=score([(xx,j)],g,y,w)[0]
            jobs.append((xx,j,g,y,w,base))
    a=np.argsort(data['assets'])
    path=b/('all365_%05d_%05d.tsv'%(lo,hi))
    tmp=path.with_suffix('.partial')
    start=time.monotonic()
    assert 0<=lo<hi<=arr.shape[1] and not path.exists()
    with tmp.open('w')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            results=[]
            for x,n,g,y,w,base in jobs:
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
    for p in sorted(b.glob('all365_*tsv')):
        for a in csv.reader(p.open(),delimiter='\t'):
            i=int(a[0])
            assert i not in values
            values[i]=[float(x)for x in a[1:]]
    assert sorted(values)==list(range(len(gs)))
    z=np.array([values[i]for i in range(len(gs))]).reshape(len(gs),3,2,2)
    assert np.isfinite(z).all()
    # Check agreement with independent itemized fits at the reference input.
    for a in csv.DictReader(open(Path(__file__).with_name('added364.tsv')),delimiter='\t'):
        if a['group']!='Pvalb' or a['baseline'] not in ADJUST:continue
        for s in ['Abcc8','Kcnj11','Trpm4','Kcnq5','Acan','Pvalb']:
            if s in gs:assert abs(float(a[s])-z[gs.index(s),1,list(ADJUST).index(a['baseline']),MODE.index(a['mode'])])<1.1e-7
    elig=np.rint(k[:,0]*233)>=20
    scale=k[elig].std(0)
    res=[];dist=[]
    for gene in FOCAL:
        if gene not in gs:continue
        g=gs.index(gene)
        dif=np.linalg.norm((k-k[g])/scale,axis=1)
        ix=np.array([x for x in np.argsort(dif,kind='stable') if x!=g and elig[x]])
        for size in (200,500,1000,len(ix)):
            sample=ix[:size]
            dist.append([gene,size,int(elig[g]),dif[sample].max(),*k[g],*k[sample].mean(0)])
            for j,name in enumerate(ADJUST):
                v=z[:,:,j,:]
                for label,row in list(zip(PULSES,v.transpose(1,0,2)))+[('mean',v.mean(1)),('min',v.min(1))]:
                    a=row.min(1)
                    res.append([gene,size,name,label,*row[g],a[g],int(sum(a[sample]>=a[g]-1e-10)),*np.percentile(a[sample],[50,95,99])])
    dump(out/'benchmark365.tsv','gene peers reference pA exon total minimum at_least peer_median peer_p95 peer_p99',res)
    cols='exon_pos total_pos exon_mean total_mean exon_sd total_sd'.split()
    dump(out/'distance365.tsv','gene peers eligible max_dist '+' '.join(cols+['peer_'+x for x in cols]),dist)
if __name__=='__main__':
    if sys.argv[-1]=='prepare':prepare(Path(sys.argv[1]),Path(sys.argv[2]))
    elif len(sys.argv)==4:fit_block(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
    else:merge(*map(Path,sys.argv[1:]))
