"""ADV-605: survival arithmetic for the replication design (exact binomial, standard library only).

Inputs are the benchmark values carried from ADV-120 (RESULT section 2, row R1): at P90 the high-dose
arm is at 0.767 alive (a 1-in-13 grid: 10 of 13), the low-dose arm at 0, the untreated knockout at 0
after 17.1 days. Nothing here is a dose or a titre.

Usage: python3 -I survival_sizing.py
"""
from math import comb


def binom_cdf(k, n, p):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def clopper_pearson_lower(k, n, alpha=0.05):
    """Exact one-sided lower bound at confidence 1-alpha (bisection)."""
    if k == 0:
        return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        # P(X >= k | p=mid) = 1 - cdf(k-1)
        if 1 - binom_cdf(k - 1, n, mid) > alpha:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def fisher_p_one_sided(a, n1, b, n2):
    """P(X >= a) for X ~ Hypergeometric: a of n1 alive in arm 1 versus b of n2 in arm 2."""
    total_alive = a + b
    n = n1 + n2
    return sum(comb(n1, i) * comb(n2, total_alive - i) for i in range(a, min(n1, total_alive) + 1)) / comb(n, total_alive)


print("Exact one-sided 95 percent lower bound on the alive fraction at P90, if the replicate reproduces 10 of 13:")
for n in (13, 20, 26):
    k = round(0.767 * n)
    print(f"  n={n}: {k} alive, lower bound {clopper_pearson_lower(k, n):.3f}")
print("Fisher one-sided, high-dose arm alive against an arm with zero alive at P90:")
for n in (5, 8, 10, 13):
    k = round(0.767 * n)
    print(f"  n={n} per arm, {k} alive of {n} versus 0 of {n}: p={fisher_p_one_sided(k, n, 0, n):.5f}")
print("If the true high-dose alive fraction in the new laboratory were only 0.5, power (one-sided Fisher 0.05, other arm 0) by n:")
import random
random.seed(1)
for n in (10, 13, 20):
    hits = 0
    N = 20000
    for _ in range(N):
        k = sum(random.random() < 0.5 for _ in range(n))
        if fisher_p_one_sided(k, n, 0, n) < 0.05:
            hits += 1
    print(f"  n={n}: power {hits / N:.3f}")
