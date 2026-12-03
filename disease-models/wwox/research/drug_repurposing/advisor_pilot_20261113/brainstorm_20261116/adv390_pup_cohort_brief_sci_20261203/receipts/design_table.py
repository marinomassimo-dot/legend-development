#!/usr/bin/env python3
"""ADV-390 design arithmetic for the pre-seizure pup cohort brief.

Python 3 + numpy only (no scipy).  Run: python3 -I design_table.py
Every number printed here is used in the brief; nothing else is.
Hypothesis level.  No drug amount anywhere.

Inputs and their sources (all stated again in the brief):
  * knockout frequency, germline null, pups genotyped at P5 to P12: 5.1 % and 6.5 %
    (Cheng 2020, supplementary Methods, as quoted in the held pup text); 19.5 % at day 3
    in another null line (Ludes-Meyers 2009, as quoted in the same text).
  * pups per litter 7 (held planning value); knockouts per litter 1.75 for a conditional
    cross in which one quarter of pups are knockouts (held planning value 1.75).
  * germline-null corpus callosum, P17, per field, 3 mice per genotype, values read from
    plots (approximate): PDGFR-alpha-positive wild type 53, knockout 87; CC1-positive
    wild type 170, knockout 77 (held note therapeutic_repair_candidates.md, row 5b).
  * seizure-score spread (a different quantity): log SD 0.54 to 0.94 in the knockout
    PTZ-alone groups (held pup text, table at the sample-size section).  Used only as context.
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


def min_detectable_d(nu, noncentral_scale, target=0.80):
    """Smallest standardised difference d reaching `target` power; delta = d * noncentral_scale."""
    lo, hi = 0.0, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if power_two_sided(mid * noncentral_scale, nu) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def main():
    out = []
    P = out.append

    # ------------------------------------------------ 1. exact permutation floors
    P("== 1. Smallest attainable one-sided p of an exact permutation test")
    P("   unpaired animal-level test, k per arm: 1 / C(2k, k); litter-matched sign-flip test, k pairs: 1 / 2^k")
    P("   k   unpaired_floor   paired_floor")
    for k in range(3, 13):
        P(f"   {k:2d}  {1/math.comb(2*k,k):.6f}       {1/2**k:.6f}")
    P("   Holm over 4 primary questions: smallest threshold = 0.05/4 = 0.0125")
    kmin_unp = next(k for k in range(2, 30) if 1 / math.comb(2 * k, k) <= 0.0125)
    kmin_pair = next(k for k in range(2, 30) if 1 / 2 ** k <= 0.0125)
    P(f"   smallest k with floor <= 0.0125: unpaired {kmin_unp}, litter-matched {kmin_pair}")

    # ------------------------------------------------ 2. minimum detectable standardised difference
    P("\n== 2. Smallest standardised difference d (mean difference / SD) detected with power 0.80, two-sided 0.05, t test (exact noncentral t)")
    P("   unpaired two-sample (k per arm; nu = 2k-2, ncp = d*sqrt(k/2)); paired (k pairs; d_z = mean pair difference / SD of pair differences; nu = k-1, ncp = d_z*sqrt(k))")
    P("   k   d_unpaired   d_z_paired")
    dun, dpa = {}, {}
    for k in (3, 4, 5, 6, 8, 10, 12):
        dun[k] = min_detectable_d(2 * k - 2, math.sqrt(k / 2))
        dpa[k] = min_detectable_d(k - 1, math.sqrt(k))
        P(f"   {k:2d}  {dun[k]:.3f}        {dpa[k]:.3f}")

    # ------------------------------------------------ 3. held effects and break-even SD
    P("\n== 3. Held effect sizes, germline null, corpus callosum, P17, per field, 3 mice per genotype, plot reads (approximate)")
    wt_pdgfra, ko_pdgfra, wt_cc1, ko_cc1 = 53.0, 87.0, 170.0, 77.0
    e_pdg = math.log(ko_pdgfra / wt_pdgfra)
    e_cc1 = math.log(ko_cc1 / wt_cc1)
    wt_ratio, ko_ratio = wt_pdgfra / wt_cc1, ko_pdgfra / ko_cc1
    e_ratio = math.log(ko_ratio / wt_ratio)
    P(f"   PDGFRA+ ko/wt = {ko_pdgfra/wt_pdgfra:.3f}, ln = {e_pdg:.3f}")
    P(f"   CC1+    ko/wt = {ko_cc1/wt_cc1:.3f}, ln = {e_cc1:.3f}")
    P(f"   stage ratio PDGFRA+/CC1+: wt {wt_ratio:.3f}, ko {ko_ratio:.3f}; ln(ko/wt) = {e_ratio:.3f}")
    P("   Break-even SD = effect / d_detectable: the largest between-animal SD of the log quantity at which an effect of the stated size is still detected with power 0.80")
    P("   rows: effect (fraction of the held P17 effect); columns: animals per arm (unpaired)")
    ks = (5, 6, 8, 10, 12)
    P("   quantity                 fraction  " + "  ".join(f"k={k:2d}" for k in ks))
    for name, e in (("ln stage ratio", e_ratio), ("ln PDGFRA+ density", e_pdg), ("ln CC1+ density", e_cc1)):
        for fr in (1.0, 0.5, 0.25):
            P(f"   {name:24s} {fr:4.2f}      " + "  ".join(f"{abs(e)*fr/dun[k]:.2f}" for k in ks))
    P(f"   context only (different quantity, not transferable): knockout PTZ-alone seizure score, log SD 0.54 to 0.94 (Cheng 2020 Fig. 7, N = 6 to 7 knockouts)")

    # ------------------------------------------------ 4. litters
    P("\n== 4. Litters for a number of knockout animals (pups per litter 7; rounded UP to whole litters)")
    P("   scheme                               KO/litter   8 KO   16 KO   24 KO   40 KO")
    schemes = [("conditional cross, 1/4 knockouts", 1.75),
               ("germline null, 6.5 % (P5-P12)", 7 * 0.065),
               ("germline null, 5.1 % (P5-P12)", 7 * 0.051),
               ("germline null, 19.5 % (day 3)", 7 * 0.195)]
    for name, per in schemes:
        P(f"   {name:36s} {per:7.3f}    " + "   ".join(f"{math.ceil(n/per):4d}" for n in (8, 16, 24, 40)))
    P("   expected fraction of litters with at least one germline-null pup (7 pups): "
      + ", ".join(f"{f*100:.1f} % -> {1-(1-f)**7:.3f}" for f in (0.051, 0.065, 0.195)))

    # ------------------------------------------------ 5. arm table and budget
    P("\n== 5. Arms, animals and litters (8 knockouts and 8 litter-matched controls per harvested cell)")
    cells_A = [("A1 neuron-targeted, P6, untreated", 8, 8),
               ("A2 neuron-targeted, P12, untreated", 8, 8),
               ("A3 neuron-targeted, P17, untreated", 8, 8),
               ("A4 neuron-targeted, P12, seizure-suppressed (treated)", 8, 8)]
    sat = ("S1 neuron-targeted, video-EEG satellite, no tissue", 8, 4)
    cells_B = [("B1 germline null, P7, untreated", 8, 8),
               ("B2 germline null, P17, untreated", 8, 8)]
    satB = ("S2 germline null, video-EEG satellite, no tissue", 8, 4)
    tA_ko = sum(c[1] for c in cells_A) + sat[1]
    tA_ct = sum(c[2] for c in cells_A) + sat[2]
    tB_ko = sum(c[1] for c in cells_B) + satB[1]
    tB_ct = sum(c[2] for c in cells_B) + satB[2]
    for c in cells_A + [sat] + cells_B + [satB]:
        P(f"   {c[0]:58s} KO {c[1]:2d}  controls {c[2]:2d}")
    P(f"   stage 1 (neuron-targeted): KO {tA_ko}, controls {tA_ct}, animals {tA_ko+tA_ct}, litters {math.ceil(tA_ko/1.75)} (at 1.75 KO per litter)")
    for name, per in schemes[1:]:
        P(f"   stage 2 (germline null) at {name}: KO {tB_ko}, controls {tB_ct}, animals {tB_ko+tB_ct}, litters {math.ceil(tB_ko/per)}")
    # controls available per litter in the conditional cross: 1/4 Cre-negative floxed, 1/4 Cre-positive heterozygous floxed
    P("   controls per litter available in the conditional cross: 3.5 of 7 (two non-knockout genotype classes of a quarter each, plus the remaining quarter classes); the control demand (8 per cell) is below the knockout-limited supply")
    # per-age litter split for stage 1
    for age, n in (("P6", 8), ("P12", 8), ("P17", 8), ("P12 treated", 8)):
        P(f"   stage 1 litters for 8 KO at {age}: {math.ceil(n/1.75)}")
    P(f"   satellite: 8 KO litters {math.ceil(8/1.75)} (conditional); at 6.5 %: {math.ceil(8/(7*0.065))}")

    # ------------------------------------------------ 6. bound on earlier onset from the satellite
    P("\n== 6. One-sided 95 % upper bound on the proportion of knockouts with an onset earlier than the youngest age at which none of n was seen to seize (exact binomial, zero events)")
    for n in (6, 8, 10, 12):
        P(f"   n = {n:2d}: 1 - 0.05^(1/n) = {1-0.05**(1/n):.3f}")

    # ------------------------------------------------ 7. margin table
    P("\n== 7. Margin between harvest age and the earliest documented event, days")
    P("   neuron-targeted: documented onset P9 (camera sentence); harvest P6 -> 3 days; P12 -> after onset by 3 days; P17 -> 8 days after")
    P("   germline null: behavioural seizures 'commonly observed after P12' (no onset age printed); first recorded spike-wave age P14; harvest P7 -> 5 days before P12, 7 days before P14, but nothing was recorded below P12")
    P("   Holm thresholds for 4 questions: 0.0125, 0.0167, 0.0250, 0.0500")

    text = "\n".join(out)
    print(text)
    return text


if __name__ == "__main__":
    main()
