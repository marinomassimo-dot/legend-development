"""Descriptive transfer across transcriptomic types. NumPy only. Run after patch188.
python3 fit188.py CACHE OUT
"""
from patch188 import *
def obs(path,n=2):
    x=readsheet(path,n)
    return {k:{**v,'class':k.split()[0],'n_e':v['sample_size']} for k,v in x.items()}
def ranks(x):
    return np.array([np.sum(x<t)+.5*np.sum(x==t) for t in x])
def residual(x,group):
    v=x.copy()
    for c in set(group):v[group==c]-=x[group==c].mean(axis=0)
    return v
def r(x,y):
    if min(np.std(x),np.std(y))<1e-10:return np.nan
    return np.corrcoef(x,y)[0,1]
def pred(x,y):
    beta=np.linalg.pinv(x)
    h=np.sum(x*beta.T,axis=1)
    if max(h)>=1-1e-10:return np.full(len(y),np.nan)
    return y-(y-x@(beta@y))/(1-h)
def err(y,p):
    return np.sqrt(np.mean((y-p)**2))
def fmt(row):return [round(float(u),7) if np.isfinite(u) else 'NA' for u in row]
def compute(name,mode,ds,table,coeff):
    cols=['ck','Ckb','Ckmt1','Kcnj11','Abcc8','Slc6a8','Wwox','mpc','ldh','Kcnc1','Kcnc2','Kcnn2','Kcnn3','Cacna1g','Syt2','Mpc1','Sirt3','Nptn','Atp2b2','HW']
    models=[[g] for g in cols]+[['Kcnc1','Kcnc2'],['Ckb','Ckmt1'],['Kcnj11','Abcc8'],['Kcnc1','Kcnc2','ck']]
    for scope in ('all','Pvalb','Sst','min5'):
        samples=[i for i in ds.values() if scope=='all' or i['class']==scope or (scope=='min5' and i['n_e']>=5)]
        if len(samples)<5:continue
        y=np.array([i['AI'] for i in samples])
        group=np.array([i['class'] for i in samples])
        assert np.isfinite(y).all()
        base=np.stack([group==c for c in sorted(set(group))],axis=1).astype(float)
        for features in models:
            x=np.array([[i.get(k,np.nan) for k in features] for i in samples],float)
            if not np.isfinite(x).all():continue
            u=x[:,0]
            m=np.column_stack([base,x])
            y0=pred(base,y)
            y1=pred(m,y)
            stats=[err(y,y0),err(y,y1),np.mean(abs(y0-y)),np.mean(abs(y1-y))]
            if len(features)==1:
                b=np.linalg.lstsq(m,y,rcond=None)[0][-1]
                adj=residual(u,group)
                stats.extend([r(u,y),r(adj,residual(y,group)),r(ranks(u),ranks(y)),b])
                if scope=='all':
                    coeff[(name,mode,features[0])]=(b,np.std(adj),np.std(residual(y,group)))
            else:stats.extend([np.nan]*4)
            table.append([name,mode,scope,'+'.join(features),len(group),*fmt(stats)])
def run(cache,out):
    results=[];c={};tables={}
    with (out/'patch188.tsv').open() as f:
        for i in csv.DictReader(f,delimiter='\t'):
            key=i['arm'],i['mean']
            tables.setdefault(key,{})[i['label']]={k:x if k in ('label','arm','mean','class') else np.nan if x=='NA' else float(x) for k,x in i.items()}
    for area,k in [('v1',2),('v1',3),('m1',2)]:
        tables['sheet'+str(k),area]=obs(cache/(area+'.xlsx'),k)
    for (name,mode),ds in tables.items():
        compute(name,mode,ds,results,c)
    transfer=[]
    for feature in ['Kcnc1','Kcnc2','Kcnn2','Kcnn3','Cacna1g','HW']:
        b,_,_=c['sheet2','v1',feature]
        a=tables['sheet2','m1']
        x=np.array([i[feature] for i in a.values()])
        y=np.array([i['AI'] for i in a.values()])
        g=np.array([i['class'] for i in a.values()])
        base=np.stack([g==v for v in sorted(set(g))],axis=1).astype(float)
        # Refit only class intercepts in M1, by excluding the test type.
        z=b*x+pred(base,y-b*x)
        transfer.append([feature,len(y),*fmt([b,c['sheet2','m1',feature][0],err(y,pred(base,y)),err(y,z)])])
    write_table(out/'fit188.tsv','rna weighting scope model types base_rmse rmse base_mae mae r within_r spearman slope',results)
    write_table(out/'transfer188.tsv','feature types v1_slope m1_slope m1_baseline_rmse m1_with_fixed_slope_rmse',transfer)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
