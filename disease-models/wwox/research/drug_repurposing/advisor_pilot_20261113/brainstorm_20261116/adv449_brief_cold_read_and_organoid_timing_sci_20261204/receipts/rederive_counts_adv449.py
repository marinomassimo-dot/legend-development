#!/usr/bin/env python3
"""ADV-449 (b): independent re-derivation of every count printed in the ADV-431 v1.1 brief.

Written from the brief text alone (Sections 4, 6, 8); the author's script and output
were NOT opened before this ran. Usage: python3 -I rederive_counts_adv449.py
"""
import math
import numpy as np
from math import lgamma, erfc, sqrt

# scipy is not installed here: chi-square pdf/cdf, normal cdf and quantiles by quadrature + bisection.
_X = {}
def _grid(nu):
    if nu not in _X:
        x = np.linspace(1e-9, 80.0, 40001)
        pdf = np.exp((nu / 2 - 1) * np.log(x) - x / 2 - (nu / 2) * math.log(2) - lgamma(nu / 2))
        _X[nu] = (x, pdf)
    return _X[nu]
def _simpson(y, x):
    h = x[1] - x[0]
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())
_ZT = np.linspace(-40, 40, 160001)
_PT = np.array([0.5 * erfc(-z / sqrt(2)) for z in _ZT])
def ncdf(z):
    return np.interp(np.asarray(z), _ZT, _PT)
def chi2_cdf_at(q, nu):
    # exact: lower regularized gamma P(nu/2, q/2) by its power series
    a, x = nu / 2, q / 2
    term = 1.0 / a
    tot = term
    for n in range(1, 400):
        term *= x / (a + n)
        tot += term
    return tot * math.exp(-x + a * math.log(x) - lgamma(a))
def chi2_ppf(p, nu):
    lo, hi = 1e-6, 60.0
    for _ in range(40):
        mid = (lo + hi) / 2
        (lo, hi) = (mid, hi) if chi2_cdf_at(mid, nu) < p else (lo, mid)
    return (lo + hi) / 2
def t_cdf(t, nu):
    x, pdf = _grid(nu)
    return _simpson(pdf * ncdf(t * np.sqrt(x / nu)), x)
def t_ppf95(nu):
    lo, hi = 0.0, 20.0
    for _ in range(36):
        mid = (lo + hi) / 2
        (lo, hi) = (mid, hi) if t_cdf(mid, nu) < 0.95 else (lo, mid)
    return (lo + hi) / 2

# ---- condition counts (Section 4 table), counted by listing names ----
shared = ["N", "R", "L1", "L2", "U", "D1", "D2", "P", "PC", "N@H2", "R@H2"]
per_allele = ["V0", "V0swap", "r1:8", "r1:2", "r1:1", "r3:1", "1:1@H2", "MIX"]
qual = ["N", "R", "R2", "L1", "L2", "TC1", "TC2", "U", "D1", "D2", "P", "PC"]
print("shared", len(shared), "per_allele", len(per_allele), "qual/run", len(qual))
one = len(shared) + len(per_allele)
three = len(shared) + 3 * len(per_allele)
stage2 = len(shared) + 2 * len(per_allele)
print("one allele", one, "| three alleles", three, "| stage-2 (two alleles)", stage2)
for k in (3, 4, 5):
    print(f"k={k}: stage1 {one*k} + stage2 {stage2*k} = {one*k + stage2*k}")
print("qualification 4 runs:", len(qual) * 4)
print("rows per allele: 4 ratios x (Q1a,Q1b,Q2,Q3WW1,Q3SDR) =", 4 * 5, "; with one Q3 domain =", 4 * 4)

# ---- statistics ----
M = 0.80
def tq(df):
    return t_ppf95(df)

def onerow(k, sd, r=1.0, M=M):
    """P(one-sided 95% t lower bound of ratio >= M) when true ratio is r, run SD sd (log scale)."""
    nu = k - 1
    t = tq(nu)
    c = math.sqrt(k) * (math.log(M) - math.log(r)) / sd
    x, pdf = _grid(nu)
    return _simpson(pdf * ncdf(-c - t * np.sqrt(x / nu)), x)

