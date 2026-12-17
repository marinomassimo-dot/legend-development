"""Recompute the bounded ARC / EGR1 query on GSE110256. Python 3 + NumPy."""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path

import numpy as np


TARGETS = ('ARC', 'EGR1', 'NPTX2')
PANELS = {
    'glycolysis': 'ALDOA ENO1 HK2 LDHA PDK1 PFKP PGK1 PKM SLC2A1',
    'respiration': 'NDUFS1 NDUFS2 NDUFV1 SDHA SDHB UQCRC1 UQCRC2 COX4I1 COX5A ATP5A1 ATP5B',
    'synapse': 'CPLX1 DLG4 GRIA1 GRIA2 RAB3A SNAP25 STX1A SYN1 SYN2 SYP SYT1 VAMP2',
    'other_IEG': 'DUSP1 EGR2 EGR3 FOS FOSB HOMER1 JUNB NPAS4 NR4A1',
    'ISR': 'ASNS ATF3 ATF4 CHAC1 DDIT3 PPP1R15A SLC7A11 TRIB3',
    'heat': 'DNAJB1 HSP90AA1 HSP90B1 HSPA1A HSPA1B HSPA5 HSPH1',
}
COUNTS = '60d26a3b35562c412a91c36edbc5e03bee767789859de963e99ef7283c5e07ba'
MATRIX = '55c6585bed639a1aa5ccb0324d0be8e8a3a597c31226237eef474a057b032699'


def data(path, sha):
    if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
        raise ValueError(f'Unexpected GSE110256 input at {path}')
    with gzip.open(path, 'rt') as f:
        yield from csv.reader(f, delimiter='\t')


def load(folder):
    meta = {r[0]: r[1:] for r in data(folder / 'GSE110256_series_matrix.txt.gz', MATRIX)
            if r and r[0] in ('!Sample_title', '!Sample_geo_accession', '!Sample_description')}
    labels = dict(zip(meta['!Sample_description'], zip(meta['!Sample_title'],
                      meta['!Sample_geo_accession'], strict=True), strict=True))
    it = data(folder / 'GSE110256_combined.count.txt.gz', COUNTS)
    ids = next(it)[8:]
    if len(set(ids)) != 227 or len(ids) != 227 or set(ids) != set(labels):
        raise ValueError('Non-unique or unmatched library IDs')
    names = [labels[i][0].rsplit('[', 1)[0].strip() for i in ids]
    vehicle = np.array([j for j, n in enumerate(names) if n.startswith('Vehicle-')])
    if len(vehicle) != 9 or len(set(names)) != 227:
        raise ValueError('Unexpected vehicle or compound set')
    genes, rows = [], []
    for r in it:
        genes.append(r[3].upper())
        rows.append(np.array(r[8:], float))
    x = np.stack(rows)
    common = x[(x > 0).all(axis=1)]
    ratio = np.median(common / np.exp(np.mean(np.log(common), axis=1))[:, None], axis=0)
    totals = x.sum(axis=0)
    den = ratio / np.median(ratio) * np.median(totals)
    keep = list(TARGETS) + ' '.join(PANELS.values()).split()
    if any(genes.count(g) != 1 for g in keep) or len(set(keep)) != len(keep):
        raise ValueError('Ambiguous, missing or overlapping markers')
    small = x[[genes.index(g) for g in keep]]
    cpm = small * 1e6 / totals
    if np.min(np.median(cpm[:, vehicle], axis=1)) < 1:
        raise ValueError('Low vehicle expression')
    # Post-screen target context. Keep sparse counts, outside the marker filter.
    probes = []
    for g in 'AGT ACE ACE2 AGTR1A AGTR1B AGTR2 REN1 BDKRB2 CES1A CES1B CES1C CES1D CES1E CES1F CES1G CES1H'.split():
        if genes.count(g) != 1:
            raise ValueError(g)
        raw = x[genes.index(g)]
        values = raw * 1e6 / totals
        a, b = names.index('Ramipril'), names.index('Enalapril')
        probes.append(dict(gene=g, detected_controls=int(sum(raw[vehicle]>0)),
                           control_median_CPM=np.median(values[vehicle]),
                           control_min_CPM=min(values[vehicle]), control_max_CPM=max(values[vehicle]),
                           ramipril_CPM=values[a], enalapril_CPM=values[b]))
    return (ids, names, [labels[i][1] for i in ids], vehicle, keep,
            np.log2(1 + cpm), np.log2(1 + small * 1e6 / den), probes)


