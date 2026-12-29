"""Carrier and anabolic capture visibility in pooled GSE158684. No imputation.
Compare true same-nucleus co-detection to the expectation under conditionally
independent detection given stratum, and retain counts to expose sparsity."""
import sys
import numpy as np
from pathlib import Path
from nuclei import read,selections
from fraction_tables import emit

ent='SLC29A1 SLC29A2 SLC29A4'.split()
kin='NMRK1 NMRK2'.split()
test=ent+kin+' NAPRT NMNAT2 NADSYN1 SLC25A51 NAMPT SARM1 PNP'.split()
def run(path):
    gs,idx,a,ko,copies=read(path)
    assert all(copies[t]==1 for t in test)
    raw={t:a[idx[t]] for t in test}
    raw.update(ENT=sum(raw[g]for g in ent),NRK=sum(raw[g]for g in kin))
    terms=['ENT NRK','ENT NRK NMNAT2','ENT NRK NMNAT2 NADSYN1','ENT NRK NMNAT2 NADSYN1 SLC25A51',
           'NAMPT NMNAT2','NAMPT NMNAT2 SARM1','ENT NRK NMNAT2 SARM1','NAPRT NMNAT2 NADSYN1']
    rows=[];co=[]
    for group,_,code,w,u in selections(a,idx,ko):
        if group not in ('E_state','E_strict','I_state','astro','total'):continue
        for arm,b in [('ctrl',~ko),('ko',ko)]:
            use=b&(w>0)
            cell=w*use
            mass=np.bincount(code,weights=cell)
            hdr=[group,arm,use.sum(),round(cell.sum())]
            for t,x in raw.items():
                rows.append(hdr+[t,x[use].sum(),(x[use]>0).sum(),round(cell@(x>0),4),round(1e6*(cell@x)/(cell@u),3)])
            for term in terms:
                hits=np.array([raw[k]>0 for k in term.split()])
                frac=np.array([np.bincount(code,weights=h*cell)/np.maximum(mass,1e-10) for h in hits])
                allpos=hits.all(axis=0)
                co.append(hdr+[term.replace(' ','+'),(allpos&use).sum(),round(cell@allpos,4),round(mass @ frac.prod(axis=0),4)])
    emit('capture','group arm retained mass feature UMI nuclei detected_mass cpm',rows)
    emit('capture_joint','group arm retained mass panel nuclei detected_mass expected_mass',co)
if __name__=='__main__':run(Path(sys.argv[1]))
