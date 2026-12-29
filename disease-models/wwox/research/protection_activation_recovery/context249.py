"""Public UCSC mosaic. Extract verified numerical strata for local use only.
python3 context249.py CACHE AUX from root. See gverify.py and oxidant248.py.
"""
from pathlib import Path
import numpy as np
from oxidant248 import load
from gverify import verify
from sst import guide_meta
import sys

def main(cache,aux):
    fields,gu,div=guide_meta(cache)
    g,a,d,x,src,lit,cat,m=load(cache)
    selected=(a==0)|m['ctxPV']|m['ctxOtherI']|m['ctxE']|m['hipE']|m['allTE']
    ids,quality,types,passed=verify(cache,aux,a,d,src,gu,selected)
    sub=np.full(len(a),-1,dtype=int)
    k=sorted(types)
    sub[k]=np.unique([str(types[j])for j in k],return_inverse=True)[1]
    assert np.array_equal(selected,sub>=0)
    np.savez_compressed(aux/'context249.npz',guide=ids,quality=quality,subtype=sub,passes=passed,guide_count=gu,
                        n_genes=div,source=src,depth=d,arm=a)
    print('verified',selected.sum(),len(set(sub[selected])),np.bincount(ids[m['ctxPV']&(a==0)]))
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
