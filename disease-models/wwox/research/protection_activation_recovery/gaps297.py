"""Public Allen mouse timing and events. Run gaps297.py CACHE OUT."""
import sys
import numpy as np
from pathlib import Path
from collections import defaultdict
from interval296 import data,clock,dump

def main(q,out):
    gaps=(125,250,500,1000,4000)
    results=defaultdict(list)
    for a,z in data(q,clock(q),gaps):
        if not a['main']:continue
        for seq in [gaps,gaps[1:]]:
            if min(len(z[g][0])for g in seq)<3:continue
            for name,col in [('return',2),('follow',3),('sum',4),('early',0),('late',1)]:
                series=[z[g][0][np.argsort(z[g][1]),col] for g in seq]
                means=np.array([v.mean()for v in series])
                delta=means-means[0]
                split=[]
                if min(map(len,series))>=4:
                    for side in [0,1]:
                        split.append(np.array([v[side::2].mean()for v in series]))
                results[a['label'],seq[0],name].append((a['slice_id'],means,delta,np.array(split)))
    tab=[]
    for k,batch in sorted(results.items()):
        s,v,d,splits=zip(*batch);v=np.array(v);d=np.array(d)
        split=np.array([w for w in splits if len(w)])
        n=len(split);both=monotone='NA'
        if n:
            both=sum((split[:,:,-1]>split[:,:,0]).all(1))
            monotone=sum((np.diff(split,axis=2)>=0).all(axis=(1,2)))
        def move(x):
            return list(np.median(x,axis=0)) if x.shape[1]==5 else ['NA',*np.median(x,axis=0)]
        tab.append([*k,len(batch),len(set(s)),sum(d[:,-1]>0),sum((np.diff(v,axis=1)>=0).all(1)),n,both,monotone,*move(v),*move(d)])
    dump(out/'gaps297.tsv','path initial_ms fit pairs slices plus ordered split both_plus both_ordered '+' '.join(str(t)+str(g)for t in ('m','d')for g in gaps),tab)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
