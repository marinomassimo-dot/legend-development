import numpy as np
from math import comb, log, sqrt, erfc, lgamma
X = np.linspace(1e-6, 60, 40001)
# erfc via numpy-only approximation avoided: use math.erfc through a lookup table
Z = np.linspace(-12, 12, 48001)
ERFC = np.array([0.5 * erfc(z / sqrt(2)) for z in Z])  # standard normal sf


def nsf(z):
    return np.interp(z, Z, ERFC)


def sf(t, df, nc):
    lg = (df / 2 - 1) * np.log(X) - X / 2 - (df / 2) * np.log(2) - lgamma(df / 2)
    return np.trapezoid(np.exp(lg) * nsf(t * np.sqrt(X / df) - nc), X)


def tq(df, p):
    lo, hi = 0, 20
    for _ in range(40):
        m = (lo + hi) / 2
        if 1 - sf(m, df, 0) < p:
            lo = m
        else:
            hi = m
    return lo


def power2(dd, k):
    df = 2 * k - 2
    tc = tq(df, 0.975)
    nc = dd * sqrt(k / 2)
    return sf(tc, df, nc) + 1 - sf(-tc, df, nc)


D = {}
for k in (3, 4, 5, 6, 8):
    lo, hi = 0.5, 6
    for _ in range(30):
        m = (lo + hi) / 2
        if power2(m, k) < 0.8:
            lo = m
        else:
            hi = m
    D[k] = lo
    print('d', k, round(lo, 3))
for k in (4, 6, 8):
    print(k, [round(log(f) / D[k], 3) for f in (1.5, 2, 2.14, 2.4, 3)])
print(2 / comb(8, 4), 2 / comb(6, 3))


# Q2 reach: lower one-sided 95% bound of ratio above 0.8, true 0.92; k per cell, ratio of two cells
def reach(sig, k):
    # sigma = SD of the log ratio per animal; mean of k -> se = sig/sqrt(k), df = k-1 (one-sample reading)
    df = k - 1
    tc = tq(df, 0.95)
    nc = (log(0.92) - log(0.8)) / (sig / sqrt(k))
    return sf(tc, df, nc)


for sig in (0.05, 0.08, 0.10, 0.15, 0.20):
    print('Q2 k=4 one-sample df=k-1', sig, round(reach(sig, 4), 3))


def reach2(sig, k):
    # sigma = SD of log ratio; two independent cells (cerebellum, cortex are same animal) -> treat as per-animal log ratio, df=k-1
    return reach(sig, k)


for k in (4, 6, 8):
    lo, hi = 0.02, 0.5
    for _ in range(30):
        m = (lo + hi) / 2
        if reach(m, k) > 0.8:
            lo = m
        else:
            hi = m
    print('sigma for reach .8, k', k, round(lo, 3))
for k in (4, 6, 8):
    print('conj4', k, [round(reach(s_, k) ** 4, 2) for s_ in (0.05, 0.08, 0.10, 0.15)], 'conj5', [round(reach(s_, k) ** 5, 2) for s_ in (0.05, 0.08, 0.10, 0.15)])
# pooled alternative: 4k animals, 4(k-1) df -> pooled mean over 4 ages, se = sig/sqrt(4k)
for sig in (0.15, 0.20):
    df = 4 * (4 - 1)
    tc = tq(df, 0.95)
    nc = (log(0.92) - log(0.8)) / (sig / sqrt(16))
    print('pooled k=4 df=12', sig, round(sf(tc, df, nc), 3))
# Q1 reach: true 0.13 upper bound below 0.5, k=4 one-sample df=3
for tr, sigs in ((0.13, (0.6,)), (0.3, (0.2, 0.4, 0.6))):
    for sig in sigs:
        df = 3
        tc = tq(df, 0.95)
        nc = (log(0.5) - log(tr)) / (sig / 2)
        print('Q1', tr, sig, round(sf(tc, df, nc), 3))
