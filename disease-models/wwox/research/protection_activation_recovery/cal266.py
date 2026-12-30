"""Exploratory calibration with matched expression features and paired uncertainty of the predictive error.
Run python3 cal266.py CACHE_VIS OUT. Conditional on cells, selected sample and fitted model. No raw export.
"""
from independent266 import *
from grid266 import controls
def cv_contributions(x,c,z,y):
    # As in grid266.runmodels, with one cell per donor and fixed fit formula.
    d=np.empty((len(x),len(z.T)));base=np.zeros(len(y))
    for j in range(len(x)):
        s=np.arange(len(y))!=j
        def tx(a):
            b=a-a[s].mean(0);sd=a[s].std(0)
            return b/np.where(sd>1e-8,sd,1)
        a=np.c_[tx(x),c-c[s].mean(0)]
        zz=tx(z);ls=a[s];Y=y-y[s].mean()
        P=np.linalg.solve(ls.T@ls+np.eye(ls.shape[1]),ls.T)
        b=P@Y[s]
        base[j]=(Y[j]-a[j]@b)**2
        for k,r in enumerate(zz.T):
            v=r[s];g=P@v
            beta=v@(Y[s]-ls@b)/(v@(v-ls@g)+1)
            d[j,k]=(Y[j]-a[j]@b-(r[j]-a[j]@g)*beta)**2
    return base,d

def cal(q,out):
    m=get(q);r=selected(q,m);db=assemble(q,m,r)
    z=np.load(q/'wide_exon.npz')
    labels=list(z['names']);mat=z['counts']
    mat=np.log1p(1e6*mat/mat.sum(1,keepdims=True))
    jj=[(i,{**d,**a})for i,d in enumerate(db)if (a:=measure(d['traces'])) and np.isfinite(a['lag20'])]
    keep=np.array([i for i,t in jj]);records=[t for i,t in jj]
    X=mat[keep];sel,stats=controls(X,labels)
    v=lambda key:np.array([a[key]for a in records])
    x=np.c_[v('age'),v('v'),v('logex'),v('logng'),np.log(v('r')),1000/v('r')]
    c=np.c_[dummies(v('kind')),dummies(v('layer'))]
    g=np.column_stack([v(t)for t in ('Kcnq5','detected','intron','combined','Kcnq2','Kcna1','Gpx1','panel')])
    y=v('lag20');ms=np.arange(len(y))
    rng=np.random.default_rng(20261229266)
    b,d=cv_contributions(x,c,g,y)
    result=runmodels(x,c,np.c_[g,X[:,sel]],y,ms)
    assert np.allclose(result[:len(g.T),5],1-d.mean(0)/b.mean())
    ref=result[len(g.T):,5]
    table=[]
    for i,k in enumerate(['Kcnq5','detected','intron','combined','Kcnq2','Kcna1','Gpx1','panel']):
        rows=rng.integers(len(b),size=(10000,len(b)))
        z=1-d[rows,i].mean(1)/b[rows].mean(1)
        table.append([k,len(y),result[i,0],result[i,5],*np.quantile(z,[.025,.975]),sum(b>d[:,i]),
            len(ref),sum(ref>=result[i,5]) if k=='Kcnq5'else np.nan,*np.quantile(ref,[.5,.95,1])])
    dump(out/'cal266.tsv','feature n slope fraction_error_drop conditional_lo conditional_hi improved_mice refs refs_at_least ref_median ref_p95 ref_top',table)
if __name__=='__main__':cal(*map(Path,sys.argv[1:]))
