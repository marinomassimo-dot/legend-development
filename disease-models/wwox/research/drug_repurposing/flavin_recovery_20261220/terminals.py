"""Reconcile Kokotos et al. Figure 2 and separate ATP reporter preservation from rebound.

Supply a directory containing the two original files from Zenodo 11122117.
The recording is the unit. Omission ranges are sensitivity checks, not intervals.
"""
import csv
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import mean, median
import sys


def load(root, name, digest):
    source = root / name
    if sha256(source.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Unexpected file version: {name}')
    with source.open(newline='') as stream:
        return list(csv.DictReader(stream))


def derive(root):
    traces, points = defaultdict(dict), defaultdict(dict)
    for target, name, digest in [
        (traces, 'Fig.2A.csv', '88d17e282f93e3a01828d074a1771545e82d874d9f894a431a5476d7b9dcc072'),
        (points, 'Fig.2B, C, D.csv', '0f7b1f217e6803c9fcc307ee41f7a94447c4d8950933c31187c7d8500f7876f9'),
    ]:
        for row in load(root, name, digest):
            unit, group, time = map(row.get, ('individual_cell', 'treatment', 'timePoint'))
            assert unit.startswith(group + '_')
            if target is traces:
                time = int(time)
            assert time not in target[unit]
            target[unit][time] = float(row['dependentVariable'])
    assert len(traces) == 39 and traces.keys() == points.keys()
    groups = defaultdict(list)
    for unit, values in traces.items():
        assert sorted(values) == list(range(1, 136))
        def avg(start, stop):
            return mean(values[i] for i in range(start, stop+1))
        assert abs(avg(1, 10) - 1) < 1e-8
        end, late = avg(72, 76), avg(123, 127)
        assert abs(end - points[unit]['Post-stim']) < 1e-8
        assert abs(late - points[unit]['Recovery']) < 1e-8
        obs = dict(rest_ratio=points[unit]['Baseline'], end=100*end, late=100*late,
                   gain=100*(late-end), mean_gain=100*(avg(77, 126)-end),
                   first_half=100*(avg(77, 101)-end), second_half=100*(avg(102, 126)-end))
        for start in range(77, 127, 5):
            obs['gain_at_'+str(start)] = 100*(avg(start, start+4)-end)
        group = unit.split('_')[0]
        label = 'TZ' if group.endswith('TZ') else 'PGK1' if group.startswith('PGK1') else 'control'
        groups[label].append(obs)
    assert {k:len(v) for k,v in groups.items()} == dict(control=12, TZ=17, PGK1=10)
    return groups


def overlap(a, b, var):
    lo = max(min(o[var] for o in group) for group in (a, b))
    hi = min(max(o[var] for o in group) for group in (a, b))
    return [[o for o in group if lo <= o[var] <= hi] for group in (a, b)]


def report(groups):
    print('arm','subset','n_ref','n_arm','measure','ref','arm_value','difference',
          'median_difference','omit_min','omit_max',sep='\t')
    for drug in ('TZ','PGK1'):
        a, b = groups['control'], groups[drug]
        for sample, (ra, rb) in [('all', (a,b)), ('rest_overlap',overlap(a,b,'rest_ratio')),
                                 ('end_overlap',overlap(a,b,'end'))]:
            for key in list(a[0]) if sample == 'all' else list(a[0])[:5]:
                x = [r[key] for r in ra]
                y = [r[key] for r in rb]
                omissions = [mean(y[:j]+y[j+1:])-mean(x[:i]+x[i+1:])
                             for j in range(len(y)) for i in range(len(x))]
                vals = [mean(x), mean(y), mean(y)-mean(x), median(y)-median(x),
                        min(omissions), max(omissions)]
                print(drug,sample,len(x),len(y),key,*(f'{v:.4f}' for v in vals),sep='\t')


if __name__ == '__main__':
    report(derive(Path(sys.argv[1])))
