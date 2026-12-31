"""Blocked profile allocation for sensitivity only. Controls and targets share a single experiment."""
from tian_subset import *
import hashlib
def measures(a):
    keep=[g for g in sorted(set(terms+extra+' '.join(modules.values()).split()+list(modules)))if g in a]
    return initial+[g for g in keep if g not in initial]
def cuts(a):
    b=a['lane']
    def band(x,n):
        out=np.zeros(len(b),int)
        for q in range(1,5):
            i=b==q;out[i]=np.searchsorted(np.quantile(x[i],np.arange(1,n)/n),x[i])
        return out
    d=band(a['UMI'],4)
    ng=band(a['genes'],4)
    score=np.log1p(a['struct']*1e4/a['UMI'])-np.log1p(a['early']*1e4/a['UMI'])
    return dict(lane=b,depth=b*4+d,genes=b*4+ng,state=(b*4+d)*3+band(score,3),quality=((b*4+d)*2+band(a['mt'],2))*2+band(a['genes']/a['UMI'],2))
def allocate(a,sel,b,which,refs,tc):
    m=sel&np.isin(a['guide'],which)
    u=sel&np.isin(a['guide'],refs)
    if tc:u=sel&(a['group']=='control')&~m
    out=[]
    for z in np.unique(b[m]):
        i,j=np.flatnonzero(m&(b==z)),np.flatnonzero(u&(b==z))
        if i.size and j.size:out.append((i,j))
    return out
def sample(y,blocks,draws,seed):
    # Under a sharp null, reassign intact profiles within each retained block, preserving arm sizes.
    # Return weighted differences in cellular CPM and analytic randomization variance.
    rng=np.random.default_rng(seed)
    totals=np.zeros((2,y.shape[1]));n=sum(len(i)for i,j in blocks)
    var=np.zeros(y.shape[1]);sim=np.zeros((draws,y.shape[1]))
    for i,j in blocks:
        k=len(i);m=len(j);w=k/n
        totals+=w*np.stack([y[i].mean(0),y[j].mean(0)])
        h=y[np.r_[i,j]]
        var+=w*w*(1/k+1/m)*h.var(0,ddof=1)
        if draws==0:continue
        centered=h-h.mean(0)
        for start in range(0,draws,768):
            count=min(768,draws-start)
            v=np.argpartition(rng.random((count,k+m)),min(k,m)-1,axis=1)[:,:min(k,m)]
            sim[start:start+count]+=(w*(1/k+1/m)*(1 if k<=m else -1))*centered[v].sum(1)
    return totals,np.sqrt(var),sim
def run(d,n):
    a=loadsum(d);cols=measures(a)
    x=np.column_stack([a[f]for f in cols])*1e6/a['UMI'][:,None]
    refs=sorted(set(a['guide'][a['group']=='control']))
    output=[];units=[];others=[];test=[]
    p=d/'tian'/'checks';p.mkdir(exist_ok=True)
    for ru,sel in [('all',a['UMI']>0),('qc15',(a['genes']>2000)&(a['mt']<15))]:
        for spec,b in cuts(a).items():
            for case in ['WWOX_i3','WWOX_i4','both',*refs]:
                which=[case] if case!='both'else ['WWOX_i3','WWOX_i4']
                tr=allocate(a,sel,b,which,refs,True)
                num,den=map(lambda h:sum(len(q[h])for q in tr),(0,1))
                seed=int(hashlib.sha256((ru+spec+case).encode()).hexdigest()[:8],16)
                draws=n if case not in refs else 0
                t,sd,null=sample(x,tr,draws,seed)
                delta=t[0]-t[1];ok=sd>1e-10
                units.append([ru,spec,case,len(tr),num,den,draws,seed,ok.sum()])
                z=np.divide(delta,sd,out=np.zeros_like(sd),where=ok)
                if draws>0:
                    # Include the target for the full-panel diagnostic but not the secondary family of eight primary downstream tests.
                    hi=np.max(np.abs(null[:,ok]/sd[ok]),axis=1)
                    subset=np.flatnonzero(ok&(np.arange(len(sd))<len(initial))&(np.arange(len(sd))>0))
                    h8=np.max(np.abs(null[:,subset]/sd[subset]),axis=1)
                    test.append([ru,spec,case,len(subset),np.quantile(hi,.95),np.quantile(h8,.95),np.max(np.abs(null[:,ok].std(0)/sd[ok]-1))])
                for i,f in enumerate(cols):
                    valid=draws and ok[i]
                    tail=lambda v: ((np.abs(v)>=abs(z[i])-1e-9).sum()+1)/(draws+1)
                    output.append([ru,spec,case,f,*t[:,i],t[0,i]/t[1,i] if t[1,i] else None,sd[i],z[i] if ok[i]else None,tail(null[:,i]/sd[i])if valid else None,tail(hi)if valid else None,tail(h8) if valid and i in subset else None])
            print(ru,spec,flush=True)
    write('tian_null','rule blocking guide feature treated_CPM ctrl_CPM ratio conditional_sd z nominal full_max early_max',output)
    write('tian_strata','rule blocking guide strata treated ctrl draws seed valid',units)
    write('tian_calibration','rule blocking guide primary_n full95 early95 largest_SD_error',test)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]))
