"""Descriptive Gene Compass GPD2 extension. See gpd2_pharmacology.md for inputs."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from handling import wwox

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'gene_compass_screen_20261215'))
import inverse
import compass_v2 as gc
from masked_v2 import cortical_shifts

PLAN = json.loads((HERE / 'gpd2_plan.json').read_text())
gc.check(PLAN)
RULE = PLAN['programs']['gpd2']
MAS = RULE['background']
PANELS = {k: v.split() for k, v in inverse.screen.PANELS.items()}
PICKS = {'Levothyroxine·Na', 'Liothyronine·Na', 'Clofibrate', 'Fenofibrate',
         'Ciprofibrate', 'Bezafibrate', 'Gemfibrozil'}
GENES = sorted(set(sum(PANELS.values(), []) + PLAN['watch'] + PLAN['preserve'] +
                   RULE['support'] + MAS + ['GPD2', 'ARC', 'EGR1']))


def decide(effects, minimum=.25, margin=.15):
    info = inverse.evaluate(effects, 'gpd2', (['GPD2'], ['GPD1', 'SDHA']),
                            PLAN['preserve'], PANELS)
    gap = effects['GPD2'] - np.mean([effects[g] for g in MAS])
    criteria = dict(core=effects['GPD2'] >= minimum, margin=gap >= margin,
                    partners=info['support_min'] >= -.15)
    for k in ('compensation', 'physiology', 'activity', 'stress'):
        criteria[k] = k not in info['fail'].split(',')
    return gap, criteria


def controls(mat, ref, ko, idx, expr, med, vehicle):
    valid = set(idx) - set(GENES) - set(inverse.gc.directions('ctx')) - {'NA', ''}
    eligible = sorted(g for g in valid if med[idx[g]] >= 1)
    center = np.median(expr[:, vehicle], axis=1)
    mad = np.median(abs(expr[:, vehicle] - center[:, None]), axis=1)
    def distance(g):
        i, target = idx[g], idx['GPD2']
        return ((center[i] - center[target]) / .5)**2 + ((mad[i] - mad[target]) / .1)**2

    def baseline(g):
        levels = np.log2(1 + mat[g])
        return np.array([levels[ref].mean(), levels[ko].mean() - levels[ref].mean()])
    target = baseline('GPD2')
    assert abs(target[1] + .759) < .002, target
    return {'vehicle': sorted(eligible, key=distance)[:100],
            'cortex': [g for g in eligible if g in mat and
                       np.all(abs(baseline(g) - target) <= [.50, .15])]}


def write(file, rows):
    with file.open('w') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def run(folder, files, work):
    ids, names, samples, doses, vehicle, genes, idx, cpm, y, alt = inverse.matrix(folder)
    exp = [i for i in range(len(ids)) if i not in vehicle]
    assert len(exp) == 218 and len(vehicle) == 9 and PICKS <= set(names)
    ref = np.median(cpm[:, vehicle], axis=1)
    used = [g for g in GENES if g in idx]
    assert set(GENES) - set(used) <= set(PLAN['watch'])
    print('Below 1 median CPM', [g for g in used if ref[idx[g]] < 1])
    gi = [idx[g] for g in used]
    assert all(ref[idx[g]] >= 1 for g in MAS + ['GPD2', 'GPD1', 'SDHA'])
    _, _, mat, (a, b), _ = next(x for x in wwox(files, None) if x[0] == 'cortex')
    matches = controls(mat, a, b, idx, y, ref, vehicle)
    delta = (y - np.median(y[:, vehicle], axis=1)[:, None])[:, exp]
    work.mkdir(parents=True, exist_ok=True)
    by_gene, medians, active, pseudo, blocks, audit = cortical_shifts(folder)
    positions = {gsm: j for j, gsm in enumerate(active)}
    detail, keys, sensitivities = [], [], []
    for i in exp + list(vehicle):
        views, block = inverse.views(i, y[gi], alt[gi], vehicle, ids)
        tests = {k: decide(dict(zip(used, v))) for k, v in views.items()}
        effects = dict(zip(used, views['primary']))
        gap, gates = tests['primary']
        keys = list(gates)
        omissions = [k for k in views if k.startswith('omit_')]
        assert len(omissions) == (8 if i in vehicle else 9)
        def joint(k):
            return int(all(tests[k][1].values()))
        row = dict(name=names[i], category='vehicle' if i in vehicle else 'exposure',
                   GPD2=effects['GPD2'], excess=gap, GPD1=effects['GPD1'], SDHA=effects['SDHA'],
                   failed=','.join(k for k in gates if not gates[k]) or 'none',
                   omit_core=sum(tests[k][1]['core'] for k in omissions),
                   omit_joint=sum(joint(k) for k in omissions),
                   ratio=joint('ratio'), prefix_n=block,
                   prefix=joint('block') if block else 'NA', **{k:int(v) for k, v in gates.items()})
        for minimum, margin in ((.15, .10), (.35, .20)):
            row['alternate_' + str(minimum)] = int(all(decide(effects, minimum, margin)[1].values()))
        for k, (viewgap, checks) in tests.items():
            value = dict(zip(used, views[k]))
            sensitivities.append(dict(name=names[i], category=row['category'], ref=k,
                                      shift=value['GPD2'], gpd1=value['GPD1'],
                                      arc=value['ARC'], egr1=value['EGR1'], margin=viewgap,
                                      passed=joint(k), core=checks['core']))
        if i not in vehicle:
            # Separate research extension. Recompute the native cortical input independently.
            j = positions[samples[i]]
            np.testing.assert_allclose([by_gene[g][j] for g in used], views['primary'], atol=1e-10)
            meta = [samples[i], samples[i], names[i], 'GSE110256', 'DIV21',
                    f'{doses[samples[i], names[i]]:g} uM', '8 h']
            shifts = {g:(by_gene[g][j], 'measured') for g in used if medians[g] >= 1}
            result = gc.evaluate(dict(zip(gc.META, meta)), shifts, PLAN, 'gpd2', {})
            assert result['isoform_status'] == 'unresolved' and result['basis'] == 'measured'
            np.testing.assert_allclose([result['core'], result['margin']], [row['GPD2'], gap], atol=1e-10)
            for key, group in matches.items():
                pool = delta[[idx[g] for g in group]]
                row[key + '_n'] = len(group)
                middle = float(np.median(pool[:, exp.index(i)]))
                row[key + '_median'] = middle
                row[key + '_excess'] = row['GPD2'] - middle
                row[key + '_same'] = int((pool[:, exp.index(i)] >= row['GPD2']).sum())
                row[key + '_any'] = int((pool.max(axis=1) >= row['GPD2']).sum())
        detail.append(row)
    # Summary only. Omitted-vehicle views reuse the same data.
    summaries = []
    for mode in ('primary', 'ratio', 'omit_', 'block'):
        cohort = [r for r in sensitivities if r['category'] == 'exposure' and r['ref'].startswith(mode)]
        high = [r for r in cohort if r['shift'] >= .15]
        summaries.append(dict(view=mode.rstrip('_'), n=len(cohort), above_015=len(high),
                              above_025=sum(int(r['core']) for r in cohort),
                              joint_pass=sum(r['passed'] for r in cohort),
                              max_GPD2=round(max(r['shift'] for r in cohort), 6),
                              high_and_low_GPD1=sum(r['gpd1'] < -.15 for r in high),
                              high_and_low_ARC_EGR1=sum(max(r['arc'],r['egr1']) < -.25 for r in high)))
    write(work / 'gpd2_views.tsv', summaries)
    write(work / 'sensitivity.tsv', sensitivities)
    write(work / 'diagnostic.tsv', detail[:218])
    subsets = []
    for label, group in [('all', set(names[i] for i in exp)),
                         ('thyroid', {n for n in PICKS if 'thy' in n.lower()}),
                         ('fibrates', {n for n in PICKS if 'thy' not in n.lower()})]:
        rows = [r for r in detail[:218] if r['name'] in group]
        d = np.array([r['GPD2'] for r in rows])
        subsets.append(dict(group=label, n=len(rows), gpd2_min=round(min(d), 6),
                            gpd2_median=round(float(np.median(d)), 6), gpd2_max=round(max(d), 6),
                            positive=sum(d > 0), positive_with_gpd1_floor=sum(
                                r['GPD2'] > 0 and r['GPD1'] >= -.15 for r in rows),
                            positive_activity_ok=sum(r['GPD2'] > 0 and r['activity'] for r in rows),
                            best_same_vehicle_n=min(r['vehicle_same'] for r in rows),
                            best_any_vehicle_n=min(r['vehicle_any'] for r in rows),
                            best_same_cortex_n=min(r['cortex_same'] for r in rows),
                            best_any_cortex_n=min(r['cortex_any'] for r in rows)))
    assert [r['n'] for r in subsets] == [218, 2, 5]
    write(work / 'gpd2_mechanisms.tsv', subsets)
    grouped = []
    for kind in ('exposure', 'vehicle'):
        cohort = [r for r in detail if r['category'] == kind]
        table = dict(kind=kind, total=len(cohort))
        for pos, k in enumerate(keys):
            table['through_' + k] = sum(all(r[j] for j in keys[:pos+1]) for r in cohort)
        passed = [r for r in cohort if r['failed'] == 'none']
        table['with_ratio'] = sum(r['ratio'] for r in passed)
        table['with_ratio_and_all_omissions'] = sum(r['ratio'] and r['omit_joint'] ==
                                                    (9 if kind == 'exposure' else 8) for r in passed)
        for k in ('alternate_0.15', 'alternate_0.35'):
            table[k] = sum(r[k] for r in cohort)
        grouped.append(table)
    write(work / 'gpd2_counts.tsv', grouped)
    for r in grouped:
        print(r)
    for r in detail[:218]:
        if r['failed'] == 'none' or r['name'] in PICKS:
            print(r['name'], round(r['GPD2'], 3), round(r['excess'], 3), r['failed'],
                  r['ratio'], r['omit_joint'], r['prefix'], r['vehicle_any'], r['cortex_any'], r['cortex_n'])


if __name__ == '__main__':
    run(*map(Path, sys.argv[1:]))
