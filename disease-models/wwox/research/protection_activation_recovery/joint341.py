"""Public UCSC mosaic. From root run python3 joint341.py CACHE OUT.
Follow oxidant248.sha256 and oxidant248.py. Output contains aggregate statistics only.
"""
import sys

if __name__ == "__main__":
    if any(arg in ("-h", "--help") for arg in sys.argv[1:]):
        print(__doc__)
        raise SystemExit(0)
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)

import csv
from pathlib import Path
import numpy as np
from balance227 import support
from oxidant248 import load


def expected(first, second, strata):
    """Fixed margins of two binary indicators in each stratum.
    Return local null for a joint detection count, not a population test.
    """
    mass = np.ones(1)
    movable = 0
    for category in np.unique(strata, axis=0):
        keep = (strata == category).all(axis=1)
        n, a, b = map(int, (keep.sum(), first[keep].sum(), second[keep].sum()))
        lo, hi = max(0, a+b-n), min(a,b)
        if hi > lo:
            movable += n
        # Exact hypergeometric probability ratios, normalized in log space.
        j = np.arange(lo, hi, dtype=float)
        change = np.log((a-j)*(b-j)/((j+1)*(n-a-b+j+1)))
        lp = np.r_[0.0, np.cumsum(change)]
        p = np.exp(lp-lp.max())
        p = np.r_[np.zeros(lo), p/p.sum()]
        mass = np.convolve(mass, p)
    assert abs(mass.sum() - 1) < 1e-10
    qs = np.searchsorted(np.cumsum(mass), [.025, .975])
    return movable, np.arange(len(mass)) @ mass, int(qs[0]), int(qs[1])


def main(cache, out):
    names, arm, depth, raw, animal, litter, cat, masks = load(cache)
    mask = masks['ctxPV']
    panels = {'Kcnq5': 'Kcnq5', 'Kcnq23': 'Kcnq2 Kcnq3', 'Gpx1': 'Gpx1',
              'synthesis': 'Gclc Gclm Gss', 'Gsr': 'Gsr', 'Prdx2': 'Prdx2'}
    seen = {k: raw[:, [names.index(g) for g in genes.split()]].sum(axis=1)>0 for k, genes in panels.items()}
    with (out / 'joint341.tsv').open('w', newline='') as f:
        write = csv.writer(f, delimiter='\t', lineterminator='\n').writerow
        write(['bins','channel','defense','arm','profiles','animals','litters','weight','n_channel','n_defense',
               'n_both','channel_rate','defense_rate','both_rate','defense_if_seen','defense_if_other',
               'condition','movable_profiles','expected_both','lo','hi'])
        for bins in [5, 1, 10]:
            blocks = support(mask, cat, arm, depth, bins)
            k = np.quantile(depth[mask], np.arange(1, bins)/bins)
            for i, label in enumerate(['W','N','S']):
                idx = np.concatenate([b[i] for b in blocks])
                w = np.concatenate([np.repeat(min(map(len,b))/len(b[i]),len(b[i])) for b in blocks])
                assert len(set(idx))==len(idx) and np.all(arm[idx]==i)
                band = np.searchsorted(k, depth[idx])
                for chan in ['Kcnq5','Kcnq23']:
                    for defense in ['Gpx1','synthesis','Gsr','Prdx2']:
                        a, b = seen[chan][idx], seen[defense][idx]
                        def rate(y, z):
                            return round(float(w[z] @ y[z] / w[z].sum()),7) if z.any() else 'NA'
                        allidx = np.ones_like(a)
                        row = [bins,chan,defense,label,len(idx),len(set(animal[idx])),len(set(litter[idx])),
                               round(w.sum(),4),a.sum(),b.sum(),(a&b).sum(),rate(a,allidx),rate(b,allidx),
                               rate(a&b,allidx),rate(b,a),rate(b,~a)]
                        conditions = {'depth':band[:,None],'litter_depth':np.c_[litter[idx],band],
                                      'source_batch_depth':np.c_[cat[idx,:2],band]}
                        for condition, strata in conditions.items():
                            movable, avg, lo, hi = expected(a,b,strata)
                            write(row+[condition,movable,round(avg,6),lo,hi])


if __name__ == '__main__':
    main(*map(Path,sys.argv[1:]))
