"""Public GSE215425 × GSE52564. Run from repository root with Python, xlrd and numpy.
Technical sensitivities, no independent animals added by varying the reference profile.
"""
import itertools
from pathlib import Path
import sys
import numpy as np
from profiles177 import reference, profile
from repeated216 import counts, design, labels, tagsets, REGIONS
from ph242 import save
from ion242 import GENES, PAIRS


def run(out):
    genes, raw = reference()
    names, data = counts()
    tags, _ = tagsets(names)
    sub = design(names, tags, REGIONS[:3])
    ko, male, weights, actual = labels(['CTX_'+t for t in tags])
    idx = np.array([i for i,g in enumerate(genes) if g in data and
                    data[g][sub].min()>0 and raw[i].min(1).sum()>=1])
    sy = [genes[i] for i in idx]
    r = raw[idx]
    y = np.log2(np.stack([data[g][sub] for g in sy]))
    level = y.mean((1,2))
    t = np.array([sy.index(g) for g in GENES])
    ref = np.flatnonzero(~np.isin(np.arange(len(sy)),t))
    v = y.mean(1)
    target = GENES+[GENES[a]+'/'+GENES[b] for a,b in PAIRS]
    m = np.arange(len(ko))
    keep = [m!=j for j in range(len(ko))]
    def diff(a):
        return a[:,ko].mean(1)-a[:,~ko].mean(1)
    def summary(a):
        z = np.stack([a[:,k&ko].mean(1)-a[:,k&~ko].mean(1) for k in keep])
        return np.stack((diff(a), z.min(0), z.max(0), a@weights[actual]))
    def with_pairs(a):
        return np.vstack([a]+[a[i]-a[j] for i,j in PAIRS])
    base = summary(with_pairs(v[t]))
    records, support, near = [],[],[]
    for sel in [None]+list(itertools.product([0,1],repeat=7)):
        refmat = r.mean(2) if sel is None else r[:,np.arange(7),list(sel)]
        h = profile(refmat)
        distance = ((h[ref,None,:]-h[None,t,:])**2).sum(2)/2
        for scale in [0,4,8]:
            score = distance if not scale else distance+((level[ref,None]-level[t])/scale)**2
            order = np.argsort(score,axis=0,kind='stable')[:100]
            for k in (20,50,100):
                ii = ref[order[:k]]
                stats = summary(with_pairs(v[t]-v[ii].mean(0)))
                records.append((sel is None, scale, k, stats))
                if sel is None:
                    for j,g in enumerate(GENES):
                        support.append([g,scale,k,len(sy),refmat[t[j],0]/refmat[t[j]].sum(),
                                        level[t[j]],level[ii[:,j]].mean(),distance[order[:k,j],j].mean(),
                                        (diff(v[ii[:,j]])<=diff(v[t])[j]).mean()])
                        if k==50 and scale==8:
                            near.extend([[g,sy[i],level[i],level[t[j]],score[m,j],diff(v[[i]])[0]]
                                         for m,i in zip(order[:k,j],ii[:,j])])
    rows = []
    for scale,k in itertools.product([0,4,8],[20,50,100]):
        vals = np.stack([a for _,s,h,a in records if s==scale and h==k])
        assert vals.shape==(129,4,len(target))
        for j,g in enumerate(target):
            q = vals[:,:,j]
            rows.append([g,scale,k,2**base[0,j],2**q[0,0],2**q[0,3],2**q[1:,0].min(),2**q[1:,0].max(),
                         2**q[:,1].min(),2**q[:,2].max(),int((q[:,2]<0).sum()),len(q)])
    save(out/'relative244.tsv','target scale k raw pooled_reference pooled_sex_balanced min_ref max_ref min_drop max_drop all_drops_lower specifications',rows)
    save(out/'support244.tsv','target scale k eligible astro_fraction target_log2 reference_log2 mean_squared_hellinger fraction_as_low',support)
    save(out/'neighbors244.tsv','target neighbor neighbor_log2 target_log2 distance neighbor_log2_effect',near)
    side = []
    for region in REGIONS:
        ids = np.array([j for j,l in enumerate(names) if l.startswith(region+'_')])
        mut,_,_,_ = labels([names[j] for j in ids])
        for g in ['HCAR2','KCNJ3','KCNJ6','KCNJ11','ABCC8','KCNQ2','KCNQ3','KCNMA1']:
            x = data[g][ids]
            fold = 2**(np.log2(x[mut]).mean()-np.log2(x[~mut]).mean()) if x.min()>0 else 'NA'
            side.append([region,g,(~mut).sum(),mut.sum(),(x[~mut]>0).sum(),(x[mut]>0).sum(),
                         np.median(x[~mut]),np.median(x[mut]),fold])
    save(out/'channels244.tsv','region target controls mutants control_detected mutant_detected control_median mutant_median geometric_fold',side)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
