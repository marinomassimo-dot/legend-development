"""Public Wwox mosaic. From project root run python3 conditional342.py CACHE OUT.
Requires cycle 248 input hashes. Sensitivity after inspection of joint341.
"""
import sys

if __name__ == "__main__":
    if any(arg in ("-h", "--help") for arg in sys.argv[1:]):
        print(__doc__)
        raise SystemExit(0)
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)

from pathlib import Path
import csv
import numpy as np
from balance227 import support
from oxidant248 import load


def diff(sums):
    """Defense detection conditional on Kcnq5 detection, on a risk-difference scale."""
    size, channel, defense, joint = np.moveaxis(sums, -1, 0)
    with np.errstate(divide='ignore', invalid='ignore'):
        delta = joint/channel - (defense-joint)/(size-channel)
    return delta


def main(cache, out):
    names, arm, depth, raw, animal, litter, cat, masks = load(cache)
    panels = {'Gpx1':'Gpx1', 'synthesis':'Gclc Gclm Gss', 'Gsr':'Gsr', 'Prdx2':'Prdx2'}
    first = raw[:,names.index('Kcnq5')] > 0
    rng = np.random.default_rng(20261230)
    reps = 20000
    with (out / 'conditional342.tsv').open('w',newline='') as f:
        write = csv.writer(f, delimiter='\t', lineterminator='\n').writerow
        write(['class','bins','weighting','defense','reference','animals','litters',
               'tagged_n','target_gap','ref_gap','gap_difference','q025','q975','valid','draws',
               'min_leave_litter','max_leave_litter'])
        for label in ('ctxPV','ctxOtherI','ctxE'):
            for bins in (5,1,10):
                sets = support(masks[label],cat,arm,depth,bins)
                mice = sorted({animal[z[0][0]] for z in sets})
                ls = sorted({litter[z[0][0]] for z in sets})
                draws = rng.multinomial(len(ls), np.ones(len(ls))/len(ls), size=reps)
                totals = {m:sum(min(map(len,z)) for z in sets if animal[z[0][0]]==m) for m in mice}
                for name,genes in panels.items():
                    second = raw[:,[names.index(h) for h in genes.split()]].sum(axis=1)>0
                    a = np.column_stack([np.ones(len(first)),first,second,first&second])
                    per = np.zeros((2,len(ls),3,4))
                    for z in sets:
                        m=animal[z[0][0]]
                        h=ls.index(litter[z[0][0]])
                        b = min(map(len,z))*np.array([a[q].mean(0) for q in z])
                        per[0,h]+=b
                        per[1,h]+=b/totals[m]
                    for method,y in zip(('overlap','equal_mouse'),per):
                        d = diff(y.sum(axis=0))
                        boot = diff(np.einsum('ij,jkl->ikl',draws,y))
                        omit = diff(y.sum(axis=0)[None]-y)
                        for j,ref in enumerate(('N','S'),1):
                            v = boot[:,0]-boot[:,j]
                            v = v[np.isfinite(v)]
                            o = omit[:,0]-omit[:,j]
                            assert np.isfinite(o).all() and len(v)>0
                            outvals=[d[0],d[j],d[0]-d[j],*np.quantile(v,[.025,.975])]
                            write([label,bins,method,name,ref,len(mice),len(ls),
                                   sum(len(z[0]) for z in sets),*[round(float(e),6) for e in outvals],
                                   len(v),reps,round(float(min(o)),6),round(float(max(o)),6)])


if __name__ == '__main__':
    main(*map(Path,sys.argv[1:]))
