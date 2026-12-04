#!/usr/bin/env python3
"""ADV-417: replication check of the ADV-415 missense-versus-null contrasts in independent series.

Class-level counts only (class, numerator, assessed). No per-patient row, no age, no identifier.
Held-three cells are taken from ADV-415 (AGGREGATE_COUNTS_ADV415.md, per-series rows);
independent cells are SCI's hand-entered class tuples from the held full texts and the
retrieved abstracts, listed by the locator table in RESULT_ADV417_SCI_20261204.md.
Pure Python (math only). Run:  python3 -I count_independent_series.py
"""
import math
from itertools import product

# ---- statistics -----------------------------------------------------------------
def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))

def clopper_pearson(k, n, alpha=0.05):
    def bisect(f, lo, hi):
        for _ in range(80):
            mid = (lo + hi) / 2
            if f(mid) > 0:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else bisect(lambda p: -(1 - binom_cdf(k - 1, n, p) - alpha / 2), 0.0, 1.0)
    hi = 1.0 if k == n else bisect(lambda p: binom_cdf(k, n, p) - alpha / 2, 0.0, 1.0)
    return lo, hi

def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h

def newcombe_diff(k1, n1, k2, n2):
    """Newcombe hybrid-score interval for p1 - p2 (Wilson limits)."""
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)

def hyper_pmf(a, n1, b, n2):
    """Distribution of x = successes in group 1 given total successes t = a+b."""
    t = a + b
    out = {}
    for x in range(max(0, t - n2), min(n1, t) + 1):
        out[x] = math.comb(n1, x) * math.comb(n2, t - x) / math.comb(n1 + n2, t)
    return out

def fisher_two_sided(a, n1, b, n2):
    pm = hyper_pmf(a, n1, b, n2)
    p_obs = pm[a]
    return min(1.0, sum(p for p in pm.values() if p <= p_obs + 1e-12))

def stratified_exact(strata):
    """Exact conditional test of a common odds ratio of 1 across strata (M-yes total).
    strata: list of (a, n1, b, n2). Two-sided by probability ordering."""
    dist = {0: 1.0}
    obs = 0
    for a, n1, b, n2 in strata:
        if n1 == 0 or n2 == 0:
            continue
        obs += a
        pm = hyper_pmf(a, n1, b, n2)
        new = {}
        for s, ps in dist.items():
            for x, px in pm.items():
                new[s + x] = new.get(s + x, 0.0) + ps * px
        dist = new
    p_obs = dist[obs]
    return min(1.0, sum(p for p in dist.values() if p <= p_obs + 1e-12))

# ---- counts ---------------------------------------------------------------------
# Held three (ADV-415, per-series rows): (M yes, M assessed, N yes, N assessed)
HELD = {
    "C1 thin CC":        {"OLI": (2, 2, 7, 7), "PIA": (3, 5, 3, 4), "ALB": (0, 4, 4, 4)},
    "C2 drug-resistant": {"OLI": (1, 2, 7, 7), "PIA": (5, 5, 4, 4)},
    "C8 feeding tube":   {"OLI": (2, 2, 6, 7), "PIA": (2, 5, 3, 3)},
}
HELD_POOLED_ALL9 = {  # pooled held-three cells, for the nine-contrast table
    "C1 thin CC": (5, 11, 14, 15), "C2 drug-resistant": (6, 7, 11, 11), "C3 profound delay": (4, 7, 9, 11),
    "C4 not ambulant": (10, 11, 16, 16), "C5 hypotonia": (7, 7, 9, 11), "C6 no speech": (7, 7, 10, 11),
    "C7 eye contact": (5, 7, 10, 11), "C8 feeding tube": (4, 7, 9, 10), "C9 atrophy": (8, 11, 11, 15),
}
DIRECTION = {"C1 thin CC": -1, "C2 drug-resistant": -1, "C3 profound delay": -1, "C4 not ambulant": 0,
             "C5 hypotonia": +1, "C6 no speech": 0, "C7 eye contact": -1, "C8 feeding tube": -1, "C9 atrophy": 0}

# Independent pool, SECONDARY (series with at least 3 own patients, plus case reports of 1 to 2 patients).
# Cell = (M yes, M assessed, N yes, N assessed). Pooled over reports; case reports are one stratum.
# FIRST PASS (SCI, frozen before the blind recount; superseded, kept for the comparison table).
INDEP_FIRST_PASS = {
    "C1 thin CC": (3, 4, 12, 12), "C2 drug-resistant": (4, 4, 12, 12), "C8 feeding tube": (3, 3, 6, 6),
    "C9 atrophy": (2, 3, 13, 13),
}
# FINAL: counts after the blind recount (one sonnet delegate, medium) and reconciliation: the recount
# followed the written rules (an explicit negative counts as assessed); the first pass had missed
# explicit negatives and had put one report with an in-frame allele in class N. Delegate class totals:
# M 7, N 20, X 5, I 2, None 2 (36 own patients). Cell = (M yes, M assessed, N yes, N assessed).
INDEP_SECONDARY = {
    "C1 thin CC": (3, 4, 13, 15), "C2 drug-resistant": (4, 5, 14, 17), "C3 profound delay": (2, 2, 9, 9),
    "C4 not ambulant": (2, 3, 4, 4), "C5 hypotonia": (1, 2, 15, 16), "C6 no speech": (2, 3, 0, 0),
    "C7 eye contact": (1, 2, 7, 7), "C8 feeding tube": (3, 3, 6, 6), "C9 atrophy": (2, 3, 13, 15),
}
# Independent pool, PRIMARY (reports with at least 3 own patients that carry a class): M class has no patient.
INDEP_PRIMARY_M_N = 0