print("\nTable 1 (largest SD, median case, true ratio 1):")
for k in (3, 4, 5, 6, 8):
    print(" k", k, round(-math.log(M) * math.sqrt(k) / tq(k - 1), 3))
print(" M=0.67,k=3:", round(-math.log(0.67) * math.sqrt(3) / tq(2), 3))

print("\nTable 2 (one row; true ratio 1.00 / 0.95 / 0.90):")
for k, sd in ((3, .08), (3, .10), (4, .10), (6, .15)):
    print(f" k={k} sd={sd}:", " / ".join(f"{onerow(k, sd, r):.3f}" for r in (1.0, .95, .90)))

print("\nTable 2b (product of 20 one-row reaches at true ratio 1.00):")
for sd in (0.06, 0.08, 0.10, 0.12, 0.15):
    row = {k: onerow(k, sd) ** 20 for k in range(3, 9)}
    first = next((k for k in range(3, 9) if row[k] >= 0.80), None)
    print(f" sd={sd}: " + ", ".join(f"k{k}={v:.2f}" for k, v in row.items()) + f" -> smallest k>=0.80: {first}")
print(" same with 16 rows (one Q3 domain):")
for sd in (0.06, 0.08, 0.10, 0.12, 0.15):
    row = {k: onerow(k, sd) ** 16 for k in range(3, 9)}
    first = next((k for k in range(3, 9) if row[k] >= 0.80), None)
    print(f"  sd={sd}: " + ", ".join(f"k{k}={v:.2f}" for k, v in row.items()) + f" -> {first}")

print("\nTable 4 (planning SD factor, upper 80% limit of SD from kq runs):")
for kq in (3, 4, 6):
    nu = kq - 1
    print(f" kq={kq}: {math.sqrt(nu / chi2_ppf(0.20, nu)):.3f}")
print(" example: 0.07*1.728 =", round(0.07 * 1.728, 3), "; 0.05*1.728 =", round(0.05 * 1.728, 3))

print("\nWorked examples of Section 8 (Table 4 line), smallest k with 20-row product >= 0.80:")
for meas in (0.07, 0.05):
    plan = meas * 1.728
    row = {k: onerow(k, plan) ** 20 for k in range(3, 9)}
    first = next((k for k in range(3, 9) if row[k] >= 0.80), None)
    print(f" measured {meas} -> planning {plan:.3f}: " + ", ".join(f"k{k}={v:.2f}" for k, v in row.items()) + f" -> k = {first}")

# ---- extra checks found on the cold read (not printed in the brief) ----
print("\nExtra 1: whole-allele reach if the Q4 rows are included (O1 needs Q4 EQUIVALENT).")
print(" D1, D2, U x (Q1a, Q1b, Q2, Q3 WW1, Q3 SDR) = 15 more rows; 20 + 15 = 35 rows (independence assumed as in Table 2b)")
for sd in (0.08, 0.10, 0.12):
    row = {k: onerow(k, sd) ** 35 for k in range(3, 9)}
    first = next((k for k in range(3, 9) if row[k] >= 0.80), None)
    print(f" sd={sd}: " + ", ".join(f"k{k}={v:.2f}" for k, v in row.items()) + f" -> smallest k>=0.80: {first}")

print("\nExtra 2: overlap of the 'within a factor 1.5' bins (variant:WT as a number)")
nominal = {"1:8": 1 / 8, "1:2": 1 / 2, "1:1": 1.0, "3:1": 3.0}
bins = {n: (v / 1.5, v * 1.5) for n, v in nominal.items()}
names = list(bins)
for i in range(len(names) - 1):
    a, b = bins[names[i]], bins[names[i + 1]]
    lo, hi = max(a[0], b[0]), min(a[1], b[1])
    print(f" {names[i]} [{a[0]:.3f}, {a[1]:.3f}] vs {names[i+1]} [{b[0]:.3f}, {b[1]:.3f}]:",
          f"OVERLAP [{lo:.3f}, {hi:.3f}]" if lo < hi else "no overlap")
