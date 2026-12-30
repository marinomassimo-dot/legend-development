"""Public mosaic. Exploratory cross-guide descriptive contrasts under common control gates."""
from calibrate import get
from common import *
import sys
rows=[]
for pop in ['all','PV','SST']:
 a,w,keys,lab,ll,mice=get(sys.argv[1],pop)
 assert 'Atp6v0b' not in lab
 for gene in sorted(g for g in lab if g.startswith('Atp6') or g in ('Wwox','Gad1','Gad2','Slc32a1','Syp')):
    i=lab.index(gene)
    for endpoint in [gene]+[j for j in ('Atp6v0b','Atp6v0c','v0','v1','Slc32a1','Gad2','Syp') if j!=gene]:
        t=a[:,:,:,keys.index(endpoint)]
        def fold(y):
            z=y.sum(0)
            return z[0]/z[1:].mean() if z[1:].sum() else np.nan
        m=w[i]>0;tot=w.sum(1)
        raw=fold(t[i])
        loo=[fold(t[i][np.arange(len(m))!=h]) for h in np.flatnonzero(m)]
        v=t.sum(1)
        ix=(tot>=tot[i]/2)&(tot<=tot[i]*2)&((w>0).sum(1)>=6)&(np.arange(len(w))!=i)&(v[:,1:].sum(1)>0)
        ref=v[ix,0]/v[ix,1:].mean(1)
        rows.append([pop,gene,endpoint,tot[i],m.sum(),int(mice[i]),raw,min(loo),max(loo),len(ref),np.mean(ref<=raw)])
save('pumpguide.tsv','group guide readout support litters mice ratio low high references at_or_below',rows)
