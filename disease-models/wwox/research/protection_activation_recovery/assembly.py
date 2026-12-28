"""Descriptive receptor coverage. Wwox guides and two concurrent controls."""
from pathlib import Path
import sys,json
import numpy as np
from statecell import load_arms,save
from within import match
from public_features import expand


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    genes,_,arms,depth,x,source,litter,cat,ctx,hip,exc,inh,pv,th,nn=load_arms(cache)
    a=dict(zip(genes,x.T))
    for f in ('convergence.sha256','assembly.sha256'):
        a.update(expand(cache,f,depth))
    labels=next(f['valCounts'] for f in json.loads((cache/'dataset.json').read_text())['metaFields']
                if f['name']=='predicted_subclass')
    sub=lambda code: np.isin(cat[:,3],[i for i,(l,_) in enumerate(labels) if l.startswith(code+' ')])
    rows=[]
    for group,sel in [('Dopa215',sub('215')),('TH_Glut',th&exc),('TH_GABA',th&inh),
                      ('RT_ZI',sub('093')),('CTX_PV',ctx&inh&pv),('CTX_SST',ctx&inh&sub('053')),
                      ('CTX_Glut',ctx&exc)]:
        for bins in (5,3,10):
            ix,w,_=match(sel,bins,arms,depth,cat)
            if not len(ix):continue
            arm=arms[ix]
            co=lambda s: np.logical_and.reduce([a[g][ix]>0 for g in s.split()])
            raw={g:a[g][ix]*1e6/depth[ix] for g in
                 'Th Slc6a3 Slc17a6 Gad1 Hcn2 Hcn3 Hcn4 Kctd16 Kctd8 Kctd12 Gria1 Gria2 Gria3 Gria4 Gabra4 Gabrd'.split()}
            for g in ('Hcn2','Hcn3','Hcn2 Hcn3','Hcn2 Hcn4','Hcn3 Hcn4','Hcn2 Hcn3 Adrb1'):
                raw['B16_'+'_'.join(g.split())]=co('Gabbr1 Gabbr2 Kctd16 '+g)
            raw['Gabra4_Gabrd']=co('Gabra4 Gabrd')
            raw['Other_AMPA']=raw['Gria1']+raw['Gria2']+raw['Gria3']
            data=np.column_stack(list(raw.values()))
            def summary(mask):
                y=np.stack([np.average(data[k],axis=0,weights=w[k])
                            for j in range(3) for k in [mask & (arm==j)]])
                d=y[1:].mean(0)
                return np.vstack([y,d,np.divide(y[0],d,out=np.full_like(d,np.nan),where=d>0)])
            y=summary(arm>=0)
            om=np.stack([summary(litter[ix]!=l)[-1] for l in np.unique(litter[ix])]) if len(set(litter[ix]))>1 else np.full((1,len(raw)),np.nan)
            for j,k in enumerate(raw):
                vals=om[np.isfinite(om[:,j]),j]
                rows.append([group,bins,k,*np.bincount(arm),len(set(source[ix])),len(set(litter[ix])),
                             w[arm==0].sum(),(data[arm==0,j]>0).sum(),*y[:,j],
                             vals.min() if vals.size else 'NA',vals.max() if vals.size else 'NA'])
    save(out/'assembly.tsv','group bins metric W_n N_n S_n mice litters W_weight W_detect W N S combined fold omit_min omit_max',rows)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

