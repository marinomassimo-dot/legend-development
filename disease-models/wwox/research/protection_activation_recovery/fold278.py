"""Public M1 leave-mouse-out prediction. Plan frozen in forecast277.md.
OPENBLAS_NUM_THREADS=1 python3 fold278.py CACHE OUT [number_of_random_panels]
No raw records leave the input cache. Do not mix caches from different source releases.
"""
from pathlib import Path
import numpy as np
import sys, gzip, hashlib, csv, json
from access277 import get, common
from interaction249 import dump
import join265
axes={'hcn':['Hcn1','Hcn2'],'kv':['Kcnq2','Kcnq3','Kcnq5'],'base':['Slc4a8','Slc4a10']}
axes['joint']=sum(axes.values(),[])
axes.update(katp=['Kcnj11','Abcc8'],gsh=['Gpx1','Gsr','Gclc','Gclm','Gss'])
target=set(sum(axes.values(),[]))
extra='Grin2a Grin2b Grin2c Grin2d Grin1'.split()
def load(q,which):
    # Use same identifiers and filters as join265 and access277.
    checks=dict(line.rstrip().split('  ')[::-1]for line in Path(__file__).with_name('join265.sha256').open())
    join265.glist=axes['base']+extra+[g for g in join265.glist if g not in axes['base']+extra]
    rows,sha=join265.read(q,which)
    assert all(checks[k]==v for k,v in sha.items())
    data=[s for r in rows for s in get(r,q) if common(s)]
    assert len({(s['asset'],s['gap'])for s in data})==len(data)
    return data
def bank(q,which,cells):
    # Return normalized expression in the training preparation for matched-panel sensitivity.
    keys={r['asset'] for r in cells}
    assert all(r['prep']=='room' for r in cells)
    lookup={}
    for path in sorted(q.glob('data8*.json')):
        for v in json.loads(path.read_text())['results']:
            if v['asset_id'] in keys:
                lookup[v['asset_id']]=v['path'].split('cell-')[-1].split('_icephys')[0].replace('-','_')
    block={};t=np.zeros(len(cells))
    for mode in (['exon','intron'] if which=='sum' else [which]):
        with gzip.open(q/('m1_patchseq_'+mode+'_counts.csv.gz'),'rt')as f:
            names=f.readline().strip().split(',')[1:]
            idx=[names.index(lookup[r['asset']]) for r in cells]
            for line in f:
                g,vals=line.rstrip().split(',',1)
                a=np.fromstring(vals,sep=',')[idx]
                t+=a
                if a.any():block[g]=block.get(g,0)+a
    assert np.array_equal(t,[r['lib']for r in cells])
    names=sorted(block)
    y=np.log1p(np.stack([block[g] for g in names])*1e6/t)
    for g in target:
        assert np.allclose(y[names.index(g)],[r[g] for r in cells])
    return names,y
def table(rows,fields):
    return np.array([[r[k]for k in fields]for r in rows],dtype=float).reshape(len(rows),len(fields))
def features(rows,mode):
    keys='v rawR rawSag age drift noise lib genes quality'.split()
    if mode!='pre':keys+=' amp n last n1 n6 dintegral dedge'.split()
    x=table(rows,keys)
    for key in ('lib','genes'):x[:,keys.index(key)]=np.log1p(x[:,keys.index(key)])
    x=np.c_[x,[r['layer']=='5'for r in rows]]
    if mode=='type':
        # Any label absent in training is a column with zero training variance and zero fitted effect.
        types=sorted(set(r['kind']for r in rows))
        x=np.c_[x,np.equal.outer([r['kind']for r in rows],types).astype(float)]
    return x
def ids(rows,key='mouse'):
    return np.unique([r[key]for r in rows],return_inverse=True)[1].ravel()
def weights(m):
    return 1/np.bincount(m)[m]/len(np.unique(m))
def fold(x,y,m,j,penalty):
    # j contains test indices. Only room rows (first len(m)) can be in training.
    tr=np.setdiff1d(np.arange(len(m)),j)
    w=weights(m[tr])
    f=x[tr]
    ok=np.isfinite(f)
    mu=(w @ np.where(ok,f,0))/np.maximum(w @ ok,1e-12)
    z=np.where(np.isfinite(x),x-mu,0)
    scale=np.sqrt(w@(z[tr]**2))
    z/=np.where(scale<1e-9,1,scale)
    a=z[tr]
    u=w@y[tr]
    coef=np.linalg.solve((a.T*w)@a+penalty*np.eye(a.shape[1]),a.T@(w*(y[tr]-u)))
    return u+z[j]@coef
