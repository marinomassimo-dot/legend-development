"""Public WWOX contrasts. See handling.py for the reference inputs and units."""
from pathlib import Path
import sys
import csv
from itertools import islice
from handling import wwox, nuclei, NEURONAL
import numpy as np

PANEL = 'GPD2 GPD1 SLC23A2 SLC2A3 SLC16A7 IMMP2L CKB CKMT1'.split()


def bulk(files):
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('context gene n_ref n_ko log2p1 omit_min omit_max vs_neural joint_omit_min joint_omit_max'.split())
    for name, _, mat, (ref, ko), _ in islice(wwox(files, None), 5):
        def contrast(v, drop=None):
            def avg(ids):
                return np.mean([v[i] for i in ids if drop != i])
            return avg(ko) - avg(ref)

        def background(exclude=None):
            return np.mean([np.log2(1 + mat[g]) for g in NEURONAL if g != exclude], axis=0)

        for g in PANEL:
            if g not in mat or not mat[g][ref+ko].any():
                print(name, g, 'unresolved', file=sys.stderr)
                continue
            x = np.log2(1 + mat[g])
            omissions = [contrast(x, k) for k in ref+ko]
            crossed = [contrast(x - background(m), k) for k in ref+ko for m in NEURONAL]
            values = [contrast(x), min(omissions), max(omissions), contrast(x-background()),
                      min(crossed), max(crossed)]
            writer.writerow([name, g, len(ref), len(ko), *[round(z, 5) for z in values]])


def pooled(files):
    nuclei.PANEL = [g.capitalize() for g in PANEL]
    nuclei.EXCLUDE.update(nuclei.PANEL)
    names, ctrl = nuclei.load(files, 'ctrl')
    other, ko = nuclei.load(files, 'ko')
    assert names == other
    arms = [ctrl, ko]
    markers, scores = nuclei.classes(arms, False)
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('class mode gene ref_n ko_n weight ref_umi ko_umi ref_cpm ko_cpm ref_detection_pct ko_detection_pct delta_log2p1 both_ge20'.split())
    for mode in ('primary', 'fine', 'depth', 'two'):
        for kind in range(3):
            for row in nuclei.compare(arms, markers, scores, names, kind, mode):
                writer.writerow(row[:13] + [row[17]])


if __name__ == '__main__':
    {'bulk': bulk, 'nuclei': pooled}[sys.argv[1]](Path(sys.argv[2]))
