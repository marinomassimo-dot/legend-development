"""Post hoc comparison inside each GSE158684 pool.
From repository root, python3 within241.py OUT
"""
import sys
from pathlib import Path
import numpy as np
from glial241 import pools, write_table


def main(out):
    panel = 'GJA1 GJB6 ATP1A2 SLC1A2 SOX9 GLUL ALDOC FGFR3'.split()
    pools.PANEL = panel
    depth, arm, x, hits = pools.read()
    rows = []
    for group in (0, 1):
        for name, pos in [('original', hits['Astro']), ('other', (x[:, 4:] > 0).sum(axis=1))]:
            for need in [2, 3]:
                base = (pos >= need) & (arm == group)
                for key, n in hits.items():
                    if key != 'Astro':
                        base &= n < need
                # A non-detection cannot exclude expression. Use detection patterns only as strata.
                lab = (x[:, 0] > 0).astype(int) + 2*(x[:, 1] > 0)
                for lo, hi in [(1, 2), (1, 0), (2, 0), (3, 0)]:
                    keep = base & np.isin(lab, [lo, hi])
                    if not keep.any():
                        continue
                    for bins in [1, 5, 10]:
                        idx = np.searchsorted(np.quantile(depth[keep], np.arange(1, bins)/bins), depth)
                        masks = [base & (lab == v) for v in (lo, hi)]
                        size = np.stack([np.bincount(idx[i], minlength=bins) for i in masks])
                        common = size.min(axis=0)
                        if not common.sum():
                            continue
                        estimates = []
                        for mask in masks:
                            w = common[idx[mask]]/size[len(estimates), idx[mask]]
                            levels = np.average(x[mask, 2:4]/depth[mask, None], weights=w, axis=0)
                            estimates.append(levels[0]/levels[1] if levels[1] else np.nan)
                        ratio = estimates[0]/estimates[1] if estimates[1] else np.nan
                        rows.append([group, name, need, lo, hi, bins, *size.sum(1), sum(common),
                                     *[round(v, 6) if np.isfinite(v) else 'NA' for v in [*estimates, ratio]]])
    write_table(out/'within241.tsv',
                'arm panel need first second bins first_n second_n common first_ratio second_ratio contrast', rows)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
