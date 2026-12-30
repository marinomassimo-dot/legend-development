"""Audit whether the start clock and previous-pulse field agree on adjacent source sweeps.
Run history296.py CACHE OUT after clock296. Aggregate only. A gap may contain unobserved sweeps.
"""
from pathlib import Path
import numpy as np
from collections import defaultdict
import sys
from interval296 import clock,events,matrix,dump
def main(q,out):
    cl=clock(q);sources={};duplicates=0
    for a,v in events(q):
        if not a['qc_pass']or not len(v['k']):continue
        t=matrix(v)
        if t['mv'].shape[1]!=13:continue
        for line in zip(*(t[k][:,0] for k in ('src','prev','onset')),t['onset'][:,11]):
            key=(a['driver'],line[0])
            if key in sources:
                duplicates+=1
                assert np.allclose(line,sources[key],equal_nan=True)
            sources[key]=line
    groups=defaultdict(list)
    for (driver,i),(_,prev,start,end)in sources.items():
        if np.isfinite(cl[i]):groups[driver].append((cl[i],i,prev,start,end))
    rows=[]
    for driver,s in groups.items():
        s.sort()
        for (t1,k1,_,_,last),(t2,k2,prev,first,_)in zip(s,s[1:]):
            rows.append((t2-t1,k2>k1,prev,t2-t1+first-last-prev))
    elapsed,inc,dt,diff=np.array(rows).T
    return dump(out/'history296.tsv','unique duplicates timed drivers adjacent ties id_reversed finite_previous nonpositive agree_2ms nearer_than_recorded further_than_recorded',
        [[len(sources),duplicates,sum(map(len,groups.values())),len(groups),len(rows),sum(elapsed==0),sum((inc==0)&(elapsed>0)),sum(np.isfinite(dt)),sum(dt<=0),sum(abs(diff)<=.002),sum(diff>.002),sum(diff<-.002)]])
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
