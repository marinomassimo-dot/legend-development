"""Descriptive replay of Bian et al., Fig 7 source data 1. See G2_plan.md.
Run with Python 3.10+ and openpyxl, passing the workbook, output directory and Figure 7 supplement 3 workbook.
All thresholds are first observed grid crossings. Sheet labels are local IDs.
"""
import csv
import hashlib
from pathlib import Path
import statistics
import sys
import openpyxl

path, out, supplement = map(Path, sys.argv[1:])
assert hashlib.sha256(path.read_bytes()).hexdigest() == '124a3ea1e9f076d44b0b12fdd86d70c72daeeebd125f5a119549239e97acae98'
book = openpyxl.load_workbook(path, read_only=True, data_only=True)
grid = list(range(0, 501, 25))
out.mkdir(exist_ok=True, parents=True)


def save(name, fields, data):
    with (out / (name + '.tsv')).open('w', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(fields.split())
        for row in data:
            assert len(row) == len(fields.split())
            writer.writerow(['NA' if v is None else round(v, 6) if isinstance(v, float) else v for v in row])


cells = []
for sheet, starts, n in [('F', (1, 18, 35), 16), ('G', (1, 36, 71), 35)]:
    rows = list(book[sheet].values)
    assert [r[0] for r in rows[2:]] == grid
    assert [rows[0][j].split()[0].lower() for j in starts] == ['control', 'creatine', 'wash']
    for i in range(n):
        assert all(rows[1][j+i] == f'cell {i+1:02}' for j in starts)
        phases = [[r[j+i] for r in rows[2:]] for j in starts]
        assert all(v is not None and v == int(v) and v >= 0 for p in phases for v in p)
        cells.append(phases)
    assert all(sum(x is not None for x in r) == 1+3*n for r in rows[2:])

assert [sum(sum(p) for p in group) for group in zip(*cells)] == [9102, 8468, 9211]
assert [sum(p[12] for p in group) for group in zip(*cells)] == [582, 532, 578]


def start(p, n=1, span=1):
    return next((i for i in range(len(p)+1-span) if min(p[i:i+span]) >= n), None)


def counts(triples, n):
    strings = [''.join(str(int(v >= n)) for v in c) for c in triples]
    return [strings.count(f'{i:03b}') for i in range(8)]


def absolute(triples, n):
    return [sum(x >= n for x in phase) for phase in zip(*triples)] + list(map(sum, zip(*triples)))


h = list(book['H-rheobase'].values)[1:17]
isp = list(book['I-spike number'].values)[1:17]
mismatch = []
for i, cell in enumerate(cells[:16]):
    for t, p in enumerate(cell):
        for label, obs, calc in [('H', h[i][t], grid[start(p)]),
                                 ('I_control_plus50', isp[i][t], p[start(cell[0])+2]),
                                 ('I_phase_plus50', isp[i][t], p[start(p)+2])]:
            if obs != calc:
                mismatch.append([label, i+1, t, obs, calc])
assert hashlib.sha256(supplement.read_bytes()).hexdigest() == 'c320af950423c690e17b034535fb2b955cab15ab7c90d2733285798f76b693ee'
wb3 = openpyxl.load_workbook(supplement, read_only=True, data_only=True)
for sh in ['C-Rheobase (pA)', 'D-Spike number']:
    source = list(wb3[sh].values)[1:36]
    for i, cell in enumerate(cells[16:]):
        for t, p in enumerate(cell):
            calc = grid[start(p)] if sh.startswith('C') else p[start(cell[0])+2]
            if source[i][t] != calc:
                mismatch.append([sh[0]+'_supp3', 17+i, t, source[i][t], calc])
save('checks', 'endpoint index_F_then_G phase reported derived', mismatch)
# Flank-specific differences can be time drift. Repeat without any firing at zero input.
omit = {r for k, r, *_ in mismatch if k != 'I_phase_plus50'}

data, anchors, joint, recentre, demand = [], [], [], [], []
for n in (1, 2):
    # A fall from above to below the criterion. Smaller changes in counts are allowed.
    stable = [c for c in cells if all(not any(a >= n > b for a, b in zip(p, p[1:])) for p in c)]
    for tag, pool in [('all', cells), ('no_recross', stable),
                      ('omit_conflicts', [c for i, c in enumerate(cells) if i+1 not in omit]),
                      ('no_zero', [c for c in cells if all(p[0] == 0 for p in c)])]:
        for j, current in enumerate(grid):
            tr = [[p[j] for p in c] for c in pool]
            data.append([tag, n, current, len(pool), *absolute(tr, n), *counts(tr, n)])
        for span in (1, 2):
            crossings = [[start(p, n, span) for p in c] for c in pool]
            for ref in ('C', 'W', 'both'):
                paired = [(c, ix) for c, ix in zip(pool, crossings) if None not in ix]
                vals = []
                for c, ix in paired:
                    j = {'C': ix[0], 'W': ix[2], 'both': max(ix[0], ix[2])}[ref]
                    if ref == 'both' and min(min(p[j:j+span]) for p in (c[0], c[2])) < n:
                        continue
                    vals.append((ix[1]-j, min(c[1][j:j+span]) < n))
                delta = [25*x for x, _ in vals]
                anchors.append([tag, n, span, ref, len(pool), len(vals),
                                sum(d > 0 for d in delta), delta.count(0), sum(d < 0 for d in delta),
                                statistics.median(delta), sum(b for _, b in vals)])
        for label, indices in [('loss', [i for i, c in enumerate(pool) if c[0][6] >= n > c[1][6]]),
                               ('loss_return', [i for i, c in enumerate(pool)
                                                if min(c[0][6], c[2][6]) >= n > c[1][6]])]:
            if indices:
                hi = [[p[12] for p in pool[i]] for i in indices]
                joint.append([tag, n, label, len(indices), *absolute(hi, n),
                              sum(b >= a for a, b, _ in hi)])
        sub = [c for c in pool if all(start(p, n) is not None and start(p, n)+2 < len(p) for p in c)]
        for label in ('C', 'W', 'each'):
            idx = [[start({'C': c[0], 'W': c[2], 'each': p}[label], n)+2 for p in c] for c in sub]
            tr = [[p[j] for p, j in zip(c, ix)] for c, ix in zip(sub, idx)]
            recentre.append([tag, n, label, len(sub), *[statistics.mean(grid[i] for i in a) for a in zip(*idx)],
                             *absolute(tr, n), sum(b < a for a, b, _ in tr), sum(b > a for a, b, _ in tr)])
for j in [6, 12, 20, None]:
    c, e, w = [sum(sum(p) if j is None else p[j] for p in phase) for phase in zip(*cells)]
    for label, baseline in [('control', c), ('mean_flanks', (c+w)/2)]:
        demand.append(['grid_sum' if j is None else grid[j], label, baseline, e,
                       *[f*(1-e/baseline) for f in [0, .25, .50, .75, 1]]])
header = 'set min_n'
a = 'active_C active_Cr active_W sum_C sum_Cr sum_W'
save('grid', header+' pA cells '+a+' '+' '.join(f'n{i:03b}' for i in range(8)), data)
save('anchors', header+' span ref N valid higher same lower median_delta_pA missed', anchors)
save('joint', header+' at150 cells '+a+' not_lower_300', joint)
save('recenter', header+' ref cells pA_C pA_Cr pA_W '+a+' lower higher', recentre)
save('demand', 'pA ref baseline observed f0 f25 f50 f75 f100', demand)
