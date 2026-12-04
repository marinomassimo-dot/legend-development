#!/usr/bin/env python3 -I
"""ADV-411: sensitivity of set B to the literal-rule calls (rat control I5, layer thickness I4, Gabrg2 I3, KCC2 merge).
Counts are deficit d, none n, opposite o, mixed m, altered-other a."""
from math import comb


def cdf(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k + 1))


def bis(f, lo=0.0, hi=1.0):
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m):
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def cp(k, n):
    lo = 0.0 if k == 0 else bis(lambda p: (1 - cdf(k - 1, n, p)) < 0.025)
    hi = 1.0 if k == n else bis(lambda p: cdf(k, n, p) > 0.025)
    return lo, hi


def f(k, n):
    lo, hi = cp(k, n)
    return f"{k}/{n} = {k/n:.3f} [{lo:.3f}, {hi:.3f}]"


base = dict(d=2, n=3, o=0, m=1, a=4)  # set B: 10 cells


def add(b, **kw):
    r = dict(b)
    for k, v in kw.items():
        r[k] += v
    return r


V = {
    "B (base, literal rule)": base,
    "B + rat oligo (strain-matched control accepted)": add(base, n=1),
    "B + layer thickness (tissue morphology accepted)": add(base, n=1),
    "B + pS6 (age accepted)": add(base, a=1),
    "B - Gabrg2 (two cells; ADV-409 reading)": add(base, d=-1, a=-1),
    "B - Gabrg2 + rat + layer thickness (lowest)": add(base, d=-1, a=-1, n=2),
    "B with KCC2 as deficit (ADV-409 abstract reading of that cell)": add(base, d=1, m=-1),
}
for k, v in V.items():
    cells = sum(v.values())
    dn = v["d"] + v["n"] + v["o"] + v["m"]
    print(f"{k}: cells {cells}; direction lower {f(v['d'], dn)}; upper {f(v['d'] + v['m'], dn)}; "
          f"any-difference {f(v['d'] + v['o'] + v['a'], cells)}")
