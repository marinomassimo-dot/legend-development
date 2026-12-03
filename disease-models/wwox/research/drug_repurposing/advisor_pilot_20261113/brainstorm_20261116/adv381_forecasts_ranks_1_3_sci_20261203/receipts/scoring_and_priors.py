#!/usr/bin/env python3
"""ADV-381 own computations behind the forecast sheet (stdlib only).

Part 1: the odds chain for the RNA forecast (control base rate times stated shifts).
Part 2: predictive probability for the slice-panel native-fraction pattern from the one held
        juvenile datum (Mierau 2004, mouse barrel cortex L2/3 pyramidal cells, P13-P15,
        ifenprodil-sensitive share 14 percent, bootstrap 0 to 34 percent, 10 treated and 15 control
        cells; unit: cell; between-cell design; SD recovered in ADV-373 = 21 points, crude).
Part 3: expected Brier score of each forecast against the uniform forecast if my own beliefs are
        true, and the chance that the forecast beats the uniform forecast after n events (simulation).
Part 4: smallest attainable one-sided exact permutation p at the animal level for n per arm.
"""
import math, random


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


print("== Part 1: RNA odds chain ==")
base_k, base_n = 6, 11
odds0 = base_k / (base_n - base_k)
print(f"control odds of aberrant RNA given SpliceAI max < 0.2: {base_k}/{base_n-base_k} = {odds0:.3f} (p = {base_k/base_n:.3f})")
M1, M2 = 0.7, 0.8
print(f"  multiplier {M1}: BDGP mutant acceptor score 0.58 above all four acceptor controls (post hoc, n=4)")
print(f"  multiplier {M2}: ascertainment, controls were tested because they were suspected")
odds = odds0 * M1 * M2
p = odds / (1 + odds)
print(f"odds after both multipliers {odds:.3f} -> p(any aberrant product) = {p:.3f}")
for q in (0.28, 0.787):
    o = q / (1 - q) * M1 * M2
    print(f"  Wilson end {q:.3f} -> {o/(1+o):.3f} after the same multipliers")
print("partition of the aberrant mass: skipping 0.70, cryptic acceptor 0.15, other 0.15")
for name, w in [("skipping", .70), ("cryptic", .15), ("other", .15)]:
    print(f"  {name}: {p*w:.3f}")
print(f"  normal: {1-p:.3f}")

print("\n== Part 2: slice panel, native NAM-sensitive fraction in pyramidal cells ==")
mean, sd_cell, n_t, n_c = 14.0, 21.0, 10, 15
se_old = sd_cell * math.sqrt(1 / n_t + 1 / n_c)
print(f"standard error of the Mierau difference of means with SD 21: {se_old:.1f} points")
for n_new in (10, 18, 30):
    se_new = sd_cell / math.sqrt(n_new)
    for tau in (10, 15, 20, 25):
        sd = math.sqrt(se_old ** 2 + se_new ** 2 + tau ** 2)
        p_low = phi((25 - mean) / sd)
        p_high = 1 - phi((40 - mean) / sd)
        print(f"  new cells {n_new}, between-preparation SD tau {tau}: predictive SD {sd:.1f}; P(est <= 25) = {p_low:.2f}; P(est >= 40) = {p_high:.2f}")

print("\n== Part 3: scoring power ==")
forecasts = {
    "RNA 5-way V/N/S/C/O": ([0.10, 0.54, 0.25, 0.05, 0.06], [0.20] * 5),
    "slice 5-way V/A/B/C/X": ([0.25, 0.37, 0.06, 0.05, 0.27], [0.20] * 5),
    "pup 3-way PRESENT/ABSENT/UNINF": ([0.40, 0.40, 0.20], [1 / 3] * 3),
}


def brier(f, k):
    return sum((f[i] - (1 if i == k else 0)) ** 2 for i in range(len(f)))


def expected_brier(f, truth):
    return sum(t * brier(f, k) for k, t in enumerate(truth))


random.seed(7)
for name, (f, ref) in forecasts.items():
    eb_f = expected_brier(f, f)
    eb_r = expected_brier(ref, f)
    print(f"{name}: expected Brier of the forecast if it is true {eb_f:.3f}; of the uniform forecast {eb_r:.3f}; difference {eb_r-eb_f:.3f}")
    for n in (1, 3, 10, 25, 50):
        wins = 0
        T = 4000
        for _ in range(T):
            d = 0.0
            for _ in range(n):
                u = random.random()
                acc = 0.0
                k = len(f) - 1
                for i, pi in enumerate(f):
                    acc += pi
                    if u <= acc:
                        k = i
                        break
                d += brier(ref, k) - brier(f, k)
            if d > 0:
                wins += 1
        print(f"   n = {n:2d} independent comparable events: P(forecast beats uniform on total Brier) = {wins/T:.2f}")

print("\n== Part 4: smallest one-sided exact permutation p, two groups of n animals ==")
for n in (3, 4, 5, 6):
    tot = math.comb(2 * n, n)
    print(f"  n = {n} per arm: {tot} labelings; smallest one-sided p = {1/tot:.4f}; smallest two-sided p = {2/tot:.4f}")
