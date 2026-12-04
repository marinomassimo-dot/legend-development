#!/usr/bin/env python3
"""ADV-461: smallest k per row basis (16, 21, 28, 35 rows) and spread, for the re-pointing of A1 Section A6 to brief v1.3 Table 3.
usage: python3 -I recompute_k_rows_v1_3.py
The quadrature functions are those of the ADV-458 recompute script (copied, not imported: that script prints on import).
Model of A1: one row reached if the one-sided 95 percent t lower bound of the mean log ratio over k runs is at least ln M, M = 0.80,
true ratio 1.00, per-run SD s of the log ratio; rows independent (product of one-row reach)."""
import math
import re
import sys


def lgam(x):
    return math.lgamma(x)


def t_pdf(x, df):
    return math.exp(lgam((df + 1) / 2) - lgam(df / 2)) / math.sqrt(df * math.pi) * (1 + x * x / df) ** (-(df + 1) / 2)


def t_cdf(x, df):                      # Simpson on [0, |x|]
    n = 4000
    h = abs(x) / n
    s = t_pdf(0, df) + t_pdf(abs(x), df)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * t_pdf(i * h, df)
    half = s * h / 3
    return 0.5 + half if x >= 0 else 0.5 - half


def t_crit(df, p=0.95):
    lo, hi = 0.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def phi_upper(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


def one_row(k, sd, M=0.80):
    df = k - 1
    t = t_crit(df)
    a = math.sqrt(k) * math.log(M) / sd           # P(Z >= a + t*sqrt(W/df)), W ~ chi2(df)
    # integrate over W with Simpson on a transformed grid
    def f(w):
        if w <= 0:
            return 0.0
        logpdf = (df / 2 - 1) * math.log(w) - w / 2 - (df / 2) * math.log(2) - lgam(df / 2)
        return math.exp(logpdf) * phi_upper(a + t * math.sqrt(w / df))
    top = 60.0
    n = 12000
    h = top / n
    s = f(1e-12) + f(top)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * f(i * h)
    return s * h / 3



print("t critical one-sided 95 percent:", {df: round(t_crit(df), 4) for df in range(2, 8)})
print("check against brief v1.3 Table 2 printed cells: k=3 sd .08 0.902; k=3 sd .10 0.782; k=4 sd .10 0.950; k=6 sd .15 0.928:",
      round(one_row(3, .08), 3), round(one_row(3, .10), 3), round(one_row(4, .10), 3), round(one_row(6, .15), 3))
SDS = [0.06, 0.08, 0.10, 0.12, 0.15]
for n in (16, 21, 28, 35):
    row = []
    for sd in SDS:
        got = None
        for k in range(3, 9):
            if one_row(k, sd) ** n >= 0.80:
                got = k
                break
        row.append(got if got else "above 8")
    print(f"rows {n}: smallest k at sd {SDS} -> {row}")
print("brief v1.3 Table 3 printed (35 rows): 4, 5, 6, 7, above 8; (28): 4, 5, 6, 7, above 8; (21): 4, 4, 5, 7, above 8")
print("35 rows, sd 0.06, k=3 product (printed 0.54):", round(one_row(3, .06) ** 35, 2), "; sd 0.08 k=4 (printed 0.75):", round(one_row(4, .08) ** 35, 2),
      "; sd 0.10 k=5 (0.72):", round(one_row(5, .10) ** 35, 2), "; sd 0.12 k=6 (0.62), k=7 (0.87):", round(one_row(6, .12) ** 35, 2), round(one_row(7, .12) ** 35, 2), "; sd 0.15 k=8 (0.55):", round(one_row(8, .15) ** 35, 2))
