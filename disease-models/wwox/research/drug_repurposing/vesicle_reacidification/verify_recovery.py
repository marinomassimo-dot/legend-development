"""Cross-check RA27, RA29 and RA31 using committed summary tables. No data downloads."""
from pathlib import Path
from statistics import geometric_mean, mean
from itertools import permutations, product
import csv
from math import isclose, exp

BASE = Path(__file__).resolve().parent


def read(name, *keys):
    with (BASE / (name + '.tsv')).open() as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    data = {tuple(r[k] for k in keys): r for r in rows}
    assert len(rows) == len(data), (name, 'duplicate key')
    return data


def close(actual, expected):
    assert isclose(actual, float(expected), abs_tol=0.00000051), (actual, expected)


def matching():
    # Every partial assignment of equal-size sets extends to at least one full bijection.
    # Restrict the 120 full bijections to admissible edges and deduplicate them.
    mapping = read('mapping', 'mode', 'route', 'assay')
    peaks = read('peak_areas', 'mode', 'ion', 'peak', 'assay')
    bounds = read('joint_bounds', 'background', 'mode', 'proxy', 'max_ratio')
    minima = read('joint_caliper', 'background', 'mode', 'proxy', 'target_pairs')
    settings = ('area', 'mass2', 'mass10', 'width6', 'width15', 'TIC')
    pols = ('neg', 'pos')
    support = {}
    for bg in ('LacZ', 'AB42'):
        groups = []
        for label in ('RNAi Control', 'Wwox RNAi'):
            arms = [sorted(a for (p, r, a), v in mapping.items() if p == pol and r == 'assay'
                           and v['assigned_intervention'] == label and v['background'] == bg)
                    for pol in pols]
            assert arms[0] == arms[1] and len(arms[0]) == 5
            groups.append(arms[0])
        ctrl, kd = groups
        assert set(ctrl).isdisjoint(kd)
        for setting in settings:
            def signal(p, ion, sample):
                d = peaks[p, ion + '_1', '1', sample]
                if setting == 'TIC':
                    return float(d['area']) / float(d['TIC'])
                return float(d[setting])

            def difference(p, ref, a, b):
                ratio = signal(p, 'ATP', a) / signal(p, 'ATP', b)
                if ref == 'ratio':
                    ratio *= signal(p, 'ADP', b) / signal(p, 'ADP', a)
                return max(ratio, 1 / ratio)

            for proxy in ('ATP', 'ratio', 'both'):
                refs = ('ATP', 'ratio') if proxy == 'both' else (proxy,)
                cost = {(a, b): max(difference(p, r, a, b) for p, r in product(pols, refs))
                        for a, b in product(ctrl, kd)}
                full = [tuple(zip(ctrl, perm)) for perm in permutations(kd)]
                levels = [sorted(cost[k] for k in assignment) for assignment in full]
                for n, val in enumerate(map(min, zip(*levels)), start=1):
                    close(val, minima.pop((bg, setting, proxy, str(n)))['smallest_required_ratio'])
                for cut in ('1.05', '1.1', '1.2'):
                    bound = bounds.pop((bg, setting, proxy, cut))
                    keep = {edge for edge, dist in cost.items() if dist <= float(cut)}
                    if bg == 'LacZ' and proxy == 'both':
                        support[setting, cut] = keep
                    matches = {frozenset(assignment) & keep for assignment in full}
                    largest = max(map(len, matches))
                    solutions = [s for s in matches if s and len(s) == largest]
                    assert [int(bound[k]) for k in ('edges', 'max_pairs', 'matchings')] == [
                        len(keep), largest, len(solutions)]
                    for pol in pols:
                        estimates = [geometric_mean(signal(pol, 'GSH', b) / signal(pol, 'GSH', a)
                                                     for a, b in m) for m in solutions]
                        for test in (min, max):
                            obs = bound[pol + '_' + test.__name__]
                            if estimates:
                                close(test(estimates), obs)
                            else:
                                assert obs == 'NA'
    assert not minima and not bounds
    for cut in ('1.05', '1.1', '1.2'):
        all_sets = [support[s, cut] for s in settings]
        print('Joint', cut, 'edges by setting', [len(s) for s in all_sets],
              'intersection', sorted(set.intersection(*all_sets)), 'union', len(set.union(*all_sets)))
    print('RA27 verified 180 thresholds and 108 matching summaries')


def human():
    samples = read('human_verified', 'run')
    counts = read('geometry_units', 'mask', 'estimator', 'run')
    estimates = read('geometry_estimates', 'mask', 'estimator')
    assert (len(samples), len(counts), len(estimates)) == (6, 36, 6)
    for key, summary in estimates.items():
        by_group = {'cwt': [], 'cko': []}
        for (run,), meta in samples.items():
            r = counts.pop(key + (run,))
            inc, skip = float(r['C']), float(r['skip'])
            frac = inc / (inc + skip)
            close(frac, r['frac'])
            by_group[meta['sample'][:3]].append(frac)
        wt, ko = by_group['cwt'], by_group['cko']
        assert len(wt) == 2 and len(ko) == 4
        close(mean(wt), summary['avgWT'])
        close(mean(ko), summary['avgKO'])
        close(100 * (mean(ko) - mean(wt)), summary['delta_pp'])
        omit = [100 * ((sum(ko) - k) / 3 - mean(wt)) for k in ko]
        omit += [100 * (mean(ko) - w) for w in wt]
        close(min(omit), summary['omit_low'])
        close(max(omit), summary['omit_high'])
    assert not counts
    print('RA31 verified 36 fractions, 6 contrasts and their omission ranges')


def stages():
    traces = read('illustration_stages', 'case', 'time')
    assert len(traces) == 60
    times = {key[1] for key in traces}
    assert len(times) == 10
    for t in times:
        rows = [r for (case, u), r in traces.items() if u == t]
        indices = {(float(r['coat_rate']), float(r['pump_rate']), float(r['load_rate'])): r
                   for r in rows}
        assert set(indices) == set(permutations((1, 0.2, 0.5)))
        assert len({float(r['loaded']) for r in rows}) == 1
        for (a, b, c), r in indices.items():
            close(1 - exp(-a * float(t)), r['uncoated'])
            close(float(indices[b, a, c]['early_gradient']), r['early_gradient'])
    print('RA29 verified 60 rows, six permutations per time')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    matching()
    human()
    stages()
