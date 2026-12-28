"""Descriptive block overlap conditional on common support. Compare like detection contexts."""
from pathlib import Path
import sys
import numpy as np
from statecell import load_arms,save
from within import match
from public_features import expand


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    genes,_,arms,depth,x,source,litter,cat,_,_,exc,_,_,th,_=load_arms(cache)
    a=dict(zip(genes,x.T))
    a.update(expand(cache,'convergence.sha256',depth))
    rows=[]
    for bins in (5,3,10):
        ix,w,_=match(th&exc,bins,arms,depth,cat)
        for arm in range(3):
            p=ix[arms[ix]==arm]
            q=np.searchsorted(np.quantile(depth[p],np.arange(1,bins)/bins),depth[p])
            co=lambda s: np.logical_and.reduce([a[g][p]>0 for g in s.split('+')])
            def score(u,v,k):
                lab=np.unique(k,axis=0,return_inverse=True)[1].ravel()
                count=lambda x: np.bincount(lab,weights=x)
                n=np.bincount(lab)
                i,j=count(u),count(v)
                mi,mx=np.maximum(0,i+j-n).sum(),np.minimum(i,j).sum()
                ok=(i>0)&(i<n)&(j>0)&(j<n)
                y,z=np.count_nonzero(u&v),np.sum(i*j/n)
                return [len(p),np.sum(n==1),n[ok].sum(),u.sum(),v.sum(),y,z,y-z,mi,mx]
            for label,k in [('basic',np.column_stack([cat[p,3],q])),
                            ('litter',np.column_stack([cat[p,3],q,litter[p]])),
                            ('mouse',np.column_stack([cat[p,3],q,source[p]])),
                            ('full',np.column_stack([cat[p],q]))]:
                for first in ['Adrb1+Hcn2','Adra1b+Hcn2','Adora1+Hcn2','Adrb1+Hcn4']:
                    for pair in ['Kcnj3+Kcnj6','Kcna1+Kcna2','Kcna1+Kcna6','Kctd16','Kctd12','Pex5l']:
                        rows.append([bins,arm,label,first,pair,
                                     *score(co(first),co('Gabbr1+Gabbr2+'+pair),k)])
    save(out/'specificity.tsv','bins arm adjustment first additional n singletons variable_n first_n second_n observed expected excess least most',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

