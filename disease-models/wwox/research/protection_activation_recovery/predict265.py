"""Fixed-penalty linear predictions with entire mice held out, plus cross-series transport.
python3 predict265.py CACHE OUT. See recruitment265.md. Single-thread BLAS recommended.
"""
from join265 import *
from collections import Counter
import math
cands=glist+['panel','sag','r']
def col(r,key):
    v=np.array([i.get(key,np.nan)for i in r])
    if key in ['reads','genes','lib','late','latency','lat20','lat0','lat100','r']:return np.log(v)
    return v
def countmean(y,ms):
    z,g=np.unique(ms,return_inverse=True)
    return np.bincount(g,weights=y)/np.bincount(g)
def features(r,block,plus='',kind=True):
    fixed=['age','reads','genes','quality']
    if block in ('voltage','passive','alt'):fixed+=['v']
    if block=='passive':fixed+=['r']
    if block=='alt':fixed+=['rawR','rawPre']
    if plus:
        assert plus not in fixed
        fixed.append(plus)
    a=np.column_stack([col(r,k)for k in fixed])
    if block=='passive':a=np.c_[a,np.exp(-col(r,'r'))*1000]
    c=np.column_stack([(col(r,k)==z).astype(float)for k in (['layer','kind']if kind else['layer'])for z in sorted(set(col(r,k)))])
    return np.c_[a,c],a.shape[1]

def cv(r,target,block,plus='',penalty=1,kind=True):
    y=col(r,target)
    v=col(r,'mouse');pr=col(r,'prep')
    ok=pr=='room'
    groups=np.unique(v[ok])
    assert not(set(groups)&set(v[~ok]))
    x,n=features(r,block,plus,kind)
    assert np.isfinite(x).all()and np.isfinite(y).all()
    def fit(train,test):
        avg=x[train].mean(axis=0);sd=x[train,:n].std(axis=0)
        # Exact zeros can occur for very sparse transcripts in small splits.
        sd[sd<1e-8]=1
        z=x-avg;z[:,:n]/=sd
        mat=z[train];ytr=y[train];ym=ytr.mean()
        A=mat.T@mat
        b=np.linalg.solve(A+penalty*np.eye(len(A)),mat.T@(ytr-ym))
        return ym+z[test]@b,b
    pred=np.full(len(y),np.nan);coef=[]
    j=n-1-int(block=='passive')
    for grp in groups:
        test=ok&(v==grp)
        pred[test],co=fit(ok&~test,test)
        coef.append(co[j])
    pred[~ok],w=fit(ok,~ok)
    assert np.isfinite(pred).all()
    return pred,w[j],min(coef),max(coef)

def measure(r,target,block,genes,tag,out,penalty=1,kind=True):
    y=col(r,target);ms=col(r,'mouse');pr=col(r,'prep')
    base=cv(r,target,block,penalty=penalty,kind=kind)[0]
    for g in genes:
        b,w,m,M=cv(r,target,block,g,penalty,kind)
        for label in ('room','warm'):
            u=pr==label
            if not u.any():continue
            def errs(z):return countmean(z[u]**2,ms[u])
            h=errs(y-base);h1=errs(y-b)
            delta=h-h1
            L=np.sqrt(h.mean());A=np.sqrt(h1.mean())
            # Removing one evaluation mouse without refitting. Descriptive only.
            if len(h)>1:
                g1=1-(h1.sum()-h1)/np.maximum(h.sum()-h,1e-18)
                t1,t2=min(g1),max(g1)
            else:t1=t2=np.nan
            raw=col(r,g)[u]
            out.append([tag,r[0]['group'],label,target,block,g,u.sum(),len(h),sum(raw>0),w,m,M,L,A,1-A*A/(L*L),t1,t2,(delta>0).sum(),np.median(delta)])
def main(q,out):
    allrows=[];qcs=[]
    for which in ['exon','sum']:
        rows,files=combined(q,q,which)
        manifest=dict(t.split()[::-1]for t in (Path(__file__).with_name('join265.sha256')).read_text().splitlines())
        assert all(manifest[k]==v for k,v in files.items())
        for fam in ['Pvalb','IT','Sst']:
            for target in ['rheo','threshold','late','latency','maximum']:
                vs=['age','reads','genes','quality','r','sag','v',target]
                subset=[x for x in rows if x['group']==fam and all(np.isfinite(col([x],j)[0])for j in vs)and x['r']>0]
                mod=['passive']if fam!='Pvalb' or which!='exon'else ['voltage','passive']
                for block in mod:
                    genes=cands if block=='voltage'else cands[:-1]
                    measure(subset,target,block,genes,which,allrows)
                if which=='exon' and fam=='Pvalb':
                    small=['Kcnq5','Kcna1','Kcnq2','panel','Gpx1','sag']
                    good=[x for x in subset if x['good']]
                    for tag,sub,pen,kind in [('qc',good,1,1),('weak_penalty',subset,.1,1),('strong_penalty',subset,10,1),('pooled',subset,1,0)]:
                        measure(sub,target,'passive',small,tag,allrows,pen,kind)
                    measure(good,target,'alt',small+['rawSag'],'raw',allrows)
    dump(out/'performance265.tsv','mode family series target base feature n mice positive_or_detected slope min_train max_train base_RMSE candidate_RMSE fractional_MSE_drop min_omit_eval max_omit_eval improved_mice median_MSE_drop',allrows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
