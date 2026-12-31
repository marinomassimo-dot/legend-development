"""Exploratory multiplicity sensitivity for reported p-values, PMID 21681606 Table 1. OUT."""
from interaction249 import dump
from pathlib import Path
import numpy as np,sys
def holm(p):
    p=np.asarray(p); order=np.argsort(p)
    out=np.empty_like(p)
    out[order]=np.minimum(1,np.maximum.accumulate(p[order]*np.arange(len(p),0,-1)))
    return out
def run(out):
    table=np.array([[.504,.066,.175,.572],[.868,.445,.916,.929],[.854,.606,.487,.217],
                    [.965,.377,.818,.236],[.060,.001,.008,.453],[.003,.006,.043,.008],[.579,.601,.254,.103]])
    p=table[5]
    r=[.77,.76,.59,.72]
    dump(out/'plasma368.tsv','time reported_arm r p holm_brain holm_table',
         [[('2h','6h')[j//2],('low','high')[j%2],r[j],p[j],holm(p)[j],holm(table.ravel()).reshape(7,4)[5,j]]for j in range(4)])
if __name__=='__main__':run(Path(sys.argv[1]))
