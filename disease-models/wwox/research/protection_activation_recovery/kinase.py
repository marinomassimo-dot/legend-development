"""Follow-up to supply.py. Fixed matched weights in litter omissions."""
from pathlib import Path
import sys
import numpy as np
from supply import weights,match,expand,save

mito='Mdh2 Ndufs1 Vdac1 Sdha'
gly='Tpi1 Pgam1 Eno2 Aldoa Pkm'


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    a,arms,depth,source,litter,cat,ctx,exc,inh,pv,sst,th,gu=weights(cache)
    a.update(expand(cache,'context.sha256',depth))
    rows=[]
    for group,mask in [('PV',inh&pv),('SST',inh&sst),('exc',exc)]:
        for bins in (5,3,10):
            ix,w,_=match(ctx&mask,bins,arms,depth,cat)
            arm=arms[ix]
            data={g:v[ix]*1e6/depth[ix] for g,v in a.items()}
            def calc(use):
                vals={g:np.array([np.average(v[q],weights=w[q]) for j in range(3)
                                  for q in [use&(arm==j)]]) for g,v in data.items()}
                for g,r in vals.items():
                    vals[g]=np.append(r,r[1:].mean())
                for key,markers in [('mito',mito),('gly',gly)]:
                    vals[key]=np.prod([vals[g] for g in markers.split()],axis=0)**(1/len(markers.split()))
                for k in ['Ckb','Ckmt1','Slc12a5']:
                    for den in ['Ckmt1','mito','gly','Snap25']:
                        if den!=k and min(vals[den])>0:
                            vals[k+'/'+den]=vals[k]/vals[den]
                return vals
            m=calc(arm>=0)
            om=[calc(litter[ix]!=l) for l in np.unique(litter[ix])]
            for g,r in m.items():
                if g not in ('Ckb','Ckmt1','mito','gly','Slc12a5') and '/' not in g:continue
                ratio=[r[0]/v if v>0 else 'NA' for v in r[1:]]
                other=[d[g][0]/d[g][-1] for d in om if g in d and d[g][-1]>0]
                rows.append([group,bins,g,*np.bincount(arm),len(set(litter[ix])),*r,*ratio,
                             len(other),min(other,default='NA'),max(other,default='NA')])
    save(out/'kinase.tsv','group bins metric W_n N_n S_n litters W N S combined vs_N vs_S fold omissions omit_min omit_max',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))
