"""Public mouse contrasts restricted to mice with and without Kcnq5 detection.
Use cache from 248. Run python3 within343.py CACHE OUT.
"""
import csv
import sys
from pathlib import Path
import numpy as np
from conditional342 import diff
from oxidant248 import load
from balance227 import support


def main(cache,out):
    names,arm,depth,raw,animal,litter,cat,masks=load(cache)
    panels={'Gpx1':'Gpx1','synthesis':'Gclc Gclm Gss','Gsr':'Gsr','Prdx2':'Prdx2'}
    first=raw[:,names.index('Kcnq5')]>0
    with (out/'within343.tsv').open('w',newline='') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write(['class','bins','defense','reference','total_mice','shared_mice','litters',
               'tagged_n','positive_gap','negative_gap','ties','gap_tagged','gap_reference',
               'mean_gap_difference','median_gap_difference','min_omit_litter','max_omit_litter'])
        for label in ('ctxPV','ctxOtherI','ctxE'):
            for bins in (5,1,10):
                sets=support(masks[label],cat,arm,depth,bins)
                mice=sorted({animal[z[0][0]] for z in sets})
                pos={m:i for i,m in enumerate(mice)}
                lit=np.zeros(len(mice),dtype=int)
                n=np.zeros(len(mice),dtype=int)
                for z in sets:
                    i=pos[animal[z[0][0]]]
                    assert len(set(animal[np.concatenate(z)]))==1
                    lit[i]=litter[z[0][0]]
                    n[i]+=len(z[0])
                for name,genes in panels.items():
                    second=raw[:,[names.index(h) for h in genes.split()]].sum(axis=1)>0
                    a=np.column_stack([np.ones(len(first)),first,second,first&second])
                    per=np.zeros((len(mice),3,4))
                    for z in sets:
                        i=pos[animal[z[0][0]]]
                        per[i]+=min(map(len,z))*np.array([a[q].mean(0) for q in z])
                    d=diff(per)
                    for j,ref in enumerate(('N','S'),1):
                        keep=np.isfinite(d[:,0])&np.isfinite(d[:,j])
                        m=lit[keep]
                        cmp=d[keep,0]-d[keep,j]
                        ls=np.unique(m)
                        assert len(ls)>1
                        omit=[cmp[m!=l].mean() for l in ls]
                        result=[d[keep,0].mean(),d[keep,j].mean(),cmp.mean(),np.median(cmp),
                                min(omit),max(omit)]
                        write([label,bins,name,ref,len(mice),len(m),len(ls),sum(n[keep]),
                               sum(cmp>1e-10),sum(cmp< -1e-10),sum(abs(cmp)<=1e-10),
                               *[round(float(x),6) for x in result]])


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