def summarize(genes, y, ref, estimator='median'):
    if estimator == 'median':
        baseline = np.median(ref, axis=1)
    elif estimator == 'trim_one':
        baseline = np.sort(ref, axis=1)[:, 1:-1].mean(axis=1)
    elif estimator == 'mean':
        baseline = ref.mean(axis=1)
    else:
        raise ValueError(estimator)
    diff = dict(zip(genes, y - baseline, strict=True))
    effects = {k: diff[k] for k in TARGETS}
    effects.update({k: np.mean([diff[g] for g in gs.split()]) for k, gs in PANELS.items()})
    return effects


def checks(e, rise=.25, tolerance=.15, ceiling=.50):
    low = min(e['ARC'], e['EGR1'])
    return {
        'rise': low >= rise,
        'NPTX2_floor': e['NPTX2'] >= -tolerance,
        'energy': min(e['glycolysis'], e['respiration']) >= -tolerance,
        'synapse': e['synapse'] >= -tolerance,
        'other_IEG_floor': e['other_IEG'] >= -.25,
        'other_IEG_ceiling': e['other_IEG'] <= ceiling,
        'stress': max(e['ISR'], e['heat']) <= .25,
        'NPTX2_ceiling': e['NPTX2'] <= tolerance,
        'selectivity': low - e['other_IEG'] >= .15,
    }


def stages(e, **kwargs):
    test = checks(e, **kwargs)
    direction = test['rise'] and test['NPTX2_floor']
    floors = direction and test['energy'] and test['synapse'] and test['other_IEG_floor']
    guarded = floors and test['other_IEG_ceiling'] and test['stress']
    return [test['rise'], direction, floors, guarded, guarded and test['NPTX2_ceiling'] and test['selectivity']]


def write(folder, name, rows):
    with (folder / (name + '.tsv')).open('w', encoding='utf8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t', lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k: round(float(v), 6) if isinstance(v, (float, np.floating))
                        else v for k, v in row.items()})


def reference_audit(views, band=.15):
    """Can any constant drug value fit the full band across control omissions?"""
    omitted = [v for k, v in views.items() if k.startswith('omit_')]
    lo, hi = min(v['NPTX2'] for v in omitted), max(v['NPTX2'] for v in omitted)
    strict = all(stages(v, tolerance=band)[4] for v in views.values())
    one_sided = all(stages(v, tolerance=band)[3] and checks(v)['selectivity'] for v in views.values())
    return dict(omit_NPTX2_low=lo, omit_NPTX2_high=hi, span=hi-lo,
                feasible_band=int(hi-lo <= 2*band), stable_strict=int(strict),
                stable_floor_selective=int(one_sided))


