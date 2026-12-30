"""Regional and cell-state controls for astrocyte RNA. Public data only.
Run python3 path/to/ion242.py OUT from root with inputs in replay242.md.
"""
import csv
from itertools import product
from pathlib import Path
import sys
import numpy as np
import mix179 as pools
from repeated216 import counts, design, labels, tagsets, REGIONS

GENES = 'SLC4A4 ATP1A2 KCNJ10 SLC1A2 GJA1 GJB6'.split()
PAIRS = [(0, 1), (0, 2), (0, 3), (2, 1), (2, 3), (1, 3), (4, 5)]


def save(path, columns, rows):
    with path.open('w') as f:
        t = csv.writer(f, delimiter='\t', lineterminator='\n')
        t.writerow(columns.split())
        for row in rows:
            t.writerow([round(x, 6) if isinstance(x, (float, np.floating)) else x for x in row])


def nuclear(out):
    other = 'SOX9 GLUL ALDOC FGFR3'.split()
    pools.PANEL = GENES + other
    depth, ko, x, hits = pools.read()
    cpm = 1e6 * x[:, :6] / depth[:, None]
    cx = (x[:, 4] > 0) + 2 * (x[:, 5] > 0)
    rows = []
    for alternate, minimum, excl, bins in product([0, 1], [2, 3], [0, 1], [10, 5, 1]):
        pos = (x[:, 6:] > 0).sum(1) if alternate else hits['Astro']
        sel = pos >= minimum
        for key in hits:
            if key != 'Astro':
                sel &= hits[key] < minimum
        if excl:
            sel &= hits['Exc'] + hits['Inh'] == 0
        bucket = np.searchsorted(np.quantile(depth[sel], np.arange(1, bins)/bins), depth)
        for matched in [0, 1]:
            strata = bucket * 4 + cx * matched
            size = np.bincount((strata * 2 + ko)[sel], minlength=bins*8).reshape(-1, 2)
            wt = size.min(1)
            if wt.sum() == 0:
                continue
            w = wt[strata[sel]] / size[strata[sel], ko[sel]]
            arm = ko[sel]
            mean = np.array([w[arm == a] @ cpm[sel][arm == a] / wt.sum() for a in range(2)])
            total = np.array([x[sel][(arm == a) & (w > 0), :6].sum(0) for a in range(2)])
            assert mean.min() > 0
            fold = mean[1]/mean[0]
            rows.append([alternate, minimum, excl, bins, matched, *np.bincount(arm), wt.sum(),
                         *total[0], *total[1], *fold, *(fold[i]/fold[j] for i,j in PAIRS)])
    cols = ('alt markers exclude_neuronal bins cxmatch ctrl ko overlap ' +
            ' '.join(s+g for s in ['ctrl_', 'loss_', 'fold_'] for g in GENES) +
            ' ' + ' '.join(GENES[i]+'_'+GENES[j] for i,j in PAIRS))
    save(out/'ion242.tsv', cols, rows)


def across(out):
    names, data = counts()
    a, b = tagsets(names)
    rows = []
    for tags, regions in [(a, REGIONS[:3]), (b, REGIONS)]:
        idx = design(names, tags, regions)
        ko, _, _, _ = labels(['CTX_'+t for t in tags])
        z = np.stack([data[g][idx] for g in GENES])
        assert z.min() > 0
        for i,j in PAIRS:
            v = np.log2(z[i]/z[j])
            for name, vec in list(zip(regions, v)) + [('front', v[:3].mean(0))]:
                def effect(drop):
                    m = np.arange(len(ko)) != drop
                    return 2**(vec[m & ko].mean() - vec[m & ~ko].mean())
                omission = [effect(t) for t in range(len(ko))]
                rows.append([len(tags), name, GENES[i], GENES[j], effect(-1), min(omission), max(omission)])
    save(out/'region242.tsv', 'tags region target ref fold min_drop max_drop', rows)


if __name__ == '__main__':
    nuclear(Path(sys.argv[1]))
    across(Path(sys.argv[1]))