def row(label, k, n):
    lo, hi = clopper_pearson(k, n) if n else (float('nan'), float('nan'))
    return f"{k}/{n}" + (f" ({100*k/n:.0f}% [{100*lo:.0f},{100*hi:.0f}])" if n else "")

def verdict(name, cell):
    mk, mn, nk, nn = cell
    if mn < 3 or nn < 3:
        return "NOT ESTIMABLE (M or N assessed < 3)"
    d, lo, hi = newcombe_diff(mk, mn, nk, nn)
    direction = DIRECTION[name]
    p = fisher_two_sided(mk, mn, nk, nn)
    base = f"diff {d:+.2f} [{lo:+.2f},{hi:+.2f}], Fisher p {p:.3f}"
    if direction == 0:
        return base + " | NO DIRECTION to replicate (held |diff|<0.10)"
    if d == 0:
        return base + " | NOT REPLICATED (difference exactly zero)"
    same = (d > 0) == (direction > 0)
    if not same:
        wholly_opp = (hi < 0) if direction > 0 else (lo > 0)
        return base + (" | NOT REPLICATED (interval wholly on the opposite side)" if wholly_opp else " | NOT REPLICATED (opposite sign)")
    excl0 = lo > 0 or hi < 0
    return base + (" | REPLICATED, strong" if excl0 else " | REPLICATED, direction only (interval includes 0)")

print("=== ADV-417: nine contrasts, held three vs independent pool (secondary), M missense/missense vs N null/null ===")
for name in HELD_POOLED_ALL9:
    h = HELD_POOLED_ALL9[name]
    hd = h[0] / h[1] - h[2] / h[3]
    ind = INDEP_SECONDARY[name]
    print(f"\n{name}: held three M {row('', h[0], h[1])} vs N {row('', h[2], h[3])}, diff {hd:+.2f}, Fisher p {fisher_two_sided(*h):.3f}")
    print(f"   independent (secondary pool) M {row('', ind[0], ind[1])} vs N " + (row('', ind[2], ind[3]) if ind[3] else "not tallied"))
    print("   verdict, secondary pool:", verdict(name, ind))
    print("   verdict, primary pool: NOT ESTIMABLE (M class has 0 patients in reports with >= 3 own patients)")
    if ind[3] == 0:
        continue
    allc = (h[0] + ind[0], h[1] + ind[1], h[2] + ind[2], h[3] + ind[3])
    print(f"   pooled all (held three + independent secondary): M {row('', allc[0], allc[1])} vs N {row('', allc[2], allc[3])}, "
          f"diff {allc[0]/allc[1]-allc[2]/allc[3]:+.2f}, crude Fisher p {fisher_two_sided(*allc):.3f}")

print("\n=== First pass (frozen before recount) against final, cells that changed ===")
for k, v in INDEP_FIRST_PASS.items():
    print(f"{k}: first pass M {v[0]}/{v[1]} N {v[2]}/{v[3]}; final M {INDEP_SECONDARY[k][0]}/{INDEP_SECONDARY[k][1]} N {INDEP_SECONDARY[k][2]}/{INDEP_SECONDARY[k][3]}")

print("\n=== Stratified exact tests (series as strata), contrasts with per-series held rows ===")
for name, held in HELD.items():
    ind = INDEP_SECONDARY[name]
    strata = list(held.values()) + [ind]
    p_all = stratified_exact(strata)
    p_held = stratified_exact(list(held.values()))
    print(f"{name}: stratified exact p, held three only {p_held:.3f}; held three + independent {p_all:.3f}")
    labels = list(held.keys()) + ["INDEP"]
    for i, lab in enumerate(labels):
        rest = [s for j, s in enumerate(strata) if j != i]
        print(f"   leave out {lab}: stratified exact p {stratified_exact(rest):.3f}")
    cr = [sum(s[0] for s in strata), sum(s[1] for s in strata), sum(s[2] for s in strata), sum(s[3] for s in strata)]
    print(f"   crude pooled all: M {cr[0]}/{cr[1]} N {cr[2]}/{cr[3]}, Fisher p {fisher_two_sided(*cr):.3f}; "
          f"without ALB crude: ", end="")
    nc = [x for lab, x in zip(labels, strata) if lab != "ALB"]
    c2 = [sum(s[0] for s in nc), sum(s[1] for s in nc), sum(s[2] for s in nc), sum(s[3] for s in nc)]
    print(f"M {c2[0]}/{c2[1]} N {c2[2]}/{c2[3]}, Fisher p {fisher_two_sided(*c2):.3f}")
