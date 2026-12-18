#!/usr/bin/env python3
"""ADV-606: colony arithmetic for the decisive-experiment package. Unit: mouse pups; litter = unit of birth.
Species: mouse (Wwox germline null). Offline, standard library only. Run: python3 -I package_sizing.py
ASSUMPTIONS (UNCONFIRMED, no held Wwox source): het-by-het cross, null fraction 0.25 (Mendelian); litter size m 6..8;
margin 1.25 for pups lost before treatment, genotyping failures and surgical losses (host guess, not measured).
CARRIED, not recomputed: per-cell n 95..318 (ADV-603 variance_sensitivity.txt, rho 0.6..1.0); SWD per-animal values of
Obeid 2026 Fig 7E (knockout log SD 0.284, 4 df, upper bound factor 2.37; SWD note 2026-11-20); arm sizes of ADV-605 section 5.
"""
import math

NULL_FRAC = 0.25
MARGIN = 1.25
M_LIST = (6, 7, 8)


def binom_cdf_ge(n, p, k):
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
                        + i * math.log(p) + (n - i) * math.log(1 - p)) for i in range(k, n + 1))


def litters_for_nulls(n_null, m, conf=0.90):
    """smallest number of litters L so that P(total nulls >= n_null) >= conf, nulls ~ Binomial(L*m, 0.25)."""
    L = 1
    while binom_cdf_ge(L * m, NULL_FRAC, n_null) < conf:
        L += 1
    return L


def row(label, n_null):
    pups = math.ceil(n_null / NULL_FRAC)
    out = [f"{label}\t{n_null}\t{pups}"]
    for m in M_LIST:
        out.append(f"{math.ceil(pups * MARGIN / m)}")
    for m in M_LIST:
        out.append(f"{litters_for_nulls(n_null, m)}")
    return "\t".join(out)


print("## Colony yield. columns: nulls needed; pups born at 0.25; litters (expected x margin 1.25) at m 6,7,8;"
      " litters for 90 percent probability of enough nulls (no margin) at m 6,7,8")
print("arm\tnulls\tpups_born\tL_m6_marg\tL_m7_marg\tL_m8_marg\tL90_m6\tL90_m7\tL90_m8")
print(row("GA full (null vehicle 15, low 20, high 20)", 55))
print(row("GA minimal (null vehicle 10, high 20)", 30))
print(row("SWD arm as packaged (2 x 17 analysable = halving at upper-bound SD, x1.5 attrition = 2 x 26)", 52))
print(row("SWD arm, small version (2 x 12 analysable = 0.7 at observed SD, x1.5 = 2 x 18)", 36))
print(row("SWD upper-bound-SD arm (2 x 58 x1.5 = 174)", 174))
for c in (95, 318):
    print(row(f"provoked genotype-by-drug, per-cell {c}: null cells = 2", 2 * c))
print(row("combined full package: GA full + SWD as packaged", 55 + 52))
print(row("combined minimal: GA minimal + SWD small version", 30 + 36))

print("\n## Wild-type littermates available for free per litter set (same pups): 0.25 of pups born; GA needs 20 or 12")
for pups in (220, 120, 428, 264):
    print(f"pups_born {pups}: wild type expected {pups * NULL_FRAC:.0f}; hets {pups * 0.5:.0f}")

print("\n## Gene addition decision rules, operating characteristics (exact binomial). Alive at P90 / pups alive at injection.")
print("n_high\trep_rule(>=)\tnotrep_rule(<=)\ttrue_p\tP(replicated)\tP(not replicated)\tP(uninformative)")
for n, rep, nrep in ((20, 12, 5), (13, 8, 3)):
    for p in (0.77, 0.62, 0.50, 0.25):
        pr = binom_cdf_ge(n, p, rep)
        pn = 1 - binom_cdf_ge(n, p, nrep + 1)
        print(f"{n}\t{rep}\t{nrep}\t{p}\t{pr:.3f}\t{pn:.3f}\t{1 - pr - pn:.3f}")
print("(benchmark: 10 alive of 13 implied at risk = 0.77; the exact 95 percent interval of 10/13 is wide)")
# exact two-sided Clopper-Pearson for 10/13
def cp(k, n, a=0.05):
    from_lo, from_hi = 0.0, 1.0
    for _ in range(80):
        mid = (from_lo + from_hi) / 2
        if binom_cdf_ge(n, mid, k) < a / 2:
            from_lo = mid
        else:
            from_hi = mid
    L = from_lo
    from_lo, from_hi = 0.0, 1.0
    for _ in range(80):
        mid = (from_lo + from_hi) / 2
        if (1 - binom_cdf_ge(n, mid, k + 1)) > a / 2:
            from_lo = mid
        else:
            from_hi = mid
    return L, from_lo
print("Clopper-Pearson 10/13: %.2f to %.2f" % cp(10, 13))

print("\n## Spontaneous spike-wave arm (Obeid 2026 Fig 7E, 5 knockout pups, log SD 0.284, 4 df). n per arm, two-sided 0.05, power 0.80, normal approx plus 2")
z = 2.802  # 1.960 + 0.842
for ratio in (0.7, 0.5):
    for label, sd in (("observed", 0.284), ("upper bound x2.37", 0.284 * 2.37)):
        n = math.ceil(2 * (z * sd / abs(math.log(ratio))) ** 2 + 2)
        print(f"treated/untreated rate {ratio}: SD {label}: n per arm {n}")
