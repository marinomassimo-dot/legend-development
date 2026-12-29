"""Cross-validated conditional departures relative to the background of targeted genes.
The reference is not a set of independent replications. Run after match185.py.
"""
from match185 import *
def residual(bg,z):
    # Log scale. One held-out feature per fit. Predict each background point
    # from the other perturbations via the exact deleted-residual identity.
    rows=[]
    for j in range(4):
        x=np.delete(np.c_[bg,np.ones(len(bg))],j,axis=1)
        y=bg[:,j]
        xx=np.delete(np.r_[z,1],j)
        m=np.linalg.pinv(x)
        pred=xx@m@y
        raw=y-x@(m@y)
        hat=np.sum(x*m.T,axis=1)
        adj=raw/(1-hat)
        for k in (0,len(bg)-1):
            keep=np.arange(len(bg))!=k
            assert np.isclose(y[k]-x[k]@np.linalg.lstsq(x[keep],y[keep],rcond=None)[0],adj[k])
        r=z[j]-pred
        rows.append([MARKERS[j+1],len(x),2**z[j],2**pred,r,np.std(adj),r/np.std(adj),
                     np.sum(np.abs(adj)>=abs(r)),*np.quantile(adj,[.025,.5,.975])])
    return rows
def run(cache,out,tmp):
    start=time.monotonic()
    target=read(cache)[0].index('Wwox')
    rows=[]
    for mode in ('main','low','high','guide'):
        record=np.load(tmp/('study185-'+mode+'.npz'))
        labels=record['ids']
        ix,=np.flatnonzero(labels[:,0]==target)
        n=labels[ix,1:]
        near=np.all((labels[:,1:]>=0.75*n)&(labels[:,1:]<=1.25*n),axis=1)
        for i,k in enumerate(['PV','SST','interaction']):
            values=record['v'][:,i,1:5]
            keep=np.isfinite(values).all(1)&(values>0).all(1)&(labels[:,0]!=target)
            for tag,use in [('all',keep),('matched',keep&near)]:
                rows.extend([[mode,tag,k,*r] for r in residual(np.log2(values[use]),np.log2(values[ix]))])
    save(out/'residual186.tsv','setting group class marker n value predicted residual_log2 deleted_sd standardized abs_ge q025 median q975',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
