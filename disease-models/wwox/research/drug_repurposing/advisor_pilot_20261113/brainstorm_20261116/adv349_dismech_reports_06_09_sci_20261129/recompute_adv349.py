"""ADV-349 self-recomputes of numbers printed in the external reports MDT_06, MDT_07, MDT_09.
Run: python3 -I recompute_adv349.py   (needs numpy and scipy). Prints only; writes nothing.
Every number below is recomputed from quantities the reports print; none is imported."""
import math

import numpy as np


def ncdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


class stats:  # minimal stand-ins (no scipy on this host)
    class norm:
        cdf = staticmethod(ncdf)


def fisher(a, b, c, d):
    """two-sided (sum of tables with prob <= observed) and one-sided 'greater' exact p."""
    n = a + b + c + d
    r1, c1 = a + b, a + c

    def prob(x):
        return math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)

    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    p_obs = prob(a)
    two = sum(prob(x) for x in range(lo, hi + 1) if prob(x) <= p_obs * (1 + 1e-9))
    one = sum(prob(x) for x in range(a, hi + 1))
    return two, one


TCRIT = {2: 4.303, 4: 2.776, 7: 2.365, 9: 2.262, 14: 2.145, 19: 2.093}


def power_dz(dz, n, reps=400000, seed=7):
    r = np.random.default_rng(seed)
    df = n - 1
    z = r.standard_normal(reps) + dz * math.sqrt(n)
    v = r.chisquare(df, reps)
    t = z / np.sqrt(v / df)
    return float((np.abs(t) > TCRIT[df]).mean())


def solve_dz(n):
    lo, hi = 0.05, 20.0
    if power_dz(hi, n) < 0.8:
        return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if power_dz(mid, n) < 0.8:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2

print("== A. MDT_06 Finding 6: P(intervention reduces firing) = P(Vth > E_GABA) ==")
# Vth ~ N(-50, 3); E_GABA scenarios as printed. The effect of a conductance factor R is (R-1)*(Vth-E).
for name, mu, sd in [("mature", -70, 4), ("partial", -62, 6), ("severe", -52, 6)]:
    s = math.sqrt(sd**2 + 3**2)
    p = stats.norm.cdf((-50 - mu) / s)
    print(name, "analytic P =", round(p, 4), " sign of (R-1)*(Vth-E) does not depend on R>1: identity, not a result")
rng = np.random.default_rng(1)
for name, mu, sd in [("mature", -70, 4), ("partial", -62, 6), ("severe", -52, 6)]:
    v = rng.normal(-50, 3, 200000)
    e = rng.normal(mu, sd, 200000)
    for R in (1.25, 1.5, 2.0, 3.0):
        d = (R - 1) * (v - e)
        print(name, R, "P(d>0)=", round(float((d > 0).mean()), 4), "median gain per unit conductance (mV/nS-equivalent)=", round(float(np.median(d)), 2))

print("\n== B. MDT_06 closed form efficacy g*(Vth-E) at Vth=-50 ==")
for e in (-70, -65, -60, -55, -52, -50, -47):
    print("E_GABA", e, "efficacy per nS", -50 - e)
print("conductance needed to hold efficacy constant relative to -70:", {e: round(20 / (-50 - e), 2) for e in (-65, -60, -55, -52)})

print("\n== C. MDT_06 Finding 4: log-linear mouse-to-human map; P14 PV myelination onset ==")
for A in (18, 24, 30, 36, 42, 48):
    print("A", A, "months -> sqrt(A/2) =", round(math.sqrt(A / 2), 2), "(report: 3.0 ... 4.9; geometric-mean rule with h(P7)=0.5 month)")
# the same map applied to mouse P9 (the one-sentence seizure onset held in LEGEND, ADV-343)
for A in (18, 48):
    h9 = 0.5 * (A / 0.5) ** (math.log(9 / 7) / math.log(28 / 7))
    print("A", A, "mouse P9 maps to human months:", round(h9, 2))

print("\n== D. MDT_09 Gompertz 'myelination window remaining' from the stated calibration (50% at 12 months, ~90% at 48 months) ==")
def gomp_params(t1, f1, t2, f2):
    y1, y2 = math.log(-math.log(f1)), math.log(-math.log(f2))
    c = (y1 - y2) / (t2 - t1)
    lnb = y1 + c * t1
    return math.exp(lnb), c

for (t2, f2) in [(48, 0.90), (36, 0.90), (48, 0.85), (48, 0.95)]:
    b, c = gomp_params(12, 0.5, t2, f2)
    row = {}
    for t in (0.5, 1, 3, 6, 9, 18):
        row[t] = round(1 - math.exp(-b * math.exp(-c * t)), 2)
    print("calibration (12m=0.50,", t2, "m=", f2, ") window remaining at months", row)
print("report prints: 96% at seizure onset, 84% at 3-9 months, 38% at 18 months")

print("\n== E. MDT_09 power: minimum detectable paired dz at 80% power, two-sided alpha 0.05 ==")
for n in (3, 5, 8, 10, 15, 20):
    d = solve_dz(n)
    print("n", n, "min dz", None if d is None else round(d, 2))
print("design effect 1+(20-1)*0.5 =", 1 + 19 * 0.5, " effective units per child 20/10.5 =", round(20 / 10.5, 2), " 8 children ->", round(8 * 20 / 10.5, 1), "units")

print("\n== F. MDT_07 composite score formula, recomputed from the printed table ==")
rows = {"memantine": (1, 2, 2, 2), "lithium": (1, 2, 2, 1), "ethosuximide": (1, 0, 2, 2), "metformin": (0, 1, 1, 1),
        "clemastine": (0, 1, 0, 0.5), "bumetanide": (0, 0, 2, 1), "perampanel": (0, -1, 1, 1.5), "vigabatrin": (0, -2, 2, 2)}
for k, (h, m, a, p) in rows.items():
    print(k, round((2 * h + m) * (0.5 + 0.25 * a) + 0.4 * p, 2))

print("\n== G. Bumetanide hearing counts pooled in MDT_07 (PMID 37690372): 5/37 versus 0/13 ==")
print("5/37 = 3/11 + 2/26 ?", 3 + 2 == 5, 11 + 26 == 37)
for lab, a, b, c, d in [("pooled 5/37 vs 0/13", 5, 32, 0, 13), ("only the randomised pilot 2/26 vs 0/13", 2, 24, 0, 13)]:
    two, one = fisher(a, b, c, d)
    print(lab, "Fisher two-sided p =", round(two, 3), " one-sided p =", round(one, 3))
