"""Sensitivity checks only. These assumptions are not parameter estimates for WOREE."""
import sys
import math
from pathlib import Path
import numpy as np
from coupling import load
from pv_transfer import save


def label_check(cache,out):
    a,c,r,m,x=load(cache)
    sub=m['predicted_subclass']
    mask=(r==0)&(c==1)&np.isin(sub,[1,122])
    ch=(sub[mask]==122)
    guide=(a[mask]==0)
    d=m['numRNAUMIs'][mask].astype(float)
    assert not np.any(ch&guide)
    rows=[]
    for tag in ['pooled','animal_batch','animal_batch_depth']:
        cols=[np.zeros(len(ch))]
        if tag!='pooled':
            cols.extend([m['source'][mask],m['batch'][mask]])
        if tag.endswith('depth'):
            cols.append(np.searchsorted(np.quantile(d,[.2,.4,.6,.8]),d))
        k=np.unique(np.column_stack(cols),axis=0,return_inverse=True)[1].ravel()
        num=np.bincount(k)
        n_ch=np.bincount(k,weights=ch).astype(int)
        n_g=np.bincount(k,weights=guide).astype(int)
        expected=(n_g*n_ch/num).sum()
        # Fixed assignments within strata. Probability that no guide receives a 051 label.
        prob=math.prod((n-h-i)/(n-i) for n,h,g in zip(num,n_ch,n_g) for i in range(g))
        rows.append([tag,len(num),int((n_g>0).sum()),n_ch.sum(),n_g.sum(),expected,prob])
    save(out/'coupling_sparse.tsv','strata total guide_strata chandelier guides expected p_zero',rows)


def limits(out):
    rows=[]
    for retained in [.50,.56,.62]:
        rows.append([retained,max(0,2*retained-1),retained**2,retained])
    save(out/'coupling_pairs.tsv','endpoint_retention lower independent upper',rows)
    rows=[]
    # One equal-volume pair or a donor sharing a finite store with several recipients.
    # Initial donor 1, each recipient r. No synthesis, sinks or external exchange.
    for r in [.5,.8]:
        for n in [1,2,5,10]:
            equilibrium=(1+r*n)/(1+n)
            gain=equilibrium-r
            assert np.isclose(gain*n,1-equilibrium)
            rows.append([r,n,equilibrium,gain,gain/(1-r),1-equilibrium])
    save(out/'coupling_budget.tsv','initial_receiver receivers equilibrium gain_each fraction_gap_closed donor_cost',rows)


if __name__=='__main__':
    label_check(Path(sys.argv[1]),Path(sys.argv[2]))
    limits(Path(sys.argv[2]))
