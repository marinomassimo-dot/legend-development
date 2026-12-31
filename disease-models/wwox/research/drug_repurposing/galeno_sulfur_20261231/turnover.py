"""Equivalent accounting only. Python 3, input ggc_reserve/thiols.tsv and output tsv.
Not a kinetic, activity or exposure model. See G3_plan.md for assumptions.
"""
import csv
from fractions import Fraction as Q
import sys


def charge(pool, n, r, h, k):
    # k gamma-GC and (2-k) GSH thiols oxidized per peroxide.
    # A returned thiol costs h GSH thiols plus (1-h) other reducing equivalents.
    # No regeneration between final peroxide disposal and first accounting endpoint.
    assert n >= 1 and k in (1, 2) and 0 <= r <= 1 and 0 <= h <= 1
    used = sum(pool*r**i for i in range(n))
    regenerated = used-pool
    final_use = pool*r**(n-1)
    perox = used/k
    directly = (2-k)*perox
    indirect = h*regenerated
    other = (1-h)*regenerated
    avoided = 2*perox - directly - indirect
    # Second endpoint. Restore all stock, including the final round,
    # by the same routes. The bookkeeping charges h to GSH again.
    reset = 2*perox - directly - h*used
    assert avoided == pool + other
    assert reset == used*(1-h)
    assert directly + indirect + other + pool == 2*perox
    assert reset >= 0 and avoided >= reset
    return used, final_use/k, perox, directly, indirect, other, avoided, reset


def table(rows):
    for row in rows:
        a, b = Q(row['reduced_GC_nmol_mg']), Q(row['GSH_nmol_mg'])
        for k in (2, 1):
            for n in (1, 2, 4, 16):
                for r in map(Q, ['0','0.5','0.9','1']):
                    for h in map(Q, ['0','0.5','1']):
                        data = charge(a, n, r, h, k)
                        perox, avoid, reset = data[2], data[-2], data[-1]
                        yield [row['group'], k, n, r, h, a, b, *data,
                               100*avoid/(2*perox), 100*reset/(2*perox),
                               100*avoid/b, 100*reset/b]


assert charge(Q('0.26'), 16, Q(1), Q(1), 2)[-2:] == (Q('0.26'), 0)
assert charge(Q('0.26'), 16, Q(0), Q(1), 2)[1] == 0
assert charge(Q('0.26'), 4, Q(1), Q(0), 2)[-1] == Q('1.04')
with open(sys.argv[1]) as f, open(sys.argv[2], 'w', newline='') as g:
    w = csv.writer(g, delimiter='\t', lineterminator='\n')
    w.writerow('group thiols_GC rounds return_fraction via_GSH start_GC start_GSH GC_uses final_peroxide total_peroxide direct_GSH relay_GSH other_thiols avoided_GSH avoided_after_reset pct_of_same_work pct_same_work_reset pct_start_GSH pct_start_GSH_reset'.split())
    for row in table(csv.DictReader(f, delimiter='\t')):
        w.writerow([round(float(x), 8) if isinstance(x, Q) else x for x in row])
