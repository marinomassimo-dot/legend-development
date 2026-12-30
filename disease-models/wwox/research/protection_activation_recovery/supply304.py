"""Public P47T prefixes. Assess effect of changing denominator only. Run supply304.py OUT."""
from pathlib import Path
import sys
import numpy as np
from region298 import vectors,combine,fetch,labels,dump

def run(out):
    x=fetch(out,'298');y=fetch(out,'302');rows=[]
    for group,tab in [('one',x),('two',y),('combined',combine(x,y))]:
        k=sorted(tab);mut,male,w,q=labels(k)
        a=dict(vectors(tab,k))
        for gene in ['Nptn','Gabrg2']:
            u=a[gene,'mean','inc']
            for ctrl in ['prefix','Syt1','Sv2a','pooled']:
                c=np.ones(len(k)) if ctrl=='prefix'else (sum(a[t,'total','tag']for t in ('Sv2a','Syt1'))if ctrl=='pooled'else a[ctrl,'total','tag'])
                if c.min()<=0 or u.min()<=0:continue
                z=np.log2(u/c)
                def delta(m):return z[m&mut].mean()-z[m&~mut].mean()
                def calc(m):return 2**((delta(m&male)+delta(m&~male))*.5)
                omit=[calc(m)for m in ~np.eye(len(k),dtype=bool)]
                rows.append([group,gene,ctrl,2**(w[q]@z),2**delta(male),2**delta(~male),min(omit),max(omit)])
    dump(out/'supply304.tsv','block gene denominator ratio male female omit_lo omit_hi',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
