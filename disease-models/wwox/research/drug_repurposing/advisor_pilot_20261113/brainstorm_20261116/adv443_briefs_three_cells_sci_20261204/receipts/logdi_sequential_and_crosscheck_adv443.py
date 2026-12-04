#!/usr/bin/env python3
"""ADV-443 part 2 (hypothesis level, research use only).
 (1) Pilot-first sequential release for log DI (absolute margin 0.64 log units): own implementation of the rule printed
     in the ADV-398 sheet (n per arm 8 / 12 / 16 / 20 / 24 / none from m_hat = margin / blinded pilot SD, thresholds
     1.54, 1.23, 1.06, 0.94, 0.86), nested pilot (first 5 pairs of the n), true difference zero, t tests.
 (2) What a 10-animal pilot SD says about the true SD (95 percent interval factors, chi-square 9 df).
 (3) Independent pure-Python re-implementation (random.gauss, different array layout) of the NESTED blind-pilot reach at
     8 and 12 per arm, to confirm the numpy Monte Carlo of reach_series_adv443.py.
Run:  python3 logdi_sequential_and_crosscheck_adv443.py [output_file]
"""
import math, random, sys
import numpy as np
from reach_series_adv443 import t_ppf, s_grid, power_known

THR = [(1.54, 8), (1.23, 12), (1.06, 16), (0.94, 20), (0.86, 24)]


def n_from_mhat(m):
    for thr, n in THR:
        if m >= thr:
            return n
    return None


def sequential(ratio, reps=200_000, seed=4430):
    """ratio = absolute margin / true SD.  Returns P(claim), mean n (all draws, no-claim draws counted at 8), P(no claim possible)."""
    rng = np.random.default_rng(seed)
    tc = {n: t_ppf(0.95, 2 * n - 2) for n in (8, 12, 16, 20, 24)}
    claims = 0
    nsum = 0
    nopossible = 0
    for _ in range(reps):
        # draw the largest sample once; the first n per arm are used (nested)
        x = rng.standard_normal(24)
        y = rng.standard_normal(24)
        sb = np.concatenate([x[:5], y[:5]]).std(ddof=1)
        n = n_from_mhat(ratio / sb)
        if n is None:
            nopossible += 1
            nsum += 8
            continue
        nsum += n
        xx, yy = x[:n], y[:n]
        d = xx.mean() - yy.mean()
        s = math.sqrt((((xx - xx.mean()) ** 2).sum() + ((yy - yy.mean()) ** 2).sum()) / (2 * n - 2))
        if abs(d) + tc[n] * s * math.sqrt(2.0 / n) < ratio:
            claims += 1
    return claims / reps, nsum / reps, nopossible / reps


def pure_python_nested(n, reps=300_000, seed=91):
    random.seed(seed)
    tc = t_ppf(0.95, 2 * n - 2)
    c = math.sqrt(2.0 / n)
    hit = 0
    for _ in range(reps):
        a = [random.gauss(0, 1) for _ in range(n)]
        b = [random.gauss(0, 1) for _ in range(n)]
        d = sum(a) / n - sum(b) / n
        ma, mb = sum(a) / n, sum(b) / n
        s = math.sqrt((sum((v - ma) ** 2 for v in a) + sum((v - mb) ** 2 for v in b)) / (2 * n - 2))
        pil = a[:5] + b[:5]
        mp = sum(pil) / 10
        sp = math.sqrt(sum((v - mp) ** 2 for v in pil) / 9)
        if abs(d) + tc * s * c < sp:
            hit += 1
    return hit / reps


def chi_interval_factors(df=9):
    s, w = s_grid(df, 40000)
    cdf = np.cumsum(w)
    lo = float(s[np.searchsorted(cdf, 0.025)])   # 2.5th percentile of s_hat/sigma
    hi = float(s[np.searchsorted(cdf, 0.975)])
    return lo, hi, 1 / hi, 1 / lo                 # s_hat/sigma percentiles, then sigma/s_hat interval factors


if __name__ == "__main__":
    out = []
    P = out.append
    P("# ADV-443 part 2")
    P("\n## 1. Sequential release for log DI (absolute margin 0.64): own implementation; sheet values of ADV-398 in the last columns for validation")
    P("margin/SD\tP(claim)\tmean n\tP(no claim possible)\tfixed8 P(claim)\tADV-398 sheet: P(claim) / mean n / P(no claim)")
    sheet = {0.75: "0.195 / 11.9 / 0.65", 1.0: "0.624 / 15.0 / 0.20", 1.25: "0.848 / 13.3 / 0.02", 1.5: "0.918 / 10.7 / 0.00", 2.0: "0.981 / 8.4 / 0.00"}
    for r in (0.75, 1.0, 1.25, 1.5, 2.0):
        pc, mn, npc = sequential(r)
        P(f"{r}\t{pc:.3f}\t{mn:.1f}\t{npc:.2f}\t{power_known(8, r):.3f}\t{sheet[r]}")
    P("\nLog-DI true SD 0.43 / 0.64 / 0.85 correspond to margin/SD = 1.488 / 1.000 / 0.753:")
    for sg in (0.43, 0.64, 0.85):
        pc, mn, npc = sequential(0.64 / sg)
        P(f"sigma {sg}: P(claim) {pc:.3f}, mean n {mn:.1f}, P(no claim possible) {npc:.2f}; fixed 8: {power_known(8, 0.64 / sg):.3f}; fixed 16: {power_known(16, 0.64 / sg):.3f}")
    lo, hi, flo, fhi = chi_interval_factors()
    P("\n## 2. What a 10-animal pilot SD (9 df) says about the true SD")
    P(f"s_hat/sigma 2.5th and 97.5th percentile: {lo:.3f}, {hi:.3f}; so the true SD lies between {flo:.3f} and {fhi:.3f} times the pilot SD (95 percent interval)")
    for s_b in (0.43, 0.64, 0.85):
        lo_s, hi_s = s_b * flo, s_b * fhi
        P(f"pilot SD {s_b}: true SD in [{lo_s:.2f}, {hi_s:.2f}]; fixed-8 reach at the two ends {power_known(8, 0.64 / lo_s):.3f} and {power_known(8, 0.64 / hi_s):.3f}")
    P("\n## 3. Independent pure-Python check of the NESTED blind-pilot reach (margin 1.0 SD; numpy MC value in brackets)")
    P(f"n=8: {pure_python_nested(8):.3f}  (0.163)")
    P(f"n=12: {pure_python_nested(12):.3f}  (0.467)")
    txt = "\n".join(out)
    print(txt)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(txt + "\n")
