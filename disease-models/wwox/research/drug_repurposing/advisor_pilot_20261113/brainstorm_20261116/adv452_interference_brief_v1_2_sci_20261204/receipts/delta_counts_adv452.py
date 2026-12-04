#!/usr/bin/env python3
"""ADV-452 delta script: recompute only the counts of the interference brief that v1.2 changes.
Written from the rule stated in the brief text (Section 6 item 4 and Section 8), not from the v1.1 script.
Rule: per row, one-sided 95 percent t bound on the mean per-run log ratio, k runs, margin M = 0.80;
reach of a row at true ratio 1.00 is P(mean - t*s/sqrt(k) >= ln M), s the sample SD; rows multiplied
(independence assumed, a lower bound on the true reach). k = smallest of 3..8 (7 INCLUDED) whose product
over the rows of the configuration is >= 0.80. numpy only. Quantiles are computed here by numerical
integration and bisection, not typed in. Monte Carlo cross-check at the end."""
import math
import numpy as np

M = 0.80
LM = -math.log(M)

def t_cdf(x, df):
    # P(T <= x) = 0.5 + integral of the density from 0 to x (symmetry; no truncated tail), x >= 0
    xs = np.linspace(0.0, x, 600001)
    logc = math.lgamma((df + 1) / 2) - math.lgamma(df / 2) - 0.5 * math.log(df * math.pi)
    f = np.exp(logc - (df + 1) / 2 * np.log1p(xs ** 2 / df))
    return 0.5 + float(np.trapezoid(f, xs))

def t_q95(df):
    lo, hi = 0.5, 6.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < 0.95:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

def norm_sf(x):
    return 0.5 * np.vectorize(math.erfc)(x / math.sqrt(2.0))

def reach(k, sd, t, true_ratio=1.0):
    """P(mean - t*s/sqrt(k) >= ln M) with mean ~ N(ln true_ratio, sd^2/k), s^2 ~ sd^2 chi2(df)/df."""
    df = k - 1
    delta = (math.log(true_ratio) - math.log(M)) * math.sqrt(k) / sd
    v = np.linspace(1e-7, 14.0 * df + 60, 600001)
    logf = (df / 2 - 1) * np.log(v) - v / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2)
    f = np.exp(logf)
    sf = norm_sf(t * np.sqrt(v / df) - delta)
    return float(np.trapezoid(f * sf, v))

T = {k: t_q95(k - 1) for k in range(3, 9)}
print("one-sided 0.95 t quantiles computed here (df = k-1):", {k: round(T[k], 4) for k in T})
print("check: reach at true ratio equal to the margin must be 0.050 for every k:",
      [round(reach(k, 0.10, T[k], true_ratio=M), 4) for k in T])

ROWS = {"35 rows (both Q3 domains; 20 Q1-Q3 rows + 15 Q4 rows)": 35,
        "28 rows (one Q3 domain; 16 + 12)": 28,
        "21 rows (Tier 1 only; 12 + 9)": 21,
        "20 rows (the v1.1 basis, Q1-Q3 only)": 20}
SDS = (0.06, 0.08, 0.086, 0.10, 0.12, 0.121, 0.15)
KS = (3, 4, 5, 6, 7, 8)
one = {(k, sd): reach(k, sd, T[k]) for k in KS for sd in SDS}

print("\nTable 1 (largest SD at which a true ratio 1.00 is shown in the median case):",
      {k: round(LM * math.sqrt(k) / T[k], 3) for k in (3, 4, 5, 6, 7, 8)})
print("\nOne-row reach at true ratio 1.00 (the grid now includes k = 7):")
print("SD    | " + " | ".join(f"k={k}" for k in KS))
for sd in SDS:
    print(f"{sd:.3f} | " + " | ".join(f"{one[(k, sd)]:.3f}" for k in KS))

