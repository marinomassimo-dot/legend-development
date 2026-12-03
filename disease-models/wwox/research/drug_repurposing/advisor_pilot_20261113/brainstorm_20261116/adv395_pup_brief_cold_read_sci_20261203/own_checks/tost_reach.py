"""Can the ABSENT (equivalence) rule of the brief be met at 8 per arm?  stdlib only.

Two one-sided t tests (TOST), unpaired, n per arm. Margin delta in SD units (R1, R2, R4: delta = 1.0 SD);
for log DI the margin is 0.64 log units, so delta/SD = 0.64 / SD of the per-animal log index.
The brief's own test is an exact permutation test; the t test is the same-size approximation the brief
already uses for its break-even table, so this is a reach check, not a replacement.
Run: python3 -I tost_reach.py
"""
import math
import random


def t_crit(df, p=0.95):
    def pdf(x):
        c = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)
        return c * (1 + x * x / df) ** (-(df + 1) / 2)

    def cdf(x):
        n = 2000
        h = x / n
        s = pdf(0) + pdf(x)
        for i in range(1, n):
            s += (4 if i % 2 else 2) * pdf(i * h)
        return 0.5 + s * h / 3

    lo, hi = 0.0, 10.0
    for _ in range(60):
        m = (lo + hi) / 2
        if cdf(m) < p:
            lo = m
        else:
            hi = m
    return lo


def tost_power(n, delta_over_sd, true_diff_over_sd=0.0, sims=100000, seed=1):
    rnd = random.Random(seed)
    tc = t_crit(2 * n - 2)
    ok = 0
    for _ in range(sims):
        a = [rnd.gauss(0, 1) for _ in range(n)]
        b = [rnd.gauss(true_diff_over_sd, 1) for _ in range(n)]
        ma, mb = sum(a) / n, sum(b) / n
        va = sum((x - ma) ** 2 for x in a) / (n - 1)
        vb = sum((x - mb) ** 2 for x in b) / (n - 1)
        se = math.sqrt((va + vb) / 2) * math.sqrt(2 / n)
        d = mb - ma
        if (d + delta_over_sd) / se > tc and (delta_over_sd - d) / se > tc:
            ok += 1
    return ok / sims


if __name__ == "__main__":
    print("t critical, one-sided 0.05, df=14:", round(t_crit(14), 3))
    for n in (8, 12, 16, 20, 24):
        print("n per arm", n, "| margin 1.0 SD, true difference 0 | TOST power", tost_power(n, 1.0))
    for s in (0.2, 0.3, 0.43, 0.64, 0.85):
        print("log DI SD", s, "| margin/SD", round(0.64 / s, 2), "| n=8 TOST power at true difference 0:", tost_power(8, 0.64 / s))
    tc = t_crit(14)
    print("n=8: at true difference 0 the margin/SD must exceed", round(tc * math.sqrt(2 / 8), 3), "for the median sample to pass")
