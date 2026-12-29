"""Stress test age-aligned signal against reference dispersion and source-dependent paths.
Usage python3 classes194.py IG1_CACHE 193_SCRATCH OUTPUT. All thresholds exploratory.
"""
from general194 import *
def light(scratch):
    meta,x=static(scratch,'light')
    L,R,S=x.transpose(1,0,2)
    a=(L+R)/2
    pairs=[]
    for group in ['PV','SST','VIP','Emx','Gad2']:
        for condition in ['0hr','1hr','3hr','7.5hr','Standard','all']:
            take=(meta[:,0]==group)
            if condition!='all':take&=meta[:,1]==condition
            n=a[:,take].sum(1)
            k=S[:,take].sum(1)
            assert take.sum()==(15 if condition=='all' else 3)
            pairs.append((group,condition,fraction(n,k),n+k))
    return {f'{g}_{c}':(f,n)for g,c,f,n in pairs}
def tests(scratch):
    l=light(scratch)
    ameta,age=static(scratch,'age')
    take=np.isin(ameta[:,0],['P7','P15'])
    a=age[:,0,take];b=age[:,1,take]
    low=np.minimum(a,b);high=np.maximum(a,b)
    ok=((low*2>=high)|(high<5)).all(1)
    yield 'junction_ratio',ok
    yield 'junction_inadequate',~ok
    c=np.stack([l[k+'_all'][0]for k in ['Emx','Gad2']])
    d=np.stack([l[k+'_all'][1]for k in ['Emx','Gad2']])
    good=(d.min(0)>=50)
    for t in [.05,.10,.20]:
        yield f'Emx_Gad2_within{t}',good&(np.abs(c[0]-c[1])<=t)
        yield f'Emx_Gad2_apart{t}',good&(np.abs(c[0]-c[1])>t)
    c=np.stack([l[k+'_all'][0]for k in ['Emx','PV','SST','VIP']])
    d=np.stack([l[k+'_all'][1]for k in ['Emx','PV','SST','VIP']])
    good=(d.min(0)>=50)
    spread=np.max(c,0)-np.min(c,0)
    for t in [.1,.2]:
        yield f'four_within{t}',good&(spread<=t)
        yield f'four_apart{t}',good&(spread>t)
    for k in ('Emx','Gad2','PV','SST'):
        c=np.stack([l[k+'_'+a][0]for a in clock[:4]])
        d=np.stack([l[k+'_'+a][1]for a in clock[:4]])
        r=(d.min(0)>=10)&(np.ptp(c,0)<=.10)
        yield f'light_within0.1_{k}',r
    yield 'joint',good&(spread<=.2)&ok&single
def run(path,scratch,out):
    tests0=list(tests(scratch))
    target,good,reads=reference(scratch,'P7','P15')
    results=[];diag=[]
    for model,scope,labels,m,y,t in source(path):
        if model!='S_CTX':continue
        n=len(labels)
        v=y@diffmat(n,m).T
        z=v*np.sign(target[:,None])
        primary=off&good&(reads>=20)&(t>=5)&(np.abs(target)>=.1)
        for k,r in tests0:
            keep=r&primary
            if len(np.unique(genes[keep]))<4:continue
            ro,w=record([scope,k],z,keep,n)
            results.append(ro)
        for j in np.flatnonzero(primary):
            diag.append([scope,genes[j],ids[j],*map(int,[r[j]for _,r in tests0])])
    save(out,'checks','scope condition events genes agree median omit_min omit_max ge total',results)
    save(out,'presence','scope gene event '+' '.join(k for k,r in tests0),diag)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
