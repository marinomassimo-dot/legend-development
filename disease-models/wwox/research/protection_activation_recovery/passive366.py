"""Public M1. Paired robustness of absolute-input marker gain.
SCRATCH BLOCKS LO HI, then BLOCKS OUT; inputs from external363.py. One BLAS thread."""
from current363 import np,sys,csv,Path,features,col,subset,extend,score,MODE,fit
from interaction249 import dump
import time
N=2000
ADJ=['R','nonlinear','lower']
PA=[100,140]

def prepare(b,m,p):
    def group(temp):
        prev={k['asset']:k for k in subset(b,m,p-40,temp=temp,joint=True)}
        rows=subset(b,m,p,temp=temp,joint=True)
        for t in rows:
            r=t['log_neg']-np.log(100)
            v=(t['input_v']+65)/10
            a=prev[t['asset']]
            assert a['mouse']==t['mouse']
            t.update(r2=r*r,v2=v*v,rv=r*v,lower_n=a['initial'],lower_any=float(a['initial']>0),lower_v=a['input_v'])
        return rows
    r=group('room');w=group('warm')
    assert set(col(r,'mouse')).isdisjoint(col(w,'mouse'))
    rows=r+w
    ids,g=np.unique(col(rows,'mouse'),return_inverse=True)
    y=(col(rows,'initial')>0).astype(float)
    names=col(rows,'mouse')
    assert (len(r),len(w),len(ids))==(233,10,101)
    x,n=features(rows,'identity')
    terms=['log_neg','inverse_neg']
    xs=[]
    for tag in ADJ:
        if tag=='nonlinear':terms+=['input_v','negative_v','r2','v2','rv']
        if tag=='lower':terms+=['lower_v','lower_any','lower_n']
        xs.append([extend(rows,x,n,terms+t)for t in [[],['Abcc8']]])
    return xs,names,y,len(r)

def run(b,z,lo,hi):
    rows=[];start=time.monotonic()
    for p in PA:
        for m in MODE:
            xs,names,y,n=prepare(b,m,p)
            ids,g=np.unique(names[:n],return_inverse=True)
            assert len(ids)==96
            for tag,d in zip(ADJ,xs):rows.append((p,m,tag,[(x[:n],i)for x,i in d],y[:n],g))
    assert 0<=lo<hi<=N+97
    fn=z/f'b366_{lo}_{hi}.tsv';tmp=fn.with_suffix('.partial')
    with tmp.open('w')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            if i<=96:
                wt=np.ones(96,int)
                if i:wt[i-1]=0
            else:
                wt=np.bincount(np.random.default_rng(3661000+i).integers(96,size=96),minlength=96)
            for p,m,t,d,y,g in rows:
                loss,gain=score(d,g,y,wt)
                assert np.isfinite(gain+loss)
                write([i,p,m,t,round(loss,10),round(gain,10)])
            if (i-lo)%50==0:
                f.flush()
                print(i,hi,round(time.monotonic()-start,1),flush=True)
    tmp.replace(fn)
    print('done',lo,hi,round(time.monotonic()-start,1),flush=True)

def merge(b,z,out):
    d={}
    for path in sorted(z.glob('b366_*.tsv')):
        for i,p,m,t,r,v in csv.reader(path.open(),delimiter='\t'):
            key=(int(i),int(p),m,t)
            assert key not in d
            d[key]=[float(r),float(v)]
    assert len(d)==(97+N)*len(PA)*len(MODE)*len(ADJ)
    summary=[];transfer=[]
    anchors={}
    for row in csv.DictReader(open(Path(__file__).with_name('benchmark365.tsv')),delimiter='\t'):
        if row['reference']=='R'and row['gene']=='Abcc8'and row['pA'] in ('100','140'):
            anchors[int(row['pA'])]=[float(row[k])for k in ('exon','total')]
    for t in ADJ:
        q=np.array([[[d[i,p,m,t]for m in MODE]for p in PA]for i in range(97+N)])
        for k,p in enumerate(PA):
            if t=='R':assert np.allclose(q[0,k,:,1],anchors[p],atol=1.1e-7)
            for j,m in enumerate(MODE):
                xs,names,y,n=prepare(b,m,p)
                ids,g=np.unique(names[n:],return_inverse=True)
                w=(np.arange(len(y))<n).astype(float)
                prob=[fit(x,a,y,w)[n:]for x,a in xs[ADJ.index(t)]]
                def ave(z):return np.bincount(g,weights=z)/np.bincount(g)
                err=[ave((pr-y[n:])**2) for pr in prob]
                dif=err[0]-err[1]
                transfer.append([p,m,t,len(g),len(ids),int(sum(y[n:])),*map(np.mean,prob),err[0].mean(),err[1].mean(),dif.mean(),sum(dif>0)])
        for tag,z0 in zip(['100','140','140minus100'],[q[:,0],q[:,1],q[:,1]-q[:,0]]):
            for m,rows in zip([*MODE,'both'],[z0[:,0],z0[:,1],z0.min(1)]):
                v=rows[:,1];omit=v[1:97];sample=v[97:]
                summary.append([t,tag,m,rows[0,0]if m!='both'else np.nan,v[0],omit.min(),omit.max(),sum(omit>0),N,
                                *np.percentile(sample,[2.5,50,97.5]),sum(sample>0)])
    dump(out/'passive366.tsv','adjustment pA mode baseline gain omit_lo omit_hi omit_positive n_boot q025 q50 q975 boot_positive',summary)
    dump(out/'warm366.tsv','pA mode adjustment cells mice active pred_base pred_extended loss_base loss_extended gain mice_improved',transfer)

if __name__=='__main__':
    b,z=map(Path,sys.argv[1:3])
    if len(sys.argv)==5:run(b,z,*map(int,sys.argv[3:]))
    else:merge(b,z,Path(sys.argv[3]))
