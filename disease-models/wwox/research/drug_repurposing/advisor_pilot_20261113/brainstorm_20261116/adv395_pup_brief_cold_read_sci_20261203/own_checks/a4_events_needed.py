"""How many untreated-knockout events does the A4 suppression criterion need to be passable?

Criterion of the brief (Section 4): events per pup-day in treated knockouts at most half of untreated
knockouts of A2, with an exact 90 percent interval of the ratio that excludes 1.
Equal exposure (same number of pup-days) is assumed; events are Poisson. Conditional on the total N,
the treated count k is Binomial(N, 0.5) under ratio 1; the exact 90 percent two-sided interval of
the ratio is the Clopper-Pearson interval of k/N mapped to r = p/(1-p). 'Excludes 1' means the upper
Clopper-Pearson bound of p is below 0.5.
Output: for each treated count k, the smallest total N (treated + untreated) at which the criterion is
met (point ratio <= 0.5 and upper bound < 0.5), and the untreated count it implies.
Overdispersion between animals is ignored, so these are floors. Run: python3 -I a4_events_needed.py
"""
import math


def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def cp_upper(k, n, alpha=0.05):
    """one-sided upper 95 percent (two-sided 90 percent) Clopper-Pearson bound for k of n"""
    if k >= n:
        return 1.0
    lo, hi = k / n, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        if binom_cdf(k, n, m) > alpha:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


for k in range(0, 6):
    for n in range(max(1, 2 * k), 400):
        untreated = n - k
        if k <= untreated / 2 and cp_upper(k, n) < 0.5:
            print("treated events", k, "-> smallest total", n, "= untreated", untreated,
                  "(point ratio %.2f, upper bound of the share %.3f)" % (k / untreated, cp_upper(k, n)))
            break
