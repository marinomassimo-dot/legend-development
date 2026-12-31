"""State dependence and raw negative-sweep sensitivity. SCRATCH OUT or SCRATCH BLOCKS LO HI.
See design363.md. One BLAS thread. Prespecified held-out unit is always mouse."""
from pathlib import Path
import math,csv,sys
import numpy as np
from external363 import subset,col,features
from grouped362 import fit,extend,MODE
import time
QC=['identity','voltage','negative']
CAND={'none':[],'Kcnj11':['Kcnj11'],'Abcc8':['Abcc8'],'KATP':['Kcnj11','Abcc8'],
      'Kcnq5':['Kcnq5'],'Kv7':['Kcnq2','Kcnq3','Kcnq5']}
PULSES=(60,100,140)
N=1000

def design(rows):
    x,n=features(rows,'identity')
    for key,more in zip(QC,([],['input_v'],['input_v','negative_v','log_neg','inverse_neg'])):
        yield key,[extend(rows,x,n,more+extra)for extra in CAND.values()]

def score(designs,g,y,w):
    # All copies of the test mouse leave together. Weights applied to held-out mouse means.
    weight=w[g].astype(float)
    out=np.zeros(len(designs))
    for mouse in np.flatnonzero(w):
        hold=g==mouse
        train=weight*(~hold)
        assert not train[hold].any()
        for i,v in enumerate(designs):
            e=fit(*v,y,train)[hold]-y[hold]
            out[i]+=w[mouse]*(e@e)/len(e)
    loss=out/w.sum()
    return np.r_[loss[0],loss[0]-loss[1:]]

def table(b,out):
    with (out/'current363.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write(['cell','pA','mode','endpoint','covariates','cells','mice','firing','baseline_loss',*list(CAND)[1:]])
        for pop in ['Pvalb','IT','Sst']:
            for p in PULSES:
                for mode in MODE:
                    r=subset(b,mode,p,pop,joint=True)
                    ids,g=np.unique(col(r,'mouse'),return_inverse=True)
                    for ep,k in [('entry','initial'),('late','end')]:
                        y=(col(r,k)>0).astype(float)
                        for adj,d in design(r):
                            s=score(d,g,y,np.ones(len(ids),int))
                            write([pop,p,mode,ep,adj,len(r),len(ids),int(sum(y)),*np.round(s,9)])
            print(pop,flush=True)
            f.flush()

def run(b,blocks,lo,hi):
    assert 0<=lo<hi<=N+1
    items=[]
    base=subset(b,'exon',joint=True)
    ids,g=np.unique(col(base,'mouse'),return_inverse=True)
    assert len(base)==233
    for m in MODE:
        for p in PULSES:
            r=subset(b,m,p,joint=True)
            for name in ('asset','mouse'):
                assert np.array_equal(col(base,name),col(r,name))
            for adj,d in design(r):
                y=(col(r,'initial')>0).astype(float)
                items.append((m,p,adj,d,y))
    start=time.monotonic()
    path=blocks/f'resample363_{lo}_{hi}.tsv'
    tmp=path.with_suffix('.partial')
    with tmp.open('w')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write(['i','mode','pA','covariates','baseline_loss',*list(CAND)[1:]])
        for i in range(lo,hi):
            w=np.bincount(np.random.default_rng(3630000+i).integers(len(ids),size=len(ids)),minlength=len(ids))if i else np.ones(len(ids),int)
            for m,p,adj,d,y in items:
                vals=score(d,g,y,w)
                assert np.isfinite(vals).all()
                write([i,m,p,adj,*np.round(vals,9)])
            f.flush()
    tmp.replace(path)
    print(hi,round(time.monotonic()-start,1),flush=True)

def merge(blocks,out):
    z={}
    for path in sorted(blocks.glob('resample363_*tsv')):
        with path.open()as f:
            for r in csv.DictReader(f,delimiter='\t'):
                k=int(r['i']),r['mode'],int(r['pA']),r['covariates']
                assert k not in z
                z[k]=np.array([float(v)for v in list(r.values())[4:]])
    assert len(z)==(N+1)*len(PULSES)*len(MODE)*len(QC)
    with (out/'resample363.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('covariates marker current mode n value q025 median q975 positive'.split())
        for adj in QC:
            # Positive contrasts prefer the model or, for remove, the smaller adjustment set.
            def vector(i,m,p):
                if adj!='negative':return z[i,m,p,adj]
                return z[i,m,p,'negative']
            a=np.array([[[vector(i,m,p)for p in PULSES]for m in MODE]for i in range(N+1)])
            if adj=='negative':
                x=np.array([[[z[i,m,p,'identity']for p in PULSES]for m in MODE]for i in range(N+1)])
                extra={'remove':x-a}
            else:extra={}
            for name,t in {adj:a,**extra}.items():
                for j,marker in enumerate(list(CAND)[1:],1):
                    for tag,h in [(str(p),t[:,:,u,j])for u,p in enumerate(PULSES)]+[('mean',t[:,:,:,j].mean(2)),('min',t[:,:,:,j].min(2))]:
                        for mode,values in [('exon',h[:,0]),('sum',h[:,1]),('both',h.min(1))]:
                            vals=values[1:]
                            write([name,marker,tag,mode,N,values[0],*np.round(np.percentile(vals,[2.5,50,97.5]),9),sum(vals>0)])
if __name__=='__main__':
    a,b=map(Path,sys.argv[1:3])
    if len(sys.argv)>3:run(a,b,*map(int,sys.argv[3:5]))
    elif list(a.glob('resample363_*.tsv')):merge(a,b)
    else:table(a,b)
