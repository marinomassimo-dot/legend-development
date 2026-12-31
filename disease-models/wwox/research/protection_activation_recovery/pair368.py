"""Public M1 marker complementarity. Uses last367 inputs. One BLAS thread.
SCRATCH BLOCKS LO HI (0 to 1001, half open) then SCRATCH BLOCKS OUT."""
from last367 import np,sys,csv,Path,features,col,subset,extend,MODE,score,PULSES,dump,time
from late357 import fit
TAGS=['base','Kcnq5','Gpx1','contrast','add','product']
TASKS=['entry_id','entry_R','late_R_known']
TARGETS=[100,140]
N=1000

def items(b,full=False):
    for p in (PULSES if full else TARGETS):
        for m in MODE:
            r=sorted(subset(b,m,p,joint=True),key=lambda z:z['asset'])
            assert len(r)==233
            ids,g=np.unique(col(r,'mouse'),return_inverse=True)
            assert len(ids)==96
            for q in r:
                assert np.isclose(q['initial'],np.log1p(q['base'][3]))
                q.update(hit=float(q['initial']>0),delta=q['Kcnq5']-q['Gpx1'],product=q['Kcnq5']*q['Gpx1'])
            x,n=features(r,'identity')
            for tag in TASKS:
                more=[] if tag=='entry_id' else ['log_neg','inverse_neg']
                if tag=='late_R_known':more+=['hit','initial']
                y=(col(r,'end' if tag=='late_R_known'else 'initial')>0).astype(float)
                cols=[[],['Kcnq5'],['Gpx1'],['delta'],['Kcnq5','Gpx1'],['Kcnq5','Gpx1','product']]
                designs=[extend(r,x,n,more+z)for z in cols]
                assert all(np.isfinite(v).all() for v,_ in designs)
                yield p,m,tag,g,y,designs

def block(b,z,lo,hi):
    specs=list(items(b))
    assert 0<=lo<hi<=N+1
    z.mkdir(exist_ok=True,parents=True)
    file=z/f'pair368_{lo}_{hi}.tsv';tmp=file.with_suffix('.partial')
    start=time.monotonic()
    with tmp.open('w')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        for i in range(lo,hi):
            w=np.bincount(np.random.default_rng(3683100+i).integers(96,size=96),minlength=96)if i else np.ones(96,int)
            for p,m,t,g,y,d in specs:
                v=score(d,g,y,w)
                assert np.isfinite(v).all()
                write([i,p,m,t,*np.round(v,10)])
            if (i-lo)%20==0:print(i,hi,round(time.monotonic()-start,1),flush=True)
    tmp.replace(file)
    print('done',lo,hi,round(time.monotonic()-start,1),flush=True)
def direct(b,out):
    base=[]
    for p,m,t,g,y,d in items(b,True):
        for k in (4,16):
            vals=[]
            for x,n in d:
                errs=[]
                for mouse in range(96):
                    test=g==mouse
                    pred=fit(x,n,y,(~test).astype(float),alpha=k)
                    errs.append(np.mean((pred[test]-y[test])**2))
                vals.append(np.mean(errs))
            base.append([p,m,t,k,vals[0],*(vals[0]-np.array(vals[1:]))])
    dump(out/'single368.tsv','pA mode outcome penalty loss '+' '.join(TAGS[1:]),base)
    return base

def report(b,z,out):
    base=direct(b,out)
    a=np.full((N+1,2,2,3,6),np.nan)
    for path in z.glob('pair368_*tsv'):
        for i,p,m,t,*row in csv.reader(path.open(),delimiter='\t'):
            x=a[int(i),TARGETS.index(int(p)),MODE.index(m),TASKS.index(t)]
            assert np.isnan(x).all()
            x[:]=list(map(float,row))
    assert np.isfinite(a).all()
    for p,m,t,k,*v in base:
        if p in TARGETS and k==4:
            assert np.allclose(a[0,TARGETS.index(p),MODE.index(m),TASKS.index(t)],v,atol=2e-9)
    valid={r['gene']+r['pA']:r for r in csv.DictReader(open(out/'last367.tsv'),delimiter='\t') if r['reference']=='early'and r['peers']=='500'}
    for j,p in enumerate(TARGETS):
        for k in (1,2):
            r=valid[TAGS[k]+str(p)]
            assert np.allclose(a[0,j,:,2,k],[float(r[c]) for c in ('exon','total')],atol=1.1e-7)
    rows=[]
    for j,t in enumerate(TASKS):
        v=a[:,:,:,j,:].copy()
        v[...,0]=0
        for i in range(1,len(TAGS)):
            names=['base']
            if i>=3:names+=['best_single_or_base']
            if i==5:names+=['add']
            for name in names:
                ref={'base':v[...,0],'best_single_or_base':v[...,:3].max(-1),'add':v[...,4]}[name]
                u=(v[...,i]-ref).min(2)
                for q,k in [('100',u[:,0]),('140',u[:,1]),('both',u.min(1))]:
                    rows.append([t,TAGS[i],name,q,k[0],N,sum(k[1:]>0),*np.percentile(k[1:],[2.5,50,97.5])])
    dump(out/'pair368.tsv','outcome term against pA gain_min n_boot positive q025 median q975',rows)
if __name__=='__main__':
    b,z=map(Path,sys.argv[1:3])
    if len(sys.argv)==5:block(b,z,*map(int,sys.argv[3:]))
    elif sys.argv[3]=='direct':direct(b,z)
    else:report(b,z,Path(sys.argv[3]))
