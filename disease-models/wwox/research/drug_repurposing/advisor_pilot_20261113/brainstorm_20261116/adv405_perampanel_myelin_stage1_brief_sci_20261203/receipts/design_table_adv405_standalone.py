#!/usr/bin/env python3
"""ADV-405 design arithmetic for the myelin Stage 1 brief (wild-type pups, three arms, age P8).

Python 3 + numpy only (no scipy).  Run: python3 -I design_table_adv405.py > design_table_adv405.txt
Contains the exact noncentral-t machinery of the ADV-390 pup brief (inlined; the same code).
Hypothesis level.  No compound amount anywhere.

Inputs and their sources (all restated in the brief):
  * 8 animals per arm: the group size at which the in vivo activity-reduction study of the
    oligodendrocyte lineage (Glia 2026, PMID 42334020, Fig 2, P2 to P8, mice) detected a shift
    in premyelinating cells (7 control and 8 treated animals), as carried in the programme notes.
  * 26 percent lower newly formed (Enpp6-positive) cell density, mouse, P14, 14 per group,
    constitutive genetic loss in the lineage (Kougioumtzidou 2017, PMID 28608780, Fig 7D, as
    carried in the programme notes; the unit of n was not checked against the paper by this script).
  * pups per litter 7: the planning value of the ADV-390 brief (a held planning value, not a
    measurement of any colony).
  * no between-animal SD of any count in this preparation is held.  None is used here.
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
    upper = 0.5 * _erfc((tc * s - delta) / math.sqrt(2))      # P(Z > tc*s - delta)
    lower = 0.5 * _erfc((tc * s + delta) / math.sqrt(2))      # P(Z < -tc*s - delta) = 0.5 erfc((tc*s+delta)/sqrt2)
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


def tost_reach(k, m, nu=None, alpha=0.05):
    """P(both one-sided tests reject) when the true difference is exactly zero.
    Two arms, k per arm, pooled SD with nu d.f. (default 2k-2), margin = m SDs of the log count.
    Success iff |dhat| + t_{1-alpha, nu} * s * sqrt(2/k) <= m * sigma, with dhat ~ N(0, 2 sigma^2/k),
    s^2 ~ sigma^2 chi2_nu / nu.  Integrated over s by quadrature (deterministic)."""
    if nu is None:
        nu = 2 * k - 2
    tq = t_quantile(1 - alpha, nu)
    vmax = nu + 60 * math.sqrt(2 * nu) + 200
    v = np.linspace(1e-9, vmax, 400001)
    logpdf = (nu / 2 - 1) * np.log(v) - v / 2 - (nu / 2) * math.log(2) - math.lgamma(nu / 2)
    w = np.exp(logpdf)
    S = np.sqrt(v / nu)
    arg = math.sqrt(k / 2.0) * (m - tq * S * math.sqrt(2.0 / k))
    p = np.where(arg > 0, np.vectorize(math.erf)(arg / math.sqrt(2)), 0.0)  # P(|Z| <= arg)
    return float(np.trapezoid(w * p, v) / np.trapezoid(w, v))


def main():
    out = []
    P = out.append

    P("== 1. Smallest attainable one-sided p of an exact permutation test, three arms, pairwise contrasts")
    P("   unpaired animal-level test, k per arm: 1 / C(2k,k); litter-blocked sign-flip test, k litters: 1 / 2^k")
    P("   Holm over 3 pairwise contrasts: smallest threshold 0.05/3 = %.4f" % (0.05 / 3))
    P("   k   unpaired_floor   blocked_floor")
    for k in range(4, 13):
        P(f"   {k:2d}  {1/math.comb(2*k,k):.6f}       {1/2**k:.6f}")
    kmin_b = next(k for k in range(2, 30) if 1 / 2 ** k <= 0.05 / 3)
    kmin_u = next(k for k in range(2, 30) if 1 / math.comb(2 * k, k) <= 0.05 / 3)
    P(f"   smallest k with one-sided floor <= {0.05/3:.4f}: unpaired {kmin_u}, litter-blocked {kmin_b}")
    P("   TWO-SIDED floors (the brief's tests are two-sided: both signs are predicted by different routes): 2 / C(2k,k) and 2 / 2^k")
    P("   k   unpaired_2s    blocked_2s")
    for k in range(4, 10):
        P(f"   {k:2d}  {2/math.comb(2*k,k):.6f}      {2/2**k:.6f}")
    kmin_b2 = next(k for k in range(2, 30) if 2 / 2 ** k <= 0.05 / 3)
    kmin_u2 = next(k for k in range(2, 30) if 2 / math.comb(2 * k, k) <= 0.05 / 3)
    kconf_b2 = next(k for k in range(2, 30) if 2 / 2 ** k <= 0.05)
    P(f"   smallest k with two-sided floor <= {0.05/3:.4f}: unpaired {kmin_u2}, litter-blocked {kmin_b2}; blocked confirmation at raw 0.05 needs k >= {kconf_b2}")

    P("\n== 2. Smallest standardised difference d detected with power 0.80 (exact noncentral t, two-sided)")
    P("   U: unpaired two arms, nu = 2k-2, alpha 0.05 | UH: pooled over 3 arms, nu = 3(k-1), alpha 0.05/3 (Holm first step)")
    P("   B: litter-blocked paired contrast, nu = k-1, alpha 0.05, d_z = mean within-litter difference / SD of within-litter differences")
    P("   BH: same with alpha 0.05/3")
    ks = (6, 8, 10, 14)
    d = {}
    P("   k    U      UH     B      BH")
    for k in ks:
        d[("U", k)] = min_d(2 * k - 2, math.sqrt(k / 2), 0.05)
        d[("UH", k)] = min_d(3 * (k - 1), math.sqrt(k / 2), 0.05 / 3)
        d[("B", k)] = min_d(k - 1, math.sqrt(k), 0.05)
        d[("BH", k)] = min_d(k - 1, math.sqrt(k), 0.05 / 3)
        P(f"   {k:2d}  {d[('U',k)]:.3f}  {d[('UH',k)]:.3f}  {d[('B',k)]:.3f}  {d[('BH',k)]:.3f}")

    P("\n== 3. Break-even SD = |log effect| / d.  The largest between-animal SD of the log count at which an effect of that size is detected with power 0.80.")
    P("   Effects as natural-log sizes (and the ratio they stand for).  26 percent lower is the printed size of the Enpp6-positive change (Kougioumtzidou, P14, 14 per group).")
    effs = [("10 percent", math.log(1.10)), ("15 percent", math.log(1.15)), ("20 percent lower", math.log(0.80)),
            ("26 percent lower (printed)", math.log(0.74)), ("35 percent", math.log(1.35)), ("50 percent", math.log(1.50))]
    for name, key in (("U (unpaired, alpha 0.05)", "U"), ("UH (3-arm pooled, alpha 0.0167)", "UH"), ("B (blocked, SD of within-litter differences, alpha 0.05)", "B")):
        P(f"   -- {name}; columns k = " + ", ".join(str(k) for k in ks))
        for en, e in effs:
            P(f"   {en:28s} ln = {abs(e):.3f}   " + "  ".join(f"{abs(e)/d[(key,k)]:.3f}" for k in ks))
    P("   Reading: a log SD of 0.20 is a coefficient of variation near 20 percent.  Whether the preparation reaches it is unknown (no per-animal spread of these counts is held).")

    P("\n== 4. Reach of the FLAT outcome (O5): two one-sided tests, true difference exactly zero, margin m in units of the between-animal SD of the log count")
    P("   unpaired two-arm contrast, k per arm, alpha 0.05 each side (deterministic quadrature)")
    ms = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0)
    P("   m (margin/SD):      " + "  ".join(f"{m:5.2f}" for m in ms))
    for k in (8, 10, 14, 20):
        P(f"   k = {k:2d}              " + "  ".join(f"{tost_reach(k, m):5.3f}" for m in ms))
    P("   Margins as log sizes: 20 percent = %.3f, 26 percent = %.3f.  SD tolerated for a given m: SD = margin / m." % (-math.log(0.80), -math.log(0.74)))
    P("   m needed for reach 0.80 at k = 8, 10, 14, 20:")
    for k in (8, 10, 14, 20):
        lo, hi = 0.1, 8.0
        for _ in range(40):
            mid = (lo + hi) / 2
            if tost_reach(k, mid) < 0.80:
                lo = mid
            else:
                hi = mid
        mm = (lo + hi) / 2
        P(f"     k = {k:2d}: m = {mm:.3f} -> SD at most {(-math.log(0.80))/mm:.3f} (20 percent margin), {(-math.log(0.74))/mm:.3f} (26 percent margin)")
    P("   Reach at k = 8 for SD values (20 percent margin, 26 percent margin):")
    for sd in (0.10, 0.15, 0.20, 0.30):
        P(f"     SD {sd:.2f}: m = {(-math.log(0.80))/sd:.2f} -> {tost_reach(8, (-math.log(0.80))/sd):.3f};  m = {(-math.log(0.74))/sd:.2f} -> {tost_reach(8, (-math.log(0.74))/sd):.3f}")

    P("\n== 5. Animals and litters, Stage 1 (pups per litter 7: held planning value of ADV-390, not a colony measurement)")
    arms, per_arm = 3, 8
    P(f"   counted animals: {arms} arms x {per_arm} = {arms*per_arm}")
    P(f"   litter-blocked allocation (one pup per arm per litter): {per_arm} litters, each needs at least {arms} pups, {arms*per_arm} counted pups; at 7 per litter {7-arms} pups per litter remain")
    P("   engagement sentinels: vehicle and test-compound arms, 4 each = 8 pups (unpaired exact floor with 4 per arm: %.4f)" % (1 / math.comb(8, 4)))
    P("   cluster allocation if exposure can only be given through the dam: litter is the unit of its arm: %d litters per arm, %d litters in total (one value per litter: mean of its pups)" % (per_arm, arms * per_arm))
    P("   Stage 2 (P14), 14 per arm: %d animals; Stage 3 (two genotypes x three arms), 14 per cell: %d per age, %d for two ages" % (3 * 14, 2 * 3 * 14, 2 * 2 * 3 * 14))
    P("   optional second comparator arm: +8 animals at Stage 1 (not counted above)")

    P("\n== 6. Pilot rule numbers (first 4 of the 8 litters: 12 counted pups; blinded pooled SD, arm and litter ignored)")
    for key, label in (("U", "unpaired at k = 8"), ("B", "blocked at 8 litters")):
        e = abs(math.log(0.74))
        P(f"   break-even SD for the printed 26 percent size, {label}: {e/d[(key,8)]:.3f}")
    P("   the blinded pooled SD ignores arm and litter, so it overstates the residual SD when there is a true effect or a litter effect: a rule that errs towards 'underpowered'")

    text = "\n".join(out)
    print(text)
    return text


if __name__ == "__main__":
    main()
