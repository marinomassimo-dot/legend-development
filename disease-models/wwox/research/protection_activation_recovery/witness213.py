"""An analytical counterexample to relative-only response criteria.
No pharmacological exposure. Each probability is a stress-test parameter.
python3 witness213.py CACHE OUTPUT. Uses the pinned organoid archive in neuro210.
"""
from neuro210 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def assess(data,query,keep,w,cut):
    n=len(query);hit=(data<=w)&(data>cut);sel=(keep<=w)&(keep>cut)
    X=hit.astype(float);Y=sel.astype(float)
    joint=X@Y.T
    valid=~np.eye(len(X),dtype=bool)
    # Rows: outcome witnesses. Columns: selection witnesses. Exclude same.
    m=len(X);k=m*(m-1)
    orig=X.sum(1);mark=Y.sum(1)
    p=.4+.45*mark/n
    sel_n=np.sum(mark)*(m-1)
    baseline=orig.sum()*(m-1)
    observed=.4*baseline+.45*joint[valid].sum()
    uniform=(orig[:,None]*p[None,:])[valid].sum()
    return np.array([k,k*n,baseline,.4*k*n+.45*sel_n,observed,uniform])
def exact(folder,out):
    summary=[];obs=[]
    for i,src,T,whole in load(folder):
        if T<600:continue
        v=part(whole,0,600)
        ids=sorted(eligibility(v,60))
        if len(ids)<3:continue
        dat=[]
        # Integer exported times. Selection control rotates by 137 s.
        q=[np.rint(x*1e6).astype(int)for x in v]
        ctrl=[np.sort((x+137000000)%600000000)for x in q]
        for j in ids:
            x=q[j]
            f=lambda y:np.array([near(x,y[a])for a in ids if a!=j])
            dat.append((x,f(q),f(ctrl)))
        for w in [1000,5000,10000,50000]:
            for cut in [-1,100]:
                for t in (0,1):
                    tot=sum(assess(a,x,b if t else a,w,cut)for x,a,b in dat)
                    m,n,h,u,l,r=tot
                    assert m==len(ids)*(len(ids)-1)*(len(ids)-2)
                    assert 0<l<=h and .4<=round(u/n,7)<=.85
                    obs.append([i,src,len(ids),w,cut,t,int(m),u/n,h/n,l/u,r/u,l/h,r/h,h/(m*600),l/(m*600),l/u-h/n,l/u-r/u])
    for key in sorted({tuple(r[3:6])for r in obs}):
        rows=np.array([r for r in obs if tuple(r[3:6])==key])
        diff=rows[:,15];adv=rows[:,16]
        g=np.unique(rows[:,1])
        dsrc=[np.median(diff[rows[:,1]==s])for s in g]
        summary.append([*key,len(rows),len(g),*np.median(rows[:,7:],axis=0),sum(diff>0),sum(adv>0),sum(np.array(dsrc)>0),min(rows[:,11]),max(rows[:,11])])
    names='kept initial selected uniform absolute_ratio uniform_abs initial_Hz selected_Hz difference vs_uniform'
    save(out,'witness','record source channels us cut rotated triples '+names,obs)
    save(out,'filter','us cut rotated n sources '+names+' gain gain_vs_uniform gain_source min_abs max_abs',summary)
if __name__=='__main__':exact(Path(sys.argv[1]),Path(sys.argv[2]))
