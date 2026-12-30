"""Secondary shape check after the descriptive pass. Run fade296.py CACHE OUT."""
import sys
import numpy as np
from pathlib import Path
from collections import defaultdict
from interval296 import data,match,clock,dump

def shape(d):
    # Evaluate differential history effects with the same operation as recovery.
    return np.column_stack([d[:,2]-d[:,3],d[:,0]-d[:,1],d[:,2]-d[:,3]-(d[:,0]-d[:,1]),
                            d[:,2]-d[:,3]-(d[:,12]-d[:,13])])
def main(q,out,desc):
    cl=None if desc else clock(q)
    agg=defaultdict(list)
    for a,z in data(q,cl):
        if not a['main']:continue
        (x,tx,_),(y,ty,_)=z.values()
        if min(len(x),len(y))<2:continue
        def add(m,u):
            agg[a['label'],m].append((a['slice_id'],u))
        if min(len(x),len(y))>=3:add('unmatched',shape(y).mean(0)-shape(x).mean(0))
        if not cl:continue
        for mode in ('strict','wide','time'):
            i,j,dt=match(x,y,tx,ty,mode)
            if len(dt)<2:continue
            u=shape(y[j]-x[i])
            add(mode,u.mean(0))
            if min(sum(dt>0),sum(dt<0)):
                add(mode+'_both',.5*(u[dt>0].mean(0)+u[dt<0].mean(0)))
    rows=[]
    for k,batch in sorted(agg.items()):
        s,v=zip(*batch);s=np.array(s);v=np.array(v)
        for tag,col in zip(('first_return_excess','first_early_excess','net','noise_adjusted'),v.T):
            mask=np.isfinite(col);xx=col[mask];ss=s[mask]
            if not len(ss):continue
            slices=np.unique(ss)
            by=[np.median(xx[ss==a])for a in slices]
            test=[np.median(xx[ss!=a]) for a in slices]if len(slices)>1 else [np.nan]
            rows.append([*k,tag,len(ss),sum(xx>0),np.median(xx),len(slices),sum(np.array(by)>0),np.median(by),min(test),max(test)])
    dump(out/'fade296.tsv','path design contrast pairs plus effect slices slices_plus sliced min_omit max_omit',rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),len(sys.argv)>3 and sys.argv[3]=='descriptive')
