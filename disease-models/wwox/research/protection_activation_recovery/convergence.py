"""Within-nucleus detection and conditional overlap in public Wwox guide data."""
from pathlib import Path
import sys
import numpy as np
from statecell import load_arms, save
from within import match
from public_features import expand


def run(cache, out):
    out.mkdir(exist_ok=True,parents=True)
    genes, _, arms, depth, x, source, litter, cat, cortex, hip, exc, inh, pv, th, nn = load_arms(cache)
    a = dict(zip(genes,x.T))
    a.update(expand(cache, 'convergence.sha256', depth))
    yes = {g:k>0 for g,k in a.items()}
    co = lambda names: np.logical_and.reduce([yes[g] for g in names.split()])
    gab = co('Gabbr1 Gabbr2')
    sensors = co('Adrb1 Hcn2')
    cases = {'GABAB':gab, 'beta_H2':sensors, 'beta_H2_B':gab&sensors,
             'beta_H2_B_AC24':gab&sensors&(yes['Adcy2']|yes['Adcy4']),
             'beta_H2_B_AC2':gab&sensors&yes['Adcy2'],
             'beta_H2_B_AC4':gab&sensors&yes['Adcy4'],
             'beta_H2_B_K36':gab&sensors&co('Kcnj3 Kcnj6'),
             'H2_B_A1':gab&co('Adora1 Hcn2'),
             'Kv1_any':yes['Kcna1']|yes['Kcna2']|yes['Kcna6']}
    rows,ov=[],[]
    for region,sel in [('TH_Glut',th&exc),('CTX_PV',cortex&inh&pv),('HIP_PV',hip&inh&pv)]:
        for bins in (5,3,10):
            ix,w,_=match(sel,bins,arms,depth,cat)
            if not len(ix):continue
            arm=arms[ix]
            metrics = {k:v[ix]*1e6/depth[ix] for k,v in a.items()}
            metrics.update({'detect_'+k:v[ix] for k,v in {**yes,**cases}.items()})
            raw = np.column_stack(list(metrics.values()))
            def summary(mask):
                y = np.stack([np.average(raw[k],axis=0,weights=w[k])
                              for j in range(3) for k in [mask & (arm==j)]])
                d = y[1:].mean(0)
                return np.vstack([y,d,np.divide(y[0],d,out=np.full_like(d,np.nan),where=d>0)])
            y=summary(arm>=0)
            om=np.stack([summary(litter[ix]!=l)[-1] for l in np.unique(litter[ix])])
            for j,k in enumerate(metrics):
                vals=om[np.isfinite(om[:,j]),j]
                rows.append([region,bins,k,*np.bincount(arm),w[arm==0].sum(),
                             (raw[arm==0,j]>0).sum(),*y[:,j],
                             vals.min() if vals.size else 'NA',vals.max() if vals.size else 'NA'])
            if region!='TH_Glut': continue
            # Keep within-block dependence. Use depth and subclass within each arm.
            for j in range(3):
                pick=ix[arm==j]
                bands=np.searchsorted(np.quantile(depth[pick],np.arange(1,bins)/bins),depth[pick])
                for name,other in [('B',gab),('B_AC24',gab&(yes['Adcy2']|yes['Adcy4'])),
                                   ('B_K36',gab&co('Kcnj3 Kcnj6'))]:
                    expected=0
                    labels=np.unique(np.column_stack([cat[pick,3],bands]),axis=0,return_inverse=True)[1].ravel()
                    for i in np.unique(labels):
                        ind=pick[labels==i]
                        expected+=sensors[ind].sum()*other[ind].mean()
                    ov.append([bins,j,name,len(pick),sensors[pick].sum(),other[pick].sum(),
                               (sensors[pick]&other[pick]).sum(),expected])
    save(out/'convergence.tsv','region bins metric W_n N_n S_n W_weight W_detect W N S combined fold omit_min omit_max',rows)
    save(out/'overlap.tsv','bins arm second_block n Adrb1_Hcn2_count second_count observed expected',ov)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

