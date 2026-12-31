"""Sharp subset extrema at reported per-label sizes, conditional on subset membership.
No claim that any actual exclusion was response dependent. Each feature has its own extrema.
"""
from tian_null import *
from itertools import combinations
def extreme(x,d,blocks,high):
    # Solve max/min sum X / sum depth globally with quotas for each block.
    f=x.sum(0)/d.sum()
    for _ in range(60):
        num=np.zeros(x.shape[1]);den=num.copy()
        for ids,k in blocks:
            b=x[ids]-d[ids,None]*f
            take=np.argpartition(-b if high else b,k-1,axis=0)[:k]
            num+=np.take_along_axis(x[ids],take,axis=0).sum(axis=0)
            den+=d[ids][take].sum(0)
        err=num-den*f
        f=num/den
        if np.max(abs(err))<1e-8:return f*1e6
    raise RuntimeError('No subset optimum')
def run(d):
    a=loadsum(d);cols=measures(a);x=np.column_stack([a[f]for f in cols])
    q=load('human_guide_totals.tsv','guide')
    g=a['guide'];u=a['UMI'];refs=sorted(set(g[a['group']=='control']))
    out=[];split=[];areas=[]
    for rule,sel in [('all',u>0),('qc15',(a['genes']>2000)&(a['mt']<15))]:
        for label,groups in [('both',['WWOX_i3','WWOX_i4']),('WWOX_i3',['WWOX_i3']),('WWOX_i4',['WWOX_i4']),('control',refs)]:
            blocks=[(np.flatnonzero(sel&(g==b)),int(q[b,]['published']))for b in groups]
            assert all(len(ids)>=k>0 for ids,k in blocks)
            ids=np.concatenate([v for v,k in blocks])
            lo=extreme(x,u,blocks,False);hi=extreme(x,u,blocks,True)
            for k,f in enumerate(cols):
                out.append([rule,label,f,len(ids),sum(k1 for v,k1 in blocks),1e6*x[ids,k].sum()/u[ids].sum(),lo[k],hi[k]])
        # Split the six controls in half without reuse across the two targeted groups.
        def unit(y):
            ok=sel&np.isin(g,y)
            return x[ok].sum(0)/u[ok].sum()
        ls=[]
        for s in combinations(refs,3):
            with np.errstate(divide='ignore',invalid='ignore'):
                ls.append([unit(['WWOX_i3'])/unit(s),unit(['WWOX_i4'])/unit(sorted(set(refs)-set(s)))])
        arr=np.array(ls)
        for k,f in enumerate(cols):
            y=arr[:,:,k]
            y=y[np.isfinite(y).all(1)]
            if not len(y):continue
            split.append([rule,f,len(y),*y.min(0),*y.max(0),(y<1).all(1).sum(),(y>1).all(1).sum()])
    write('tian_extremes','source label feature available retain full low high',out)
    write('tian_pairs','source feature partitions min_i3 min_i4 max_i3 max_i4 both_down both_up',split)
    y=load('tian_extremes.tsv','source label feature')
    for rule in ('all','qc15'):
        for feature in cols:
            v=y[rule,'both',feature];b=y[rule,'control',feature]
            ns=[float(v['low']),float(v['high'])];ds=[float(b['high']),float(b['low'])]
            areas.append([rule,feature,*[r/s if s>0 else None for r,s in zip(ns,ds)]])
    write('tian_limits','source feature lower upper',areas)
if __name__=='__main__':run(Path(sys.argv[1]))
