"""Exploratory aggregate contrasts in five public WWOX comparisons, all untreated.

Call with the same input directory as handling.py. The quantity is a contrast in
bulk RNA. No estimates of metabolic rates or gene independence are made here.
"""
import csv
from itertools import islice
from pathlib import Path
import sys
import numpy as np
from handling import wwox, NEURONAL, nuclei

GROUPS = {
    'MAS': 'GOT1 GOT2 MDH1 MDH2 SLC25A11 SLC25A12'.split(),
    'mitochondria': 'CS VDAC1 TOMM20 COX4I1 ATP5F1A'.split(),
    'neuronal': NEURONAL,
    'FAD_users': 'SDHA ETFDH DLD GSR'.split(),
}
EXTRA = ['GPD1', 'SLC25A13', 'MCU']
ALL = ['GPD2'] + EXTRA + sum(GROUPS.values(), [])


def rows(mat, ref, ko):
    # Older mouse annotation uses Atp5a1 for the ATP synthase alpha subunit.
    if 'ATP5F1A' not in mat and 'ATP5A1' in mat:
        mat = dict(mat, ATP5F1A=mat['ATP5A1'])
    missing = [g for g in ALL if g not in mat]
    if missing:
        raise ValueError(f'Unresolved gene names: {missing}')
    log = {g: np.log2(1 + mat[g]) for g in ALL}
    def delta(v, omit=None):
        def avg(indices):
            return np.mean([v[i] for i in indices if i != omit])
        return avg(ko) - avg(ref)
    def row(name, v, markers):
        contrasts = [delta(v, i) for i in ref+ko]
        changes = [delta(log['GPD2']-np.mean([log[m] for m in markers if m != g], axis=0))
                   for g in markers] if len(markers) > 1 else []
        crossed = [delta(log['GPD2']-np.mean([log[m] for m in markers if m != g], axis=0), i)
                   for g in markers for i in ref+ko] if len(markers) > 1 else []
        individual = [delta(log['GPD2'] - log[g]) for g in markers]
        return (name, delta(v), min(contrasts), max(contrasts),
                min(changes,default=None), max(changes,default=None),
                min(crossed,default=None), max(crossed,default=None),
                min(individual,default=None), max(individual,default=None))
    for g in ALL:
        yield row(g, log[g], [])
    for name, members in list(GROUPS.items()) + [(g, [g]) for g in EXTRA]:
        v = log['GPD2'] - np.mean([log[g] for g in members], axis=0)
        assert abs(delta(v)-(delta(log['GPD2'])-np.mean([delta(log[g]) for g in members]))) < 1e-8
        yield row('GPD2_vs_'+name, v, members)


def main(files):
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('model ref_n ko_n endpoint delta_log2p1 omit_library_min omit_library_max omit_marker_min omit_marker_max joint_min joint_max single_min single_max'.split())
    for name, _, mat, (ref, ko), _ in islice(wwox(files, None), 5):
        for label, *values in rows(mat, ref, ko):
            writer.writerow([name, len(ref), len(ko), label] +
                            ['NA' if v is None else f'{v:.4f}' for v in values])


def nuclear(files):
    panel = [g.capitalize() for g in ['GPD2', 'GPD1', 'MCU'] + GROUPS['MAS']]
    nuclei.PANEL = panel
    nuclei.EXCLUDE.update(panel)
    names, ctrl = nuclei.load(files, 'ctrl')
    other, ko = nuclei.load(files, 'ko')
    assert names == other
    arms = [ctrl, ko]
    markers, scores = nuclei.classes(arms, False)
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow('class mode n_ctrl n_ko umi_ctrl umi_ko cpm_ctrl cpm_ko gpd2 log2p1_relative_MAS MAS_both_ge20 relative_restricted gpd1 mcu'.split())

    def emit(cls, mode, n, m, table):
        u, v, a, b, d = table['Gpd2']
        mas = [table[t] for t in panel[3:]]
        supported = [row for row in mas if min(row[:2]) >= 20]
        rel = d - np.mean([r[-1] for r in mas])
        restricted = d - np.mean([r[-1] for r in supported]) if supported else None
        writer.writerow([cls, mode, n, m, int(u), int(v), f'{a:.4f}', f'{b:.4f}',
                         f'{d:.4f}', f'{rel:.4f}', len(supported),
                         'NA' if restricted is None else f'{restricted:.4f}',
                         f"{table['Gpd1'][-1]:.4f}", f"{table['Mcu'][-1]:.4f}"])

    masks = [d >= 500 for d, *_ in arms]
    table = {}
    for symbol in panel:
        pair = [(g[symbol][mask].sum(), 1e6*np.mean(g[symbol][mask]/d[mask]))
                for (d, g, *_), mask in zip(arms, masks)]
        (u, a), (v, b) = pair
        table[symbol] = (u, v, a, b, np.log2(1 + b)-np.log2(1 + a))
    emit('all', 'unweighted', int(masks[0].sum()), int(masks[1].sum()), table)
    for mode in ('primary', 'fine', 'depth', 'two'):
        for k in range(3):
            values = list(nuclei.compare(arms, markers, scores, names, k, mode))
            table = {r[2]: (r[6], r[7], r[8], r[9], r[12]) for r in values}
            emit(values[0][0], mode, values[0][3], values[0][4], table)


if __name__ == '__main__':
    {'bulk': main, 'nuclei': nuclear}[sys.argv[1]](Path(sys.argv[2]))
