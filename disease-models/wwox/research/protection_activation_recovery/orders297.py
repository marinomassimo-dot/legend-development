"""Secondary allocation sensitivity after the order-stratified check. Run orders297.py CACHE OUT."""
import itertools,math,sys
import numpy as np
from pathlib import Path
from interval296 import data,clock,dump,match
from coincide297 import difference

def main(q,out):
    summary=[]
    for a,z in data(q,clock(q)):
        if not a['main']or a['label']!='pvalb_E':continue
        (x,tx,_),(y,ty,_)=z.values()
        if min(len(x),len(y))<2:continue
        i,j,t=match(x,y,tx,ty,'strict')
        n=len(i);s=sum(t>0)
        if not (0<s<n):continue
        assert math.comb(n,s)<100000
        groups=np.zeros((math.comb(n,s),n),dtype=bool)
        for k,pos in enumerate(itertools.combinations(range(n),s)):groups[k,list(pos)]=True
        d=difference(x[i],y[j])
        both=np.array([groups@d/s,(~groups)@d/(n-s)])
        ok=np.all(groups==(t>0)[None,:],axis=1)
        assert sum(ok)==1
        for kind,idx in [('phases',[0,1]),('four',[0,2,3,4]),('baseline_fit',[5,6]),('pre_gap',[7,8])]:
            u=both[:,:,idx]
            if not np.isfinite(u).all():continue
            yes=(u>0).all(axis=(0,2))
            summary.append((kind,n,s,len(groups),yes[ok][0],yes.mean(),yes.any(),yes.all()))
    rows=[]
    for kind in sorted(set(r[0]for r in summary)):
        v=np.array([u[1:]for u in summary if u[0]==kind])
        total,second,alloc,passed,fraction,possible,certain=v.T
        rows.append((kind,len(v),int(total.sum()),int((np.minimum(second,total-second)==1).sum()),int(alloc.sum()),int(passed.sum()),fraction.sum(),int(possible.sum()),int(certain.sum())))
    dump(out/'orders297.tsv','criterion connections matches one_small_side partitions observed expected possible all_splits',rows)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
