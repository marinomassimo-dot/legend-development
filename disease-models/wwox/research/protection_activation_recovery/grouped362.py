"""Public M1. Nested grouped comparison. Single BLAS thread. See design362.md.
Fit with SCRATCH BLOCKS LO HI, including zero and excluding HI. Merge with BLOCKS OUT."""
from pathlib import Path
import numpy as np
from late357 import features,extend,fit,col,countmean
import csv,sys,json
from collections import Counter
import time,os
MODE=('exon','sum')
ENDS=('entry','end','end_known')
REGIONS={'passive':'','KATP':'Kcnj11 Abcc8','Kv7':'Kcnq2 Kcnq3 Kcnq5','Kv2':'Kcnb1 Kcnb2 Kcns3',
         'HCN':'Hcn1 Hcn2','input':'Acan Gria4 Nptxr','carbon':'Mpc1 Mpc2 Pdha1 Sirt3'}
APPEND={'sulfur':'Cbs Cth Mpst Sqor Ethe1 Tst','GSH':'Gpx1 Gsr Gclc Gclm Gss'}
TESTS=['identity',*REGIONS,'selected',*APPEND]
N=2000
CONTROL=100

def read(q,mode,pa=100,group='Pvalb',detector='base',temp='room'):
    raw=json.loads((q/('fixed_'+mode+'.json')).read_text())
    rows=[r for r in raw if r['group']==group and r['prep']==temp and r['pA']==pa and r['keep']]
    assert len(rows)==len(set(r['asset']for r in rows))
    for r in rows:
        r['initial']=np.log1p(r[detector][3])
        r['end']=int(r[detector][4]>0)
    return rows

def specs(rows,endpoint):
    add=['initial'] if endpoint=='end_known' else []
    y=col(rows,'initial')>0 if endpoint=='entry' else col(rows,'end')>0
    a,b=features(rows,'passive')
    simple,m=features(rows,'identity')
    designs={'identity':extend(rows,simple,m,add)}
    for key,genes in REGIONS.items():
        fields=['input_v',*add,*genes.split()]
        designs[key]=extend(rows,a,b,fields)
        for tag,panel in APPEND.items():
            designs[(key,tag)]=extend(rows,a,b,fields+panel.split())
    assert all(np.isfinite(v[0]).all() for v in designs.values())
    return y.astype(float),designs

def fold_draw(gsize,index,resample):
    rng=np.random.default_rng(3620000+index)
    w=np.bincount(rng.integers(gsize,size=gsize),minlength=gsize)if resample else np.ones(gsize,int)
    ids=np.flatnonzero(w)
    pairs=[]
    for hold in np.array_split(rng.permutation(ids),8):
        mask=w.copy()
        mask[hold]=0
        train=np.flatnonzero(mask)
        inner=[]
        for val in np.array_split(rng.permutation(train),4):
            support=mask.copy()
            support[val]=0
            assert len(val)and support.sum()and not support[hold].any()
            inner.append((support,val))
        pairs.append((mask,hold,inner))
    assert np.array_equal(np.sort(np.concatenate([t[1]for t in pairs])),ids)
    return w,pairs

def score(g,y,design,drawing):
    w,pairs=drawing
    cells=np.bincount(g)
    names=list(REGIONS)
    outer=np.zeros(len(TESTS))
    selected=np.zeros(len(REGIONS),int)
    for mask,hold,inner in pairs:
        def evaluate(support,test,keys):
            train=support[g].astype(float)
            q=np.zeros_like(w,dtype=float)
            q[test]=w[test]/cells[test]
            assert not np.any(q[g]*train)
            a=q[g]
            return np.array([a@((fit(*design[k],y,train)-y)**2)for k in keys])
        loss=sum(evaluate(s,t,names)for s,t in inner)
        j=loss.argmin()
        key=names[j]
        selected[j]+=w[hold].sum()
        o=evaluate(mask,hold,['identity',*names,*[(key,tag)for tag in APPEND]])
        outer+=np.r_[o[:len(names)+1],o[1+j],o[len(names)+1:]]
    assert sum(selected)==sum(w)
    return np.r_[outer,selected]/sum(w)

def run(q,blocks,lo,hi):
    assert 0<=lo<hi<=N+CONTROL+1
    items=[]
    base=read(q,'exon')
    mice,g=np.unique(col(base,'mouse'),return_inverse=True)
    assert (len(base),len(mice))==(235,96)
    for k in MODE:
        obs=read(q,k)
        for label in ('asset','mouse','initial','end'):
            assert np.array_equal(col(base,label),col(obs,label))
        for task in ENDS:
            data=specs(obs,task)
            assert sum(data[0])==(106 if task=='entry'else 98)
            items.append((k,task,*data))
    dest=blocks/f'refit362_{lo}_{hi}.tsv'
    tmp=dest.with_suffix('.partial')
    start=time.monotonic()
    with tmp.open('w')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write(['index','mode','endpoint',*TESTS,*['share_'+s for s in REGIONS]])
        for i in range(lo,hi):
            drawing=fold_draw(len(mice),i,0<i<=N)
            for k,task,y,d in items:
                outcome=score(g,y,d,drawing)
                assert np.isfinite(outcome).all()and outcome.min()>=0 and outcome.max()<=1
                write([i,k,task,*np.round(outcome,11)])
            if (i-lo)%10==0:f.flush()
    tmp.replace(dest)
    print(hi,round(time.monotonic()-start,1),flush=True)

def merge(blocks,out):
    d={}
    for path in sorted(blocks.glob('refit362_*.tsv')):
        with path.open()as f:
            for r in csv.DictReader(f,delimiter='\t'):
                key=int(r['index']),r['mode'],r['endpoint']
                assert key not in d
                d[key]={k:float(v)for k,v in list(r.items())[3:]}
    assert len(d)==(N+1+CONTROL)*len(MODE)*len(ENDS)
    with (out/'grouped362.tsv').open('w',newline='')as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('endpoint mode predictor baseline loss delta boot025 boot50 boot975 boot_gain alloc_lo alloc_mean alloc_hi alloc_gain share0 share_boot share_alloc'.split())
        for endpoint in ENDS:
            for mode in MODE:
                def vec(k):
                    return np.array([d[i,mode,endpoint][k]for i in range(N+CONTROL+1)])
                for model in TESTS[1:]:
                    ref='identity'if model=='passive'else 'selected'if model in APPEND else 'passive'
                    x=vec(model)
                    delta=vec(ref)-x
                    b=delta[1:N+1]
                    a=delta[N+1:]
                    share=[]
                    if model in REGIONS:
                        v=vec('share_'+model)
                        share=np.round([v[0],v[1:N+1].mean(),v[N+1:].mean()],7)
                    vals=[x[0],delta[0],*np.percentile(b,[2.5,50,97.5]),np.mean(b>0),a.min(),a.mean(),a.max(),np.mean(a>0)]
                    write([endpoint,mode,model,ref,*np.round(vals,8),*(share if len(share)else ['NA']*3)])
if __name__=='__main__':
    a,b=map(Path,sys.argv[1:3])
    if len(sys.argv)==3:merge(a,b)
    else:run(a,b,*map(int,sys.argv[3:5]))
