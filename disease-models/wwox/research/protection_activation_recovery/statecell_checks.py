"""Post hoc litter checks and aggregate co-detection in thalamic glutamatergic profiles."""
import sys
from pathlib import Path
import numpy as np
from statecell import load_arms, save


def run(cache, out):
    out.mkdir(exist_ok=True, parents=True)
    genes, targets, arms, depth, x, source, litter, cat, cortex, hip, exc, inh, pv, th, nn = load_arms(cache)
    selector = th & exc
    q = np.searchsorted(np.quantile(depth[selector],np.arange(1,5)/5),depth[selector])
    _, st = np.unique(np.column_stack([cat[selector],q]),axis=0,return_inverse=True)
    st = st.ravel()
    size = np.bincount(3*st+arms[selector],minlength=3*(st.max()+1)).reshape(-1,3)
    w = size.min(1)[st]/size[st,arms[selector]]
    ix = np.flatnonzero(selector)[w>0]
    w = w[w>0]
    a = arms[ix]
    ls = np.unique(litter[ix])
    y = x[ix][:,[genes.index(g) for g in ('Hcn2','Hcn4','Adrb1','Wwox')]]
    u = y * 1e6/depth[ix,None]
    groups = cat[ix,2]
    major = np.bincount(groups,weights=w).argmax()
    def avg(mask):
        return np.stack([np.average(u[t],axis=0,weights=w[t]) for j in range(3) for t in [mask & (a==j)]])
    def score(data):
        folds = data[0]/data[1:].mean(0)
        return np.r_[folds,folds[0]/folds[1]]
    allmeans = avg(a>=0)
    indiv = np.stack([avg(litter[ix]==l) for l in ls])
    ratios = np.stack([score(m) for m in indiv])
    common = np.stack([allmeans,indiv.mean(0),avg(groups!=major)])
    results=[]
    for k,item in enumerate(['Hcn2','Hcn4','Adrb1','Wwox','Hcn2_over_Hcn4']):
        results.append([item,*[score(m)[k] for m in common],int((ratios[:,k]>1).sum()),len(ls),
                        int(((ratios[:,2]>1)&(ratios[:,4]>1)).sum()),int((groups[a==0]==major).sum())])
    save(out/'statecell_litters.tsv','item weighted equal_litter without_largest_group litters_above_one litters both_above_one removed_W',results)
    rows=[]
    for i,arm in enumerate(targets):
        v=y[a==i,:3]>0
        rows.append([arm,len(v),*(v.sum(0).tolist()),int(v.all(1).sum()),int(v[:,[0,2]].all(1).sum())])
    save(out/'statecell_detection.tsv','arm profiles Hcn2 Hcn4 Adrb1 all_three Hcn2_and_Adrb1',rows)


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
