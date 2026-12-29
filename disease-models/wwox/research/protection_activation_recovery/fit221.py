"""Falsification of an adult mixture through an excluded marker.
python3 fit221.py IG1_CACHE DEVELOPMENT_CACHE RIBOTAG_CACHE OUT
"""
from gad220 import *
import math
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
G=['Gad2','Gad1','Slc6a1','Slc32a1','Pvalb','Sst','Kcnc1']
def endpoints(cache,names,long):
    path,=list(cache.glob('GSE158682*TPM*gz'))
    with gzip.open(path,'rt')as f:
        rd=csv.reader(f,delimiter='\t')
        ctrl=np.array(['S_Ctrl_' in n for n in next(rd)[3:]])
        assert ctrl.sum()==4 and len(ctrl)==7
        tpm={r[0].split('.')[0]:np.array(r[3:],float) for r in rd if r[0].split('.')[0]in names}
    p17=np.stack([sum(v for t,v in tpm.items() if names[t]==g and (g not in ['Gad1','Gad2']or t in long[g]))for g in G])
    with gzip.open(cache/'GSE215425_processed_data.csv.gz','rt')as f:
        rd=csv.reader(f,delimiter='\t')
        cols=next(rd)
        sel=np.array([i for i,n in enumerate(cols)if n.startswith('CTX_')])
        assert len(sel)==10
        wt=np.array(['WT' in cols[j].upper()for j in sel])
        assert wt.sum()==5
        raw={r[1]:np.array([float(r[j])for j in sel])for r in rd if r[1]in G}
        p47=np.stack([raw[g]for g in G])
    for key,x,c in [('P17',p17,ctrl),('P47T',p47,wt)]:
        assert np.min(x)>0
        for omit in range(-1,len(c)):
            z=np.arange(len(c))!=omit
            yield key,omit,np.array([relative(x[i,z],x[j,z],c[z])for i,j in [(0,1),(2,3),(4,5),(6,5)]])
def reference(v,shared):
    labels,values,match=counts(v,set(sum(shared.values(),[])),True)
    for light in ['all',*clock]:
        for op in [np.mean,np.median]:
            q=[]
            for typ in ['PV','SST','VIP']:
                mask=np.array([l==typ and (light=='all'or t==light) for l,t,_ in labels])
                a=np.array([op([sum(values[intr][mask])for intr in shared[g]]) for g in G])
                assert len(a)==7 and np.all(np.isfinite(a)) and a[3]>0,(typ,light,a)
                q.append(a/a[3])
            yield light,op.__name__,np.stack(q)
def span(y):
    f=np.isfinite(y)
    return [int(f.sum()),np.min(y[f])if f.any()else np.nan,np.max(y[f])if f.any()else np.nan]
def fit(names,x,w,y):
    # Rows are mixtures and columns are natural-scale ratio features.
    a=w@x
    if np.min(a[:,:4])<=0:return
    with np.errstate(divide='ignore',invalid='ignore'):
        v=np.log2(a[:,[0,2,4,6]]/a[:,[1,3,5,5]])
    u=v[:,:2]
    # Compare fold changes, never absolute levels between different assays.
    d1=u[:,0,None]-u[None,:,0];d2=u[:,1,None]-u[None,:,1]
    for study,i,target in y:
        if i!=-1 and names[0]!='all':continue
        loss=np.maximum(abs(d1-np.log2(target[0])),abs(d2-np.log2(target[1])))
        best=loss.min()
        for tol in (0.05,0.10,0.20):
            r,c=np.nonzero(loss<=tol)
            delta=w[r]-w[c]
            with np.errstate(invalid='ignore'):
                pv=2**(v[r,2]-v[c,2]);kv=2**(v[r,3]-v[c,3])
            ok=np.isfinite(pv)&(pv>0);ok2=np.isfinite(kv)&(kv>0)
            p=np.isfinite(pv)&(abs(np.log2(np.where(pv>0,pv,np.nan)/target[2]))<=tol)
            k=np.isfinite(kv)&(abs(np.log2(np.where(kv>0,kv,np.nan)/target[3]))<=tol)
            bounds=[]
            for h in range(3):bounds.extend(span(delta[:,h])[1:])
            yield [*names,study,i,tol,len(w),*target,best,len(r),*bounds,*span(pv[ok]),*span(kv[ok2]),p.sum(),k.sum(),sum(p&k)]
def run(cache,dev,v,out):
    check(cache,'ig1.sha256');check(v,'visual182.sha256')
    names,cds,long,shared=annotated(cache,G)
    assert all(shared.values()),shared
    t=list(endpoints(cache,names,long))
    save(out,'excluded','model omit gad gat pv kv',[[key,j,*values]for key,j,values in t])
    assert abs(t[0][2][0]-1.9982592)<1e-6 and abs(t[0][2][1]-.848514)<1e-6
    refs=[];results=[]
    grid=np.array([[i,j,50-i-j]for i in range(51)for j in range(51-i)])/50
    for light,method,x in reference(v,shared):
        refs.extend([[light,method,k,*r] for k,r in zip(['PV','SST','VIP'],x)])
        for size,margin in product([2,3],[0,.05]):
            w=grid[(grid[:,2]==0 if size==2 else np.ones(len(grid),bool))&(grid[:,:size].min(1)>=margin)]
            results.extend(fit([light,method,size,margin],x,w,t))
    save(out,'basis','light method cell '+' '.join(G),refs)
    save(out,'fit','light method types interior study omit tolerance states gad gat pv kv minimum_error compatible dpv_min dpv_max dsst_min dsst_max dvip_min dvip_max n_pv pv_low pv_high n_kv kv_low kv_high pv_pass kv_pass both_pass',results)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
