"""Public P47T checks across technical splits. Run labels303.py OUT."""
from pathlib import Path
import numpy as np
import sys,itertools
from region298 import vectors,combine,fetch,labels,dump

def run(out):
    x=fetch(out,'298');y=fetch(out,'302');b=fetch(out,'294')
    allkeys=sorted(x);small=sorted(b)
    def signature(k):return (int('P47T' in k),int('_M' in k))
    def cells(keys):return sorted(signature(t)for t in keys)
    sub=[list(g)for g in itertools.combinations(allkeys,len(small)) if cells(g)==cells(small)]
    assert len(sub)==18 and small in sub
    def wt(keys):
        _,_,w,q=labels(keys)
        return w[q]
    w=wt(allkeys);j=sub.index(small)
    h=np.stack([[wt(k)[k.index(a)] if a in k else 0 for a in allkeys]for k in sub])
    records=[];contribution=[]
    for group,tab in [('one',x),('two',y),('combined',combine(x,y))]:
        for gene in ['Nptn','Gabrg2']:
            z=dict(vectors(tab,allkeys))
            for side in ['L','R','mean']:
                var=z[gene,side,'fraction']
                ref=h@var
                changes=[]
                for ismut,ismale in ((0,0),(0,1),(1,0),(1,1)):
                    m=np.array([signature(k)==(ismut,ismale)for k in allkeys])
                    dx=(h[j,m]-w[m])@var[m]
                    changes.append(dx)
                    contribution.append([group,gene,side,ismut,ismale,int(m.sum()),int((h[j,m]!=0).sum()),dx])
                assert abs(sum(changes)-((h[j]-w)@var))<1e-8
                records.append([group,gene,side,w@var,ref[j],np.min(ref),np.max(ref),sum(ref<0),sum(ref>=ref[j]-1e-10)])
    dump(out/'split303.tsv','block gene side all shared smallest largest negative at_least_shared',records)
    dump(out/'parts303.tsv','block gene side mutant male in_all in_subset delta',contribution)
if __name__=='__main__':run(Path(sys.argv[1]))