def run(folder, out):
    ids, names, gsms, vehicle, genes, y, alternative, probes = load(folder)
    drugs, controls, sensitivity, contrasts = [], [], [], []
    stage_names = ['rise', 'direction', 'floors', 'guarded', 'selective']
    primary, audits = [], []
    with Path(__file__).with_name('exposures.tsv').open(encoding='utf8') as stream:
        exposures = list(csv.DictReader(stream, delimiter='\t'))
    doses = {(r['gsm'], r['compound']): float(r['nominal_uM']) for r in exposures}
    if len(exposures) != 218 or len(doses) != 218 or not all(0 < x < float('inf') for x in doses.values()):
        raise ValueError('Check nominal concentrations')
    for i, name in enumerate(names):
        ref = [j for j in vehicle if j != i]
        block = [j for j in ref if ids[j].split('.')[1] == ids[i].split('.')[1]]
        views = {'CPM': summarize(genes, y[:, i], y[:, ref]),
                 'ratio': summarize(genes, alternative[:, i], alternative[:, ref])}
        for j in ref:
            views['omit_' + gsms[j]] = summarize(genes, y[:, i], y[:, [k for k in ref if k != j]])
        if block:
            views['ID_block'] = summarize(genes, y[:, i], y[:, block])
        for method, effect in views.items():
            contrasts.append(dict(compound=name, gsm=gsms[i], method=method, **effect))
        # Post hoc negative check for shifts shared by similarly labelled active libraries.
        others = [j for j in range(len(names)) if j != i and j not in vehicle
                  and ids[j].split('.')[1] == ids[i].split('.')[1]]
        if others:
            contrasts.append(dict(compound=name, gsm=gsms[i], method='other_actives_ID',
                                  **summarize(genes, y[:, i], y[:, others])))
        base = views['CPM']
        if i not in vehicle:
            primary.append(base)
            # Post hoc sensitivity. The primary stability check used a median.
            audit = reference_audit({k: v for k, v in views.items() if k != 'ID_block'})
            audits.append(dict(compound=name, estimator='median', **audit))
            for est in ('mean', 'trim_one'):
                shifted = {'CPM': summarize(genes, y[:, i], y[:, ref], est),
                           'ratio': summarize(genes, alternative[:, i], alternative[:, ref], est)}
                for j in ref:
                    shifted['omit_' + gsms[j]] = summarize(genes, y[:, i], y[:, [k for k in ref if k != j]], est)
                audits.append(dict(compound=name, estimator=est, **reference_audit(shifted)))
        tests = checks(base)
        row = dict(compound=name, gsm=gsms[i], library=ids[i], **base,
                   excess=min(base['ARC'], base['EGR1']) - base['other_IEG'],
                   **dict(zip(stage_names, map(int, stages(base)))),
                   ratio_guarded=int(stages(views['ratio'])[3]),
                   omit_guarded=sum(int(stages(v)[3]) for k, v in views.items() if k.startswith('omit')),
                   robust_selective=int(all(stages(v)[4] for k, v in views.items() if k != 'ID_block')),
                   block_n=len(block), block_guarded=int(stages(views['ID_block'])[3]) if block else 'NA',
                   flags=','.join(k for k, v in tests.items() if not v) or 'none',
                   nptx2_high=int(base['NPTX2'] > .5),
                   ratio_selective=int(stages(views['ratio'])[4]),
                   omit_selective=sum(int(stages(v)[4]) for k, v in views.items() if k.startswith('omit')),
                   block_selective=int(stages(views['ID_block'])[4]) if block else 'NA',
                   other_actives_ID_n=len(others),
                   robust_floor_selective=audit['stable_floor_selective'] if i not in vehicle else 'NA',
                   nominal_uM=doses.pop((gsms[i], name)) if i not in vehicle else 'NA')
        (controls if i in vehicle else drugs).append(row)
    for rise in (.15, .25, .50):
        for tolerance in (.10, .15, .25):
            for ceiling in (.25, .50, .75):
                vals = [stages(e, rise=rise, tolerance=tolerance, ceiling=ceiling) for e in primary]
                sensitivity.append(dict(min_rise=rise, tolerance=tolerance, max_other_IEG=ceiling,
                                        **dict(zip(stage_names, np.sum(vals, axis=0)))))
    out.mkdir(exist_ok=True, parents=True)
    for n, rows in [('profiles', drugs), ('vehicles', controls), ('sensitivity', sensitivity),
                    ('contrasts', contrasts), ('probes', probes), ('reference_audit', audits)]:
        write(out, n, sorted(rows, key=lambda x: x.get('compound', '').lower()))
    for n, rows in [('drugs', drugs), ('vehicles', controls)]:
        print(n, len(rows), {k: sum(row[k] for row in rows) for k in stage_names + ['robust_selective']})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input_folder', type=Path)
    parser.add_argument('output_folder', type=Path)
    args = parser.parse_args()
    run(args.input_folder, args.output_folder)
