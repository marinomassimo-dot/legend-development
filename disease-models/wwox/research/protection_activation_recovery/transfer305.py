"""Exploratory transport across models after the cycle 305 P17 contrasts.
From repository root run python3 -B path/to/transfer305.py OUT. No offsets.
No aggregation across regions or analysis of identifiable material.
"""
import argparse
from pathlib import Path
import numpy as np
from branch276 import design, pinned
from bridge305 import save
from tissue176 import readtissue
from variant178 import counts, REGIONS

GENES = 'NPTN SLC12A5 GABRA1 GABRA2 GABRG2 GAD1 GAD2'.split()
REFS = {'syn': ['SV2A', 'SYT1'], 'four': ['SYN1', 'SYT1', 'SNAP25', 'MAP2']}
PANEL = sorted(set(GENES + REFS['syn'] + REFS['four']))


def report(rows, study, group, ctrl, strata, measures, denominators):
    def contrast(x, keep):
        terms = []
        for s in np.unique(strata):
            a = x[keep & (strata == s) & ctrl]
            b = x[keep & (strata == s) & ~ctrl]
            if not len(a) or not len(b):
                return np.nan
            terms.append(np.log(b).mean() - np.log(a).mean())
        return np.exp(np.mean(terms))

    for name, den in denominators.items():
        for g, v in measures.items():
            if name in GENES and g != dict(GABRA1='GABRA2', GAD1='GAD2')[name]:
                continue
            if (v <= 0).any() or (den <= 0).any():
                rows.append([study, group, sum(ctrl), sum(~ctrl), g, name, 0, *[np.nan]*3])
                continue
            x = v / den
            full = contrast(x, np.ones_like(ctrl))
            omit = [contrast(x, k) for k in ~np.eye(len(ctrl), dtype=bool)]
            ok = [y for y in omit if np.isfinite(y)]
            rows.append([study, group, sum(ctrl), sum(~ctrl), g, name, len(ok), full,
                         min(ok, default=np.nan), max(ok, default=np.nan)])


def comparisons(rows, study, group, ctrl, strata, data, depth=None):
    refs = {tag: np.prod([data[g] for g in panel], axis=0)**(1/len(panel))
            for tag, panel in REFS.items()}
    if depth is not None:
        refs['library'] = depth
    refs.update(GABRA1=data['GABRA1'], GAD1=data['GAD1'])
    report(rows, study, group, ctrl, strata, {g: data[g] for g in GENES}, refs)


def run(out):
    rows = []
    tag, _, data, c, mat = next(x for x in readtissue(PANEL) if x[0]=='GSE156243')
    comparisons(rows, tag, 'WiBR3', c, np.zeros(len(c)), data, mat.sum(axis=0))
    labels, data = counts()
    for region in REGIONS:
        take = np.array([s.startswith(region+'_') for s in labels])
        names = np.array(labels)[take]
        ctrl = np.array(['P47T/P47T' not in s for s in names])
        sex = np.array(['_M' in s for s in names])
        comparisons(rows, 'GSE215425', region, ctrl, sex, {g: data[g][take] for g in PANEL})
    for study, c, records in design(pinned()[1], PANEL):
        if study not in ('GSE158681', 'GSE158682'):
            continue
        for proxy in (False, True):
            by_gene = {g: {} for g in PANEL}
            for tid, (g, k, eff, tpm) in records.items():
                if k == 'protein_coding':
                    by_gene[g][tid] = tpm * (eff if proxy else 1)
            totals = {g: sum(a.values()) for g, a in by_gene.items()}
            group = 'eff_length_proxy' if proxy else 'coding_TPM'
            comparisons(rows, study, group, c, np.zeros(len(c)), totals)
            long_kcc = totals['SLC12A5'] - by_gene['SLC12A5']['ENSMUST00000202479']
            report(rows, study, group, c, np.zeros(len(c)),
                   {'long': long_kcc, 'Ig1': by_gene['NPTN']['ENSMUST00000177292']},
                   {'syn': np.sqrt(totals['SV2A'] * totals['SYT1'])})
    save(out, 'transfer', 'study region_or_method controls mutants target denominator valid_omissions ratio omit_min omit_max', rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    target = parser.parse_args().out
    target.mkdir(parents=True, exist_ok=True)
    run(target)
