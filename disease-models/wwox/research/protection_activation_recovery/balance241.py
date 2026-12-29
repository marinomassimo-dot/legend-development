"""Post hoc reweighting check of RNA co-detection, without claims of mediation.
Run from the root with python3 balance241.py OUT
"""
import sys
from pathlib import Path
import numpy as np
from glial241 import pools, write_table


def main(out):
    pools.PANEL = 'GJA1 GJB6 ATP1A2 SLC1A2 SOX9 GLUL ALDOC FGFR3'.split()
    d, k, x, h = pools.read()
    rows = []
    for panel, pos in [('original', h['Astro']), ('other', (x[:, 4:] > 0).sum(axis=1))]:
        for need in [2, 3]:
            base = pos >= need
            for key, n in h.items():
                if key != 'Astro':
                    base &= n < need
            for remove in [0, 1]:
                keep = base & ((h['Exc'] + h['Inh'] == 0) | (remove == 0))
                for nb in (1, 5, 10):
                    bins = np.searchsorted(np.quantile(d[keep], np.arange(1, nb)/nb), d)
                    for name, cols in [('depth', []), ('connexin', [0, 1]), ('pump', [2, 3])]:
                        cell = bins.copy()
                        for col in cols:
                            cell = 2*cell + (x[:, col] > 0)
                        size = np.bincount((cell*2+k)[keep], minlength=nb*2**(len(cols)+1)).reshape(-1, 2)
                        overlap = size.min(1)
                        for method in ('matched', 'common_only'):
                            per_arm = []
                            used = []
                            for group in (0, 1):
                                ix = keep & (k == group) & (overlap[cell] > 0)
                                w = overlap[cell[ix]]/size[cell[ix], group]
                                assert np.isclose(w.sum(), overlap.sum())
                                if method == 'common_only':
                                    w = np.ones_like(w)
                                m = np.average(x[ix, :4]/d[ix, None], weights=w, axis=0)
                                per_arm.append([m[0]/m[1], m[2]/m[3]])
                                used.append(ix.sum())
                            relative = np.divide(per_arm[1], per_arm[0])
                            assert np.isfinite(relative).all()
                            rows.append([panel, need, remove, nb, name, method, *used,
                                         overlap.sum(), *np.round(relative, 7)])
    write_table(out/'balance241.tsv',
                'panel need exclude bins match method ctrl ko overlap Gja1_over_Gjb6 Atp1a2_over_Slc1a2', rows)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
