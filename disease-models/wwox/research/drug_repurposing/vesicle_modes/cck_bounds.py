"""Partial identification of marginal direction. The unit is a populated row rather than an inferred animal."""
from tools_vt import *
import numpy as np
from slice_check import read
def run(path):
    t=next(iter(read(path/'cck5.xlsx',[1])))[1]
    out=[]
    ref=load('cck_all.tsv','column')
    for col,p in zip('UVW','RST'):
        x=np.array([v for k,v in t.items() if k.rstrip('0123456789')==col and isinstance(v,float)])
        target=float(ref[p,]['mean'])
        limit=max(max(x),float(ref[p,]['high']))
        m=60-len(x)
        out.append([col,len(x),m,target,limit,x.sum()/60,(x.sum()+limit*m)/60,(target*60-x.sum())/m,np.median(np.r_[x,np.zeros(m)]),np.median(np.r_[x,np.full(m,np.inf)]),ref[p,]['median']])
    write('cck_bounds','column n blank refMean empiricalCap low cappedHigh meanOfMissingForEquality medianLow medianHigh refMedian',out)
if __name__=='__main__':run(Path(sys.argv[1]))
