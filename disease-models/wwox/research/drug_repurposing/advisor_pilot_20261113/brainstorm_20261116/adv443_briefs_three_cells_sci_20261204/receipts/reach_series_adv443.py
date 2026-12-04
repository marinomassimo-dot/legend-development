#!/usr/bin/env python3
"""ADV-443 own recomputation of the equivalence 'reach' of the pup brief (hypothesis level, research use only).

Question: with a TRUE difference of zero, how often do two one-sided t tests (alpha 0.05 each, pooled variance,
n per arm, df = 2n-2) show equivalence at a margin of delta standard deviations?  Bases:
  KNOWN         : the margin delta*sigma uses the true SD (section 8 of the brief).
  PILOT_INDEP   : margin = delta * s_p, s_p = SD of 10 extra pilot animals (9 df), independent of the study data.
  PILOT_NESTED  : the brief's own rule (section 7 item 3): the pilot is the first 5 pairs of the n per arm, s_p = SD of
                  the 10 pilot values with the genotype ignored (blinded), df 9; the test uses all n per arm.
KNOWN and PILOT_INDEP by numerical integration (own t quantile, no scipy); PILOT_NESTED by Monte Carlo (2e6 reps).
The log-DI figures of section 8 use an ABSOLUTE margin (0.64 log units), so they are KNOWN-basis functions of the true SD.
Run:  python3 -I reach_series_adv443.py [output_file]
"""
import math, sys
import numpy as np


def betacf(a, b, x, itmax=500, eps=3e-16):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    if abs(d) < 1e-300:
        d = 1e-300
    d = 1.0 / d
    h = d
    for m in range(1, itmax + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1e-300 if abs(d) < 1e-300 else d
        c = 1.0 + aa / c
        c = 1e-300 if abs(c) < 1e-300 else c
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1e-300 if abs(d) < 1e-300 else d
        c = 1.0 + aa / c
        c = 1e-300 if abs(c) < 1e-300 else c
        d = 1.0 / d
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
    lbeta = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    bt = math.exp(lbeta + a * math.log(x) + b * math.log(1 - x))
    if x < (a + 1) / (a + b + 2):
        return bt * betacf(a, b, x) / a
    return 1 - bt * betacf(b, a, 1 - x) / b


def t_cdf(x, df):
    z = betai(df / 2.0, 0.5, df / (df + x * x))
    return 1 - 0.5 * z if x > 0 else 0.5 * z


def t_ppf(p, df):
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# sanity against printed table values
for _df, _ref in ((14, 1.7613), (9, 1.8331), (30, 1.6973)):
    assert abs(t_ppf(0.95, _df) - _ref) < 5e-4, (_df, t_ppf(0.95, _df))


def s_grid(df, m):
    s = np.linspace(1e-6, 4.0 if df >= 8 else 5.0, m)
    lg = math.log(2.0) + (df / 2) * math.log(df / 2) - math.lgamma(df / 2)
    dens = np.exp(lg + (df - 1) * np.log(s) - df * s * s / 2)
    w = dens * (s[1] - s[0])
    w /= w.sum()
    return s, w


ERF = np.vectorize(math.erf)


def power_known(n, delta_sd):
    df = 2 * n - 2
    tc = t_ppf(0.95, df)
    c = math.sqrt(2.0 / n)
    s, w = s_grid(df, 20000)
    a = (delta_sd - tc * s * c) / c
    p = np.where(a > 0, ERF(a / math.sqrt(2)), 0.0)
    return float((w * p).sum())


def power_pilot_indep(n, delta_sd, df_p=9):
    df = 2 * n - 2
    tc = t_ppf(0.95, df)
    c = math.sqrt(2.0 / n)
    s, w = s_grid(df, 1500)
    sp, wp = s_grid(df_p, 1500)
    a = (delta_sd * sp[None, :] - tc * s[:, None] * c) / c
    p = np.where(a > 0, ERF((a / math.sqrt(2)).ravel()).reshape(a.shape), 0.0)
    return float((w[:, None] * wp[None, :] * p).sum())


def power_pilot_nested(n, delta_sd, reps=2_000_000, seed=20261204, npilot_pairs=5):
    rng = np.random.default_rng(seed + n)
    df = 2 * n - 2
    tc = t_ppf(0.95, df)
    c = math.sqrt(2.0 / n)
    hits = 0
    done = 0
    chunk = 200_000
    while done < reps:
        k = min(chunk, reps - done)
        x = rng.standard_normal((k, n))
        y = rng.standard_normal((k, n))
        d = x.mean(1) - y.mean(1)
        sp2 = (((x - x.mean(1, keepdims=True)) ** 2).sum(1) + ((y - y.mean(1, keepdims=True)) ** 2).sum(1)) / df
        s = np.sqrt(sp2)
        pil = np.concatenate([x[:, :npilot_pairs], y[:, :npilot_pairs]], axis=1)
        s_p = pil.std(axis=1, ddof=1)
        hits += int((np.abs(d) + tc * s * c < delta_sd * s_p).sum())
        done += k
    return hits / reps


def smallest_n(fn, delta, target=0.80, lo=4, hi=140):
    for n in range(lo, hi):
        v = fn(n, delta)
        if v >= target:
            return n, v
    return None, None


if __name__ == "__main__":
    out = []
    P = out.append
    P("# ADV-443 reach series (true difference zero; two one-sided t tests, alpha 0.05 each)")
    P("# KNOWN and PILOT_INDEP: numerical integration; PILOT_NESTED: Monte Carlo 2e6 reps, seed 20261204+n")
    P("\n## A. Reach at margin 1.0 SD by n per arm")
    P("n_per_arm\tKNOWN\tPILOT_INDEP\tPILOT_NESTED\tsection8_printed\tsection16_printed")
    s8 = {8: 0.23, 12: 0.54, 16: 0.74, 20: 0.86}
    s16 = {8: 0.25, 12: 0.47, 16: 0.63, 20: 0.74, 24: 0.82}
    for n in (8, 10, 12, 16, 20, 24, 32):
        P(f"{n}\t{power_known(n, 1.0):.3f}\t{power_pilot_indep(n, 1.0):.3f}\t{power_pilot_nested(n, 1.0):.3f}\t{s8.get(n, '')}\t{s16.get(n, '')}")
    P("\n## B. Smallest n per arm with reach >= 0.80, by margin (SD units)")
    P("margin_SD\tKNOWN\tPILOT_INDEP\tPILOT_NESTED(MC 6e5)")
    for m in (0.75, 1.0, 1.5):
        nk, pk = smallest_n(power_known, m)
        ni, pi = smallest_n(power_pilot_indep, m)
        nn = None
        for n in range(max(5, ni - 10), ni + 3):
            if power_pilot_nested(n, m, reps=600_000) >= 0.80:
                nn = n
                break
        P(f"{m}\t{nk} ({pk:.3f})\t{ni} ({pi:.3f})\t{nn}")
    P("\n## C. Section 8 log-DI figures: ABSOLUTE margin 0.64 log units, true SD sigma (known-margin basis)")
    P("sigma\tn=8\tn=12\tn=16\tn=20\tsection8_printed_at_8")
    s8d = {0.43: 0.76, 0.64: 0.23, 0.85: 0.04}
    for sg in (0.43, 0.64, 0.85):
        P(f"{sg}\t" + "\t".join(f"{power_known(n, 0.64 / sg):.3f}" for n in (8, 12, 16, 20)) + f"\t{s8d[sg]}")
    txt = "\n".join(out)
    print(txt)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            fh.write(txt + "\n")
