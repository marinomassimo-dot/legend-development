#!/usr/bin/env python3
"""ADV-414 design arithmetic for the replacement-vector expression time course (null pups, two vector classes).

Python 3 + numpy only (no scipy).  Run: python3 -I design_table_adv414_standalone.py > design_table_adv414.txt
Contains the exact noncentral-t machinery of the ADV-390 / ADV-405 briefs (inlined; the same code).
Hypothesis level.  No vector or compound amount anywhere: the two vector classes enter only as a ratio.

Inputs and their sources (all restated in the brief):
  * planning values (not colony measurements): 7 pups per litter (the ADV-390 planning value); one quarter
    of the pups of a heterozygote cross are null (Mendelian expectation; no prenatal loss assumed).
  * the held P30 lane table (Obeid 2026, Mol Ther Adv, PMID 42422765, Fig 5; protein relative to the
    wild-type lane; mean and SD of n = 3 lanes per dose, one blot; as carried by the ADV-412 map section 4
    from the ADV-120 and regional-reach windows).  Used ONLY as a bracket of plausible spread, never as the
    SD of this study.
  * no between-animal SD of any readout of this preparation in the executing laboratory's hands is held.
"""
import math
import numpy as np


# ---------------------------------------------------------------- exact t machinery
def betacf(a, b, x, itmax=500, eps=3e-16):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
    h = d
    for m in range(1, itmax + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1.0 + aa / c
        c = c if abs(c) > 1e-300 else 1e-300
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1.0 + aa / c
        c = c if abs(c) > 1e-300 else 1e-300
        de = d * c
        h *= de
        if abs(de - 1.0) < eps:
            break
    return h


def betai(a, b, x):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    if x < (a + 1) / (a + b + 2):
        return math.exp(lbt) * betacf(a, b, x) / a
    return 1 - math.exp(lbt) * betacf(b, a, 1 - x) / b


def t_cdf(t, nu):
    p = 0.5 * betai(nu / 2.0, 0.5, nu / (nu + t * t))
    return 1 - p if t > 0 else p


def t_quantile(p, nu):
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_cdf(mid, nu) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


_erfc = np.vectorize(math.erfc)


def power_two_sided(delta, nu, alpha=0.05):
    """P(|T| > t_crit) for a noncentral t with noncentrality delta and nu d.f. (deterministic)."""
    tc = t_quantile(1 - alpha / 2, nu)
    vmax = nu + 60 * math.sqrt(2 * nu) + 200
    v = np.linspace(1e-9, vmax, 400001)
    logpdf = (nu / 2 - 1) * np.log(v) - v / 2 - (nu / 2) * math.log(2) - math.lgamma(nu / 2)
    w = np.exp(logpdf)
    s = np.sqrt(v / nu)
    upper = 0.5 * _erfc((tc * s - delta) / math.sqrt(2))
    lower = 0.5 * _erfc((tc * s + delta) / math.sqrt(2))
    f = w * (upper + lower)
    return float(np.trapezoid(f, v) / np.trapezoid(w, v))


def min_d(nu, scale, alpha, target=0.80):
    lo, hi = 0.0, 10.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if power_two_sided(mid * scale, nu, alpha) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def reach_lower_bound(mu, margin, sigma, n, nu=None, a=0.05):
    """P(the one-sided 1-a lower bound of a mean log value exceeds `margin`) when the true mean is `mu`.
    mean_hat ~ N(mu, sigma^2/n); s^2 ~ sigma^2 chi2_nu/nu (nu default n-1).  Deterministic quadrature.
    The upper-bound statement (value below a margin) is the same function with mu and margin negated."""
    if nu is None:
        nu = n - 1
    tq = t_quantile(1 - a, nu)
    vmax = nu + 60 * math.sqrt(2 * nu) + 200
    v = np.linspace(1e-9, vmax, 400001)
    logpdf = (nu / 2 - 1) * np.log(v) - v / 2 - (nu / 2) * math.log(2) - math.lgamma(nu / 2)
    w = np.exp(logpdf)
    S = np.sqrt(v / nu)
    arg = (math.sqrt(n) * (margin - mu) / sigma + tq * S) / math.sqrt(2)
    p = 0.5 * _erfc(arg)
    return float(np.trapezoid(w * p, v) / np.trapezoid(w, v))


def main():
    out = []
    P = out.append
    ln = math.log

    P("== 1. Counted animals per cell and in total (every animal is terminal: one harvest, one age)")
    P("   ages: P5, P10, P15, P20 (time course) and P30 (bridge to the held P30 measurement)")
    n_TL = n_TH = 4
    n_W = 3
    n_N = 3
    cells = {"T-L": 5 * n_TL, "T-H": 5 * n_TH, "W": 5 * n_W, "N": 3 * n_N}
    for k, v in cells.items():
        P(f"   arm {k}: {v} counted animals")
    total = sum(cells.values())
    P(f"   counted total (no optional sham arm): {total}")
    P(f"   optional sham arm S (wild type, vehicle-injected, P10 and P20, 3 each): +{2*3} -> {total+6}")
    sched_TL = 3 * n_TL + 2 * (n_TL + 1)
    sched_TH = sched_TL
    nulls_needed = sched_TL + sched_TH + cells["N"]
    P(f"   scheduled nulls with one spare in each P20 and P30 cell of T-L and T-H: T-L {sched_TL}, T-H {sched_TH}, N {cells['N']} -> {nulls_needed}")

    P("\n== 2. Litters from planning values (7 pups per litter; null fraction 1/4; no prenatal or pre-injection loss assumed)")
    L = 7
    per_litter_nulls = L * 0.25
    P(f"   nulls per litter at the planning values: {per_litter_nulls:.2f}")
    litters_G = math.ceil(nulls_needed / per_litter_nulls)
    P(f"   MODE G (genotype known before injection: only nulls injected): litters = ceil({nulls_needed} / {per_litter_nulls:.2f}) = {litters_G}")
    P(f"      wild-type reference pups needed {cells['W']}; available in those litters at the same values: {litters_G*L*0.25:.1f}")
    pups_L = sched_TL * 4
    pups_H = sched_TH * 4
    pups_U = cells['W'] * 4
    tot = pups_L + pups_H + pups_U
    P("   MODE R (genotype unknown at injection: pups allocated at random to class L, class H or uninjected; counted: nulls of L and H, wild types and nulls of the uninjected pups)")
    P(f"      pups needed: L {pups_L} (= {sched_TL} nulls x 4), H {pups_H}, uninjected {pups_U} (= {cells['W']} wild types x 4; nulls among them {pups_U/4:.0f}, needed {cells['N']}) -> {tot} pups; litters = ceil({tot}/{L}) = {math.ceil(tot/L)}")
    P("   formula the laboratory re-runs with its own colony values: litters = ceil(scheduled nulls / (pups per litter x null fraction x (1 - loss before harvest)))")
    for loss in (0.0, 0.1, 0.2):
        P(f"      MODE G with loss before harvest {loss:.0%}: {math.ceil(nulls_needed/(per_litter_nulls*(1-loss)))} litters")

    P("   extension of the cells T-L and T-H to k counted animals (spares kept: one in each of P20 and P30); W and N unchanged")
    for k in (6, 8):
        sch = 3 * k + 2 * (k + 1)
        nn = 2 * sch + cells["N"]
        modeG = math.ceil(nn / per_litter_nulls)
        modeR = math.ceil((2 * sch * 4 + pups_U) / L)
        P(f"      k = {k}: counted T-L {5*k}, T-H {5*k}, W 15, N 9 -> {10*k+24}; scheduled nulls {nn}; litters mode G {modeG}, mode R {modeR}")

    P("\n== 3. Smallest attainable two-sided p of an exact permutation test, unpaired, k per arm: 2 / C(2k, k)")
    for k in (3, 4, 5, 6, 8):
        P(f"   k = {k}: {2/math.comb(2*k,k):.4f}")
    P("   k = 3 per arm can never reach 0.05; k = 4 is the smallest group that can.")

    P("\n== 4. Smallest standardised difference d detected with power 0.80 (exact noncentral t, two-sided alpha 0.05, unpaired, k per arm, nu = 2k-2)")
    d = {}
    for k in (3, 4, 5, 6, 8):
        d[k] = min_d(2 * k - 2, math.sqrt(k / 2), 0.05)
        P(f"   k = {k}: d = {d[k]:.3f}")

    P("\n== 5. Break-even SD = |log fold change| / d  (the largest between-animal SD of the natural-log value at which that fold change is detected with power 0.80)")
    folds = (1.5, 2.0, 2.14, 2.4, 3.0)
    P("   fold:        " + "  ".join(f"{f:5.2f}" for f in folds))
    for k in (3, 4, 5, 6, 8):
        P(f"   k = {k}:       " + "  ".join(f"{ln(f)/d[k]:5.3f}" for f in folds))
    P("   2.14 is the ratio of the two vector classes of the held study; 2.4 is the held high-class over low-class cortex protein ratio at P30 (11.13 / 4.73).")

    P("\n== 6. Bracket of plausible spread from the held P30 lane table (NOT a transfer of any SD: n = 3 lanes, one blot, single wild-type lane as denominator, survivors, other laboratory, other assay)")
    cells_p30 = [("cortex L", 4.73, 1.42), ("cortex H", 11.13, 1.70), ("hippocampus L", 14.3, 5.15), ("hippocampus H", 14.03, 4.64),
                 ("midbrain L", 1.43, 0.50), ("midbrain H", 2.37, 0.45), ("cerebellum L", 0.63, 0.12), ("cerebellum H", 0.47, 0.25)]
    sds = []
    for name, m, s in cells_p30:
        cv = s / m
        lsd = math.sqrt(math.log(1 + cv * cv))
        sds.append(lsd)
        P(f"   {name:14s} mean {m:6.2f} SD {s:5.2f}  CV {cv:.2f}  log-SD (lognormal conversion) {lsd:.3f}")
    P(f"   bracket of log-SD: {min(sds):.3f} to {max(sds):.3f}; median {sorted(sds)[len(sds)//2]:.3f}")
    for k in (4, 6):
        ok = [x for x in sds if ln(2.0) / d[k] >= x]
        P(f"   cells of the bracket for which a two-fold difference has power >= 0.80 at k = {k}: {len(ok)} of {len(sds)} (break-even SD {ln(2.0)/d[k]:.3f})")

    P("\n== 7. Reach of the 'near parity' statement: the one-sided 95 percent lower bound of the cerebellum-over-cortex ratio of the neuron fraction exceeds a margin")
    mu = ln(0.92)
    margin = ln(0.80)
    P(f"   true ratio taken as 0.92 (the 2021 vector, Fig 1E / 2G, P17 and P19, n = 3 mice; a different vector and dose class), margin 0.80; log distance {mu-margin:.3f}")
    P("   reach at one age; rows sigma = between-animal SD of the log ratio; columns k animals per cell")
    sig = (0.03, 0.05, 0.08, 0.10, 0.15, 0.20)
    P("   sigma | one age: k=4 k=6 k=8 | four ages P10 to P30 (reach^4): k=4 k=6 k=8 | five ages (reach^5): k=4 k=6 k=8 | pooled over 4 ages (4k animals, nu = 4(k-1)): k=4 k=6")
    for s in sig:
        r = {k: reach_lower_bound(mu, margin, s, k) for k in (4, 6, 8)}
        pool = {k: reach_lower_bound(mu, margin, s, 4 * k, nu=4 * (k - 1)) for k in (4, 6)}
        P(f"   {s:.2f}  | {r[4]:.3f} {r[6]:.3f} {r[8]:.3f} | {r[4]**4:.3f} {r[6]**4:.3f} {r[8]**4:.3f} | {r[4]**5:.3f} {r[6]**5:.3f} {r[8]**5:.3f} | {pool[4]:.3f} {pool[6]:.3f}")
    for k in (4, 6, 8):
        lo, hi = 0.005, 0.5
        for _ in range(40):
            mid = (lo + hi) / 2
            if reach_lower_bound(mu, margin, mid, k) > 0.80:
                lo = mid
            else:
                hi = mid
        P(f"   one-age reach 0.80 needs sigma <= {lo:.3f} at k = {k}")

    P("\n== 8. Reach of the 'bulk ratio is low' statement: the one-sided 95 percent upper bound of the cerebellum-over-cortex protein ratio is below 0.5 (k = 4, one age)")
    for tr in (0.13, 0.04, 0.3):
        P(f"   true ratio {tr}: reach for sigma 0.2 / 0.4 / 0.6: " + "  ".join(f"{reach_lower_bound(-ln(tr), -ln(0.5), s, 4):.3f}" for s in (0.2, 0.4, 0.6)))

    P("\n== 9. Pilot rule numbers (first fill: the ages P10 and P15 of the two vector classes, 16 counted animals; blinded pooled SD of the log values, arm and age ignored, which overstates the residual SD)")
    for k in (4, 6):
        P(f"   break-even SD for a two-fold difference at k = {k}: {ln(2.0)/d[k]:.3f}")

    text = "\n".join(out)
    print(text)
    return text


if __name__ == "__main__":
    main()
