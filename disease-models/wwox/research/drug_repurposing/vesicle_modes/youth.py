"""One juvenile pool per arm, reusing the recruitment gates. No animal significance."""
from tools_vt import *
from nuclear_balance import gate
from extend import extra
from collections import Counter
import numpy as np
def run(path):
    mat=np.load(path)
    z,d,names,arm=(mat[g] for g in ('z','d','names','arm'));names=list(names);c=Counter(names)
    targets=[g.upper() if g!='Meak7' else 'TLDC1' for g in extra]+'CLCN3 CLCN4 SLC32A1 SLC17A7 ATP6V1A ATP6V1G1 ATP6V1G2 WWOX WDR7 DMXL2 ROGDI'.split()
    rows=[];co=[];w0=(arm[:,None]==np.arange(2)).astype(float)
    ref=np.sum([z[names.index(g)] for g in ('SYP','SV2A','SYN1','VAMP2')],axis=0)
    pick=[(['pool',0,'raw',*w0.sum(0).astype(int),int(w0.sum(0).min())],w0/w0.sum(0))]
    for a,w in [*pick,*gate(z,d,names,arm)]:
        def avg(x):return (x*1.e6/d)@w
        ves=avg(ref)
        pres=[(z[names.index(g)]>0)for g in ('TBC1D24','CLCN3','ATP6V1A','SLC32A1','SLC17A7')]
        for g in targets:
            if c[g]!=1:continue
            u=z[names.index(g)].astype(float);ok=w>0
            x=avg(u)
            y=x/ves
            ratio=lambda t:t[1]/t[0] if t[0]>0 else None
            rows.append([*a,g,*(u@ok).astype(int),*((u>0).astype(float)@ok).astype(int),*x,ratio(x),ratio(y)])
        for k,r in zip(('VGAT','VGLUT1'),pres[3:]):
            for h in range(2):
                use=w[:,h]>0
                x,y,b=[(v&use)for v in pres[:3]]
                co.append([*a,k,h,sum(use&r),sum(x),sum(y),sum(b),sum(r&x),sum(r&y),sum(x&y&b&r)])
    write('young','class depth state ctrl loss mass gene C_UMI K_UMI C_detect K_detect C_cpm K_cpm fold fold_per_ves',rows)
    write('young_joint','class depth state ctrl loss mass loader arm carrier Tbc Cl3 V1a carrier_Tbc carrier_Cl3 all_four',co)
    write('young_names','gene copies',[(g,c[g])for g in targets])
if __name__=='__main__':run(Path(sys.argv[1]))
