"""Descriptive analysis of spontaneous recordings. Itatani & Zavaglia, CC BY 4.0.
DOI 10.5281/zenodo.22755004. Run python3 recruit241.py CACHE OUT with the
archive pinned by neuro210. No interventions, event labels or assigned genotypes.
"""
from pathlib import Path
import sys
import numpy as np
from neuro210 import load, write_table


def counts(spikes, refs, a, b):
    return np.searchsorted(spikes, refs+b) - np.searchsorted(spikes, refs+a)


def estimate(channels, offset):
    # Every unequal pair within a stratum of fixed anchor and exact spike count
    # gets the same weight. Also average strata equally as a sensitivity check.
    diffs, weights, anchors = [], [], []
    nref = empty = eligible = contributing = 0
    for anchor, series in enumerate(channels):
        if not len(series):
            continue
        t = series[(np.diff(series, prepend=-1) >= .2) & (series >= .2) & (series <= 599.8)]
        others = channels[:anchor] + channels[anchor+1:]
        nref += len(t)
        x = np.array([counts(s, t, offset, .1) for s in others])
        n = x.sum(axis=0)
        empty += np.count_nonzero(n == 0)
        active = (x > 0).sum(axis=0)
        ok = (n >= 2) & (n <= 20)
        eligible += np.count_nonzero(ok)
        if not ok.any():
            continue
        t, n, active = t[ok], n[ok], active[ok]
        timing = [sum(counts(s, t, offset, w) for s in others)/n for w in [.005, .01, .02]]
        later = sum(counts(s, t, .1, .2) for s in others)
        data = np.column_stack([*timing, later, later > 0, active])
        for total in np.unique(n):
            sel = n == total
            a = active[sel]
            if a.max() == a.min():
                continue
            contributing += len(a)
            hist = np.bincount(a)
            below = (np.cumsum(hist) - hist)[a]
            above = len(a) - hist[a] - below
            pairs = int(below.sum())
            assert pairs == above.sum() and pairs > 0
            delta = (below - above) @ data[sel] / pairs
            assert delta[-1] >= 1 - 1e-8
            weights.append(pairs)
            diffs.append(delta)
            anchors.append(anchor)
    if not weights:
        return [nref, empty, eligible, contributing, 0, 0, 0] + ['NA']*8
    results = np.average(diffs, axis=0, weights=weights)
    by_anchor = [np.average(np.array(diffs)[np.array(anchors) == i, 1],
                            weights=np.array(weights)[np.array(anchors) == i]) for i in sorted(set(anchors))]
    return [nref, empty, eligible, contributing, len(diffs), len(set(anchors)), sum(weights),
            *results, np.mean(diffs, axis=0)[1], np.mean(by_anchor)]


def run(cache, out):
    rows = []
    for i, batch, length, channels in load(cache):
        if length < 600:
            continue
        channels = [v[v < 600] for v in channels]
        for reverse in (0, 1):
            v = [600-s[::-1] for s in channels] if reverse else channels
            for offset in [0., .0005, .002]:
                rows.append([i, batch, reverse, offset, *estimate(v, offset)])
    header = ('record series reverse omit_s refs empty eligible contributing strata anchors pairs '
              'early5 early10 early20 subsequent_count subsequent_any active early10_equal_strata early10_equal_anchor')
    write_table(out/'trigger241.tsv', header, rows)
    summary = []
    for direction in (0, 1):
        for off in (0., .0005, .002):
            for minimum in [1, 50, 200]:
                kept = [v for v in rows if v[2:4] == [direction, off] and v[7] >= minimum]
                if not kept:
                    continue
                for j, key in enumerate(header.split()[11:], 11):
                    x = np.array([row[j] for row in kept])
                    summary.append([direction, off, minimum, key, len(x), sum(x > 1e-10),
                                    sum(x < -1e-10), *np.quantile(x, [.25, .5, .75])])
    write_table(out/'timing241.tsv', 'reverse omit_s min_contributing measure n up down q25 median q75', summary)


if __name__ == '__main__':
    run(Path(sys.argv[1]), Path(sys.argv[2]))
