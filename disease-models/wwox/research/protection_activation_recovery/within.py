"""Descriptive decomposition in the public mosaic study. Same source family as statecell.py."""
from pathlib import Path
import sys
import numpy as np
from statecell import load_arms, save


def match(sel, bins, arms, depth, cat):
    rows = np.flatnonzero(sel)
    cuts = np.quantile(depth[sel], np.arange(1,bins)/bins)
    q = np.searchsorted(cuts, depth[sel])
    st = np.unique(np.column_stack([cat[sel],q]),axis=0,return_inverse=True)[1].ravel()
    sizes = np.bincount(3*st+arms[sel],minlength=3*(st.max()+1)).reshape(-1,3)
    w = sizes.min(1)[st]/sizes[st,arms[sel]]
    return rows[w>0], w[w>0], st[w>0]


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    genes, targets, arms, depth, x, source, litter, cat, cortex, hip, exc, inh, pv, th, nn = load_arms(cache)
    h2,h4,b = [x[:,genes.index(g)] for g in ['Hcn2','Hcn4','Adrb1']]
    focus = th & exc
    groups = {'all':focus,'both_Hcn':focus&(h2>0)&(h4>0),
              'Adrb1_detected':focus&(b>0),'Adrb1_undetected':focus&(b==0)}
    rows=[]
    for bins in (5,3,10):
        first = match(focus,bins,arms,depth,cat)
        for label,sel in groups.items():
            for method in (['original'] if label=='all' else ['original','rematched']):
                ix,w,_ = first if method=='original' else match(sel,bins,arms,depth,cat)
                w,ix = w[sel[ix]],ix[sel[ix]]
                a = arms[ix]
                raw = np.column_stack([h2[ix],h4[ix],b[ix],np.minimum(2,b[ix]),b[ix]>0])
                raw = raw.astype(float)
                raw[:,:4] *= 1e6/depth[ix,None]
                def scores(mask):
                    c = np.stack([np.average(raw[k],axis=0,weights=w[k])
                                  for j in range(3) for k in [mask & (a==j)]])
                    with np.errstate(divide='ignore',invalid='ignore'):
                        c = np.vstack([c,c[1:].mean(0)])
                        z = np.column_stack([c,c[:,2]/c[:,4],c[:,0]/c[:,1]])
                        return np.vstack([z,z[0]/z[1:]])
                z = scores(a>=0)
                om = np.stack([scores(litter[ix]!=l)[-1] for l in np.unique(litter[ix])])
                for j,k in enumerate(['Hcn2','Hcn4','Adrb1','Adrb1_cap2','Adrb1_detect','Adrb1_positive','Hcn2_Hcn4']):
                    if not np.isfinite(z[:,j]).all() or (label=='Adrb1_undetected' and k.startswith('Adrb1')):
                        continue
                    rows.append([label,method,bins,k,*np.bincount(a),w[a==0].sum(),
                                 *z[:,j],om[:,j].min(),om[:,j].max()])
    save(out/'within.tsv','subset weighting bins metric W_n N_n S_n W_weight W N S combined W_vs_N W_vs_S fold omit_min omit_max',rows)


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))