print("\nWhole-allele product and smallest k with product >= 0.80 (grid 3,4,5,6,7,8):")
smallest = {}
for label, n in ROWS.items():
    print(f"\n{label}")
    print("SD    | " + " | ".join(f"k={k}" for k in KS) + " | smallest k")
    for sd in SDS:
        prods = [one[(k, sd)] ** n for k in KS]
        sk = next((k for k, p in zip(KS, prods) if p >= 0.80), None)
        smallest[(n, sd)] = sk
        print(f"{sd:.3f} | " + " | ".join(f"{p:.3f}" for p in prods) + f" | {sk if sk else 'above 8'}")

# Table 4 factor and the two worked examples
def chi_cdf(df, x):
    v = np.linspace(1e-9, x, 400001)
    f = np.exp((df / 2 - 1) * np.log(v) - v / 2 - (df / 2) * math.log(2) - math.lgamma(df / 2))
    return float(np.trapezoid(f, v))

def chi_q20(df):
    lo, hi = 0.01, 30.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if chi_cdf(df, mid) < 0.20:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

fac = {kq: math.sqrt((kq - 1) / chi_q20(kq - 1)) for kq in (3, 4, 6)}
print("\nPlanning-SD factors (upper 80 percent limit), kq = 3 / 4 / 6:", {k: round(v, 3) for k, v in fac.items()})
for meas in (0.07, 0.05):
    plan = meas * fac[4]
    print(f"measured SD {meas} with kq = 4 -> planning SD {plan:.4f}")
    for n in (35, 28, 21, 20):
        ks = None
        for k in KS:
            if reach(k, plan, T[k]) ** n >= 0.80:
                ks = k
                break
        print(f"   rows {n}: smallest k = {ks if ks else 'above 8'}; products at k=4..8: "
              + ", ".join(f"{reach(k, plan, T[k]) ** n:.3f}" for k in (4, 5, 6, 7, 8)))

# Condition counts (D7): qualification with c candidate controls
print("\nQualification conditions per run with c candidate controls (11 fixed + c); four runs:")
for c in (1, 2, 3):
    print(f"   c = {c}: {11 + c} per run, {4 * (11 + c)} in all")
print("Staged totals after qualification (shared 11 + per allele 8, P counted once): "
      "stage A 19 per run, stage B 27 per run")
for k in (3, 4, 5, 6, 7, 8):
    print(f"   k = {k}: {19*k} + {27*k} = {46*k}")

# D4: bin rule. Nominal ratios 1:8, 1:2, 1:1, 3:1 expressed as variant:wild type
nom = {"1:8": 0.125, "1:2": 0.5, "1:1": 1.0, "3:1": 3.0}
print("\nBin edges (variant:wild type) for factor f:")
for f in (1.5, 1.4):
    print(f"  f = {f}: " + "; ".join(f"{n}: {r/f:.3f} to {r*f:.3f}" for n, r in nom.items()))
    names = list(nom)
    for a, b in zip(names, names[1:]):
        hi_a, lo_b = nom[a] * f, nom[b] / f
        print(f"     {a} upper {hi_a:.3f} vs {b} lower {lo_b:.3f}: {'OVERLAP' if hi_a > lo_b else 'no overlap'}")

# Monte Carlo cross-check of the quadrature (P5)
rng = np.random.default_rng(452)
print("\nMonte Carlo cross-check (200000 draws) vs quadrature, one-row reach at true ratio 1.00:")
worst = 0.0
for k, sd in ((3, 0.08), (5, 0.10), (6, 0.10), (7, 0.12), (5, 0.086)):
    x = rng.normal(0.0, sd, size=(200000, k))
    mean = x.mean(axis=1)
    s = x.std(axis=1, ddof=1)
    mc = float(np.mean(mean - T[k] * s / math.sqrt(k) >= math.log(M)))
    q = reach(k, sd, T[k])
    worst = max(worst, abs(mc - q))
    print(f"   k={k} SD={sd}: quadrature {q:.4f}, Monte Carlo {mc:.4f}")
print(f"largest absolute difference {worst:.4f}")
