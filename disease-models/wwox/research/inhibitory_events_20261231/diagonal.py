"""Descriptive matched changes without dividing noisy amplitudes by a reference."""
from pathlib import Path
import numpy as np
from collections import defaultdict
from slots import dump
import csv,sys
def read(p):
    with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
def summary(z):
    x=np.array(z)
    return dict(n=len(x),median=round(float(np.median(x)),5),positive=int((x>0).sum()),mean=round(float(x.mean()),5))
def paired(out):
    g=defaultdict(list)
    for r in read(out/'slice_self.tsv'):
        g[r['cls'],r['mode'],r['test'],r['minimum']].append(r)
    for (cls,mode,name,limit),d in g.items():
        get=lambda k:np.array([float(r['diff_'+k]) for r in d])
        for method in ('net','rawnet'):
            for ref in ('first','eight'):
                yield dict(cls=cls,mode=mode,test=name,minimum=limit,method=method,ref=ref,**summary(get('probe_'+method)-get(ref+'_'+method)))
if __name__=='__main__':
    out=Path(sys.argv[1])
    dump(out/'diagonal.tsv',list(paired(out)))