def predict(x,y,m,penalty):
    ans=np.full(len(y),np.nan)
    for z in np.unique(m):
        j=np.where(m==z)[0];ans[j]=fold(x,y,m,j,penalty)
    if len(m)<len(y):
        j=np.arange(len(m),len(y));ans[j]=fold(x,y,m,j,penalty)
    assert np.isfinite(ans).all()
    return ans
def metrics(y,base,pred,m,boot):
    delta=(y-base)**2-(y-pred)**2
    ag=np.bincount(m,weights=delta)/np.bincount(m)
    w=weights(m)
    b=w@((y-base)**2);a=w@((y-pred)**2)
    lo,hi=np.quantile(ag[boot].mean(1),[.025,.975])
    loo=(ag.sum()-ag)/(len(ag)-1)
    return [len(y),len(ag),b,a,b-a,1-a/b,lo,hi,min(loo),max(loo),np.mean(ag>0),w @ np.abs(y-base),w @ np.abs(y-pred)]
def test(rows,which):
    rng=np.random.default_rng(278)
    for family in ['Pvalb','IT','Sst']:
        for gap in (20,0,100):
            sets=[[r for r in rows if r['group']==family and r['gap']==gap and r['prep']==p]for p in ('room','warm')]
            r,h=sets
            merged=r+h
            m=ids(r)
            folds=[]
            for g,sub,j in [('cv',r,slice(0,len(r))),('warm',h,slice(len(r),None))]:
                if len({s['mouse'] for s in sub})<2:continue
                grp=ids(sub)
                n=len(np.unique(grp))
                folds.append((g,grp,j,rng.integers(0,n,(5000,n))))
            y=table(merged,['dlate']).ravel()
            for mode in ('work','pre','type'):
                x=features(merged,mode)
                for penalty in ([.1,.01,1.] if mode=='work' else [.1]):
                    base=predict(x,y,m,penalty)
                    for name,genes in axes.items():
                        yp=predict(np.c_[x,table(merged,genes)],y,m,penalty)
                        for g,grp,j,boot in folds:
                            yield [which,family,gap,mode,penalty,name,g,*metrics(y[j],base[j],yp[j],grp,boot)]
def run(q,out,n):
    results=[];cal=[]
    for mode in ['exon','sum']:
        rows=load(q,mode)
        results.extend(test(rows,mode))
        print(mode,len(rows),flush=True)
        if n>0:
            cal.extend(negative(q,rows,mode,n))
    dump(out/'fold278.tsv','counts group increment conditioning ridge panel split cells mice mse_base mse_added gain fraction fixed_lo fixed_hi drop_min drop_max better_fraction mae_base mae_added',results)
    if cal:dump(out/'null278.tsv','counts group increment panel n observed min median q90 q95 max better_or_equal panel_bank max_match_distance',cal)

def negative(q,rows,which,n):
    # Secondary null uses transcript features of all room recordings in the target subset, no voltages.
    rng=np.random.default_rng(120278)
    for kind in ['Pvalb','IT','Sst']:
        s=[r for r in rows if r['gap']==20 and r['prep']=='room' and r['group']==kind]
        names,X=bank(q,which,s)
        features0=np.c_[(X>0).mean(1),X.mean(1),X.std(1)]
        features0/=features0.std(0)
        pool={}
        for g in sorted(target):
            dist=np.linalg.norm(features0-features0[names.index(g)],axis=1)
            near=[i for i in np.argsort(dist,kind='stable') if names[i]not in target][:80]
            pool[g]=near,dist[near].max()
        x=features(s,'work')
        m=ids(s)
        w=weights(m)
        y=table(s,['dlate']).ravel()
        ref=w@((y-predict(x,y,m,.1))**2)
        def gain(a):
            p=predict(np.c_[x,a.T],y,m,.1)
            return 1-(w@((y-p)**2))/ref
        for tag,genes in axes.items():
            obs=gain(X[[names.index(g) for g in genes]])
            cuts=[]
            for _ in range(n):
                b=[]
                for g in genes:
                    v=pool[g][0]
                    j=v[rng.integers(len(v))]
                    while j in b:j=v[rng.integers(len(v))]
                    b.append(j)
                cuts.append(gain(X[b]))
            yield [which,kind,20,tag,n,obs,*np.quantile(cuts,[0,.5,.9,.95,1]),sum(z>=obs for z in cuts),len(set(i for g in genes for i in pool[g][0])),max(pool[g][1] for g in genes)]
            print(which,kind,tag,'panel controls',n,flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3])if len(sys.argv)>3 else 2000)
