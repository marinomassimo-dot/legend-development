"""Candidate vs common programs. Block by library, not gene or cell.
Reuses build() from other_models.py. Ratios are computed within library.
No deletion of nonresponding libraries. A zero eliminates the ratio.
"""
from pathlib import Path
import numpy as np
from itertools import combinations
import sys
from context import groups
from other_models import build
from fraction_tables import emit

test='SLC16A7 SLC16A1 SLC16A3 SLC2A3 MPC1 MPC2 NAMPT NMNAT2 SARM1 NMRK1 ADK NADSYN1 PARP1 CD38 GSS'.split()
refs={
    'vesicle':groups['vesicles'],'transport':groups['transport'],'glycolysis':groups['glycolysis'],
    'respiration':groups['respiration'],'nuclear':'RBFOX3 ELAVL3 ELAVL4 NOVA1 CELF4'.split(),
    'cycling':'MKI67 TOP2A PCNA MCM2 CDK1 CENPF'.split(),
    'development':'SOX2 PAX6 HES1 NES FABP7 HOPX'.split(),
    'structural':'TUBB3 MAP2 NEFL NEFM STMN2 DCX'.split(),
    'oxygen':'BNIP3 PDK1 LDHA VEGFA EGLN3 PGK1'.split(),
    'astroglial':'ALDH1L1 AQP4 SOX9 SLC1A3 GLUL'.split(),
}
direct='SLC16A1 SLC16A7 SLC2A3 MPC1 MPC2 NMNAT2 NAMPT SARM1 NMRK1 PARP1'.split()
for g in direct:refs[g]=[g]
def run(root,other):
    records=[];effects=[]
    for acc,group,unit,d,c,k in build(root,other):
        if min(len(c),len(k))<2:continue
        lib=c+k
        n=len(c)
        full=np.arange(len(lib))
        loss=full[n:]
        ctrl=full[:n]
        scores={'unscaled':np.zeros(len(lib))}
        Z={g:np.log2(d[g][lib]) for g in d if min(d[g][lib])>0}
        for name,panel in refs.items():
            basis=[g for g in panel if g in Z]
            if len(basis)<min(4,len(panel)):continue
            base=np.mean([Z[g] for g in basis],axis=0)
            scores[name]=base
            if len(basis)>1:
                effects.append([acc,group,name,len(basis),round(2**(base[loss].mean()-base[ctrl].mean()),5),','.join(basis)])
        assign=list(combinations(full,n))
        W=np.full((len(assign),len(lib)),1/len(loss))
        for i,ix in enumerate(assign):W[i,list(ix)]=-1/len(ctrl)
        for t in test:
            if t not in Z:continue
            for name,b in scores.items():
                if t==name or t in refs.get(name,[]):continue
                x=Z[t]-b
                contrast=lambda a,h: 2**(x[h].mean()-x[a].mean())
                f=contrast(ctrl,loss)
                parts=[contrast(ctrl[ctrl!=i],loss[loss!=i]) for i in full]
                corners=[contrast(ctrl[ctrl!=i],loss[loss!=j]) for i in ctrl for j in loss]
                change=W@x
                rank=sum(change<=np.log2(f)+1e-10)
                records.append([acc,group,t,name,len(ctrl),len(loss),*np.round([f,min(parts),max(parts),min(corners),max(corners)],5),rank,len(assign)])
    emit('library_context','GSE group target reference nc nk geo_FC single_min single_max both_min both_max partitions_as_low partitions',records)
    emit('library_reference','GSE group panel genes geo_FC symbols',effects)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
