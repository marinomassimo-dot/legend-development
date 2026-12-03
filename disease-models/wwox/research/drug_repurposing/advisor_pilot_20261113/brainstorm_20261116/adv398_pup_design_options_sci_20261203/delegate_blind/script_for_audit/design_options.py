#!/usr/bin/env python3
"""ADV-398 design-options arithmetic for the rank-3 pup brief (v1.1).  Python 3 + numpy only.

Run:  python3 -I design_options.py          (about 1 to 3 minutes; prints everything the sheet uses)
Hypothesis level.  No drug amount anywhere.  No standard deviation is invented: every effect and margin is
expressed in units of the within-group SD (sigma = 1) or, for the log differentiation index, with the
SDs the brief itself names as break-even values.  Scenario values are labelled SCENARIO.

Inputs taken from the brief (v1.1) and ADV-390 / ADV-395 receipts, nothing else:
  * 7 pups per litter, 1/4 knockouts in the conditional cross -> 1.75 knockouts per litter
  * arms A1..A4, S1 sizes (8 knockouts + 8 controls per tissue arm; S1 8 + 4)
  * equivalence margin: standardised 1.0 SD for R1, R2, R4; 0.64 log units for log DI (half of the P17 effect)
  * alpha: 0.05 one-sided per test; PRESENT legs use 0.0125 (the smallest Holm threshold for four questions)
  * pilot: first 5 pairs, blinded pooled SD of the 10 animals (9 d.f.)
  * A4 window P9 to harvest at P12 = 3 days; suppression criterion = ratio of events per pup-day <= 0.5 and
    exact (Clopper-Pearson, conditional binomial) one-sided 95 % bound of the treated share below the null share
All tests are t tests (same size as the brief's exact permutation tests; the brief already uses t for its
break-even table).  Exact powers are by numerical integration over the chi-square distribution of the SD estimate.
"""
import math
from functools import lru_cache
import numpy as np

SEED = 398
_erf = np.vectorize(math.erf)


def Phi(x):
    return 0.5 * (1.0 + _erf(np.asarray(x, dtype=float) / math.sqrt(2.0)))


# ---------------------------------------------------------------- t machinery (as in ADV-390 design_table.py)
def betacf(a, b, x, itmax=500, eps=3e-16):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
    h = d
    for m in range(1, itmax + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1.0 + aa / c
        c = c if abs(c) > 1e-300 else 1e-300
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > 1e-300 else 1e-300)
        c = 1.0 + aa / c
        c = c if abs(c) > 1e-300 else 1e-300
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
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    if x < (a + 1) / (a + b + 2):
        return math.exp(lbt) * betacf(a, b, x) / a
    return 1 - math.exp(lbt) * betacf(b, a, 1 - x) / b


def t_cdf(t, nu):
    p = 0.5 * betai(nu / 2.0, 0.5, nu / (nu + t * t))
    return 1 - p if t > 0 else p


@lru_cache(maxsize=None)
def tq(p, nu):
    """quantile of Student t with nu d.f. (nu may be fractional)"""
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_cdf(mid, nu) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


@lru_cache(maxsize=None)
def chi_grid(nu, npts=40001):
    """weights over s = sqrt(chi2/nu) for integrating a function of the SD estimate (sigma = 1)"""
    vmax = nu + 40 * math.sqrt(2 * nu) + 80
    v = np.linspace(1e-9, vmax, npts)
    w = np.exp((nu / 2 - 1) * np.log(v) - v / 2 - (nu / 2) * math.log(2) - math.lgamma(nu / 2))
    w = w / np.trapezoid(w, v)
    return v, w, np.sqrt(v / nu)


def e_over_s(nu, f):
    v, w, s = chi_grid(nu)
    return float(np.trapezoid(w * f(s), v))


def sup_power(var, nu, theta, alpha=0.05):
    """one-sided test: P(estimate / (s sqrt(var)) > t_{1-alpha, nu}); estimate ~ N(theta, var), sigma = 1"""
    tc = tq(1 - alpha, nu)
    sv = math.sqrt(var)
    return e_over_s(nu, lambda s: 1.0 - Phi((tc * s * sv - theta) / sv))


def tost_power(var, nu, delta, theta=0.0, alpha=0.05):
    """two one-sided tests against -delta and +delta; estimate ~ N(theta, var); sigma = 1"""
    tc = tq(1 - alpha, nu)
    sv = math.sqrt(var)

    def f(s):
        w_ = delta - tc * s * sv
        p = Phi((w_ - theta) / sv) - Phi((-w_ - theta) / sv)
        return np.where(w_ > 0, p, 0.0)

    return e_over_s(nu, f)


def tost_unpaired(n, delta, theta=0.0):
    return tost_power(2.0 / n, 2 * n - 2, delta, theta)


def min_n(delta, target, nmax=400):
    for n in range(3, nmax):
        if tost_unpaired(n, delta) >= target:
            return n
    return None


def min_margin(n, target=0.80):
    """smallest margin (SD units) at which TOST at zero true difference reaches `target` with n per arm"""
    lo, hi = 0.3, 6.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if tost_unpaired(n, mid) < target:
            lo = mid
        else:
            hi = mid
    return hi


def out_header(P, t):
    P("")
    P("=" * 100)
    P(t)
    P("=" * 100)


def main():
    o = []
    P = o.append
    rng = np.random.default_rng(SEED)

    # ======================================================================== G1
    out_header(P, "G1  Reach of ABSENT: exact power of two one-sided t tests (TOST), unpaired, n per arm, true difference 0, alpha 0.05 each")
    P("Margin in SD units of the within-group SD (the brief's standardised margin is 1.0 in units of the blinded pooled pilot SD).")
    ns = (5, 8, 10, 12, 16, 20, 24, 32, 40)
    margins = (0.75, 1.0, 1.5)
    P("   n/arm  " + "  ".join(f"margin {m:4.2f}" for m in margins))
    for n in ns:
        P(f"   {n:4d}   " + "  ".join(f"   {tost_unpaired(n, m):6.3f}  " for m in margins))
    P("Smallest n per arm reaching power 0.80 / 0.90 (exact, true difference 0):")
    for m in margins:
        P(f"   margin {m:4.2f} SD: n(0.80) = {min_n(m, 0.80)}, n(0.90) = {min_n(m, 0.90)}")
    P("Smallest margin (SD units) at which n per arm reaches power 0.80:")
    P("   " + ", ".join(f"n={n}: {min_margin(n):.3f}" for n in (8, 12, 16, 20, 24)))
    P("Sensitivity to a non-zero true difference, margin 1.0 SD (power of the equivalence claim):")
    P("   n/arm   theta=0   theta=0.25  theta=0.5")
    for n in (8, 16, 20):
        P(f"   {n:4d}   " + "  ".join(f"{tost_unpaired(n, 1.0, th):8.3f}" for th in (0.0, 0.25, 0.5)))
    P("Cross-check by simulation (200,000 draws, seed %d), margin 1.0 SD, true difference 0:" % SEED)
    for n in (8, 12, 16, 20):
        reps = 200000
        a = rng.standard_normal((reps, n))
        b = rng.standard_normal((reps, n))
        d = b.mean(1) - a.mean(1)
        s2 = (a.var(1, ddof=1) + b.var(1, ddof=1)) / 2
        se = np.sqrt(s2 * 2.0 / n)
        tc = tq(0.95, 2 * n - 2)
        ok = ((d + 1.0) / se > tc) & ((1.0 - d) / se > tc)
        P(f"   n={n:2d}: simulated {ok.mean():.4f}, exact {tost_unpaired(n, 1.0):.4f}")
    P("For log DI (margin 0.64 log units), n = 8 per arm, true difference 0, exact power by the SD of the per-animal log index")
    P("   (0.43 / 0.64 / 0.85 are the brief's own break-even SDs, not estimates of the spread):")
    for sd in (0.43, 0.64, 0.85):
        P(f"   SD {sd:4.2f}: margin/SD = {0.64/sd:4.2f}: " + ", ".join(f"n={n}: {tost_unpaired(n, 0.64/sd):.3f}" for n in (8, 12, 16, 20)))
    P("Smallest n per arm for power 0.80 at the log DI margin 0.64:  " + ", ".join(f"SD {sd}: {min_n(0.64/sd, 0.80)}" for sd in (0.43, 0.64, 0.85)))

    # -- costs of the options
    out_header(P, "G1 options: animals and litters of Stage 1 if arms A1 and A2 go to n per arm (A3 8, A4 8 + 8 controls, S1 8 + 4 unchanged)")
    P("   conditional cross, 1.75 knockouts per litter of 7 (litters rounded up to whole litters)")
    P("   A1=A2    knockouts  controls  animals  litters   extra animals vs baseline  extra litters")
    base = None
    for n in (8, 12, 16, 20, 24):
        ko = 2 * n + 8 + 8 + 8
        ct = 2 * n + 8 + 8 + 4
        lit = math.ceil(ko / 1.75)
        if base is None:
            base = (ko + ct, lit)
        P(f"   {n:4d}      {ko:5d}     {ct:5d}     {ko+ct:4d}    {lit:4d}        {ko+ct-base[0]:5d}               {lit-base[1]:4d}")

    # -- sequential option
    out_header(P, "G1 sequential option: pilot of the first 5 pairs fixes the blinded pooled SD (10 animals, 9 d.f.), then a stated rule on n")
    cand = (8, 12, 16, 20, 24)
    thr = {n: min_margin(n) for n in cand}
    P("Decision rule (computed): let m_hat = (absolute margin fixed by the laboratory before unblinding) / (blinded pooled SD of the pilot).")
    P("   n per arm is the smallest of 8, 12, 16, 20, 24 whose exact TOST power at true difference 0 and margin m_hat is at least 0.80:")
    prev = None
    for n in cand:
        P(f"   n = {n:2d} if m_hat >= {thr[n]:.3f}" + (f" and < {prev:.3f}" if prev else ""))
        prev = thr[n]
    P(f"   m_hat < {thr[24]:.3f}: no equivalence claim for that readout (it can be PRESENT or NOT SHOWN, never ABSENT); n stays 8.")
    P("Operating characteristics by simulation (seed %d, 200,000 draws per row; pilot = first 5 per arm, final analysis uses the first n per arm," % SEED)
    P("including the pilot animals; the final TOST uses the final within-group SD; true sigma = 1, so the true margin m0 = absolute margin):")
    P("   m0    P(n=8) P(12) P(16) P(20) P(24) P(no-claim)  mean n/arm(excl.no-claim)  P(ABSENT shown)   fixed-8   fixed-16  fixed-20  fixed-24   mean n/arm(all, no-claim = 8)  fixed n = round(mean): power")
    thr_arr = np.array([thr[n] for n in cand])
    for m0 in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0):
        reps = 200000
        nmax = 24
        a = rng.standard_normal((reps, nmax))
        b = rng.standard_normal((reps, nmax))
        pil = np.concatenate([a[:, :5], b[:, :5]], axis=1)
        sb = pil.std(axis=1, ddof=1)
        mh = m0 / sb
        # chosen index: smallest n with mh >= thr[n]  (thr decreasing in n)
        chosen = np.full(reps, -1)
        for i, n in enumerate(cand):
            sel = (mh >= thr[n]) & (chosen == -1)
            chosen[sel] = i
        nsel = np.where(chosen >= 0, np.array(cand)[np.maximum(chosen, 0)], 8)
        passed = np.zeros(reps, dtype=bool)
        for i, n in enumerate(cand):
            sel = chosen == i
            if not sel.any():
                continue
            x = a[sel, :n]
            y = b[sel, :n]
            d = y.mean(1) - x.mean(1)
            s2 = (x.var(1, ddof=1) + y.var(1, ddof=1)) / 2
            se = np.sqrt(s2 * 2.0 / n)
            tc = tq(0.95, 2 * n - 2)
            passed[sel] = ((d + m0) / se > tc) & ((m0 - d) / se > tc)
        probs = [(chosen == i).mean() for i in range(len(cand))]
        noc = (chosen == -1).mean()
        mean_n = nsel[chosen >= 0].mean() if (chosen >= 0).any() else float("nan")
        fixed = "  ".join(f"{tost_unpaired(n, m0):7.3f} " for n in (8, 16, 20, 24))
        mean_all = float(nsel.mean())
        nm = int(round(mean_all))
        P(f"   {m0:4.2f}  " + " ".join(f"{p:5.3f}" for p in probs) + f"   {noc:6.3f}        {mean_n:6.2f}                {passed.mean():6.3f}      {fixed}   {mean_all:6.2f}                     n={nm}: {tost_unpaired(nm, m0):.3f}")
    P("Type I error check of the rule: true difference exactly at the margin (H0 boundary), P(ABSENT claimed) should be <= 0.05:")
    for m0 in (1.0, 1.5):
        reps = 200000
        nmax = 24
        a = rng.standard_normal((reps, nmax))
        b = rng.standard_normal((reps, nmax)) + m0
        pil = np.concatenate([a[:, :5], b[:, :5]], axis=1)
        sb = pil.std(axis=1, ddof=1)       # blinded: includes the true difference, so it errs high
        mh = m0 / sb
        chosen = np.full(reps, -1)
        for i, n in enumerate(cand):
            sel = (mh >= thr[n]) & (chosen == -1)
            chosen[sel] = i
        passed = np.zeros(reps, dtype=bool)
        for i, n in enumerate(cand):
            sel = chosen == i
            x = a[sel, :n]
            y = b[sel, :n]
            d = y.mean(1) - x.mean(1)
            s2 = (x.var(1, ddof=1) + y.var(1, ddof=1)) / 2
            se = np.sqrt(s2 * 2.0 / n)
            tc = tq(0.95, 2 * n - 2)
            passed[sel] = ((d + m0) / se > tc) & ((m0 - d) / se > tc)
        P(f"   margin {m0:3.1f} SD, true difference = {m0:3.1f}: P(claim) = {passed.mean():.4f}")

    out_header(P, "G1 standardised margin: the brief fixes the margin as 1.0 x the blinded pooled SD of the pilot (so m_hat is 1.0 by construction)")
    P("The realised margin in true-SD units is s_b / sigma, where s_b is the pilot SD (9 d.f.).  Power of the equivalence claim at true difference 0,")
    P("averaged exactly over the distribution of s_b (50-point midpoint quantile grid of the chi distribution), by final n per arm:")
    vg, wg, sg = chi_grid(9, 20001)
    cdf = np.cumsum(wg * np.gradient(vg))
    cdf = cdf / cdf[-1]
    qs = (np.arange(200) + 0.5) / 200
    sb_vals = np.array([sg[np.searchsorted(cdf, q_)] for q_ in qs])
    P("   quantiles of s_b / sigma: 5 %% %.2f, 25 %% %.2f, 50 %% %.2f, 75 %% %.2f, 95 %% %.2f" % tuple(np.quantile(sb_vals, [0.05, 0.25, 0.5, 0.75, 0.95])))
    for n in (8, 12, 16, 20, 24, 32):
        pw = np.mean([tost_unpaired(n, float(sv)) for sv in sb_vals[::4]])
        P(f"   n = {n:2d}: fixed-margin-at-1.0 power {tost_unpaired(n, 1.0):.3f};  averaged over the pilot SD error {pw:.3f}")

    # ======================================================================== G2
    out_header(P, "G2  Arm A4: litters and animals per route (7 pups per litter, 1/4 knockouts: knockouts per litter ~ Binomial(7, 0.25))")
    q = 1 - 0.75 ** 7
    P(f"   chance a litter has at least one knockout: {q:.3f}")

    def binom_sf_ge(k, n, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))

    P("   number of litters L needed so that at least k litters have a knockout, with probability 0.5 / 0.8 / 0.9:")
    for k in (5, 7, 8, 10):
        res = []
        for pr in (0.5, 0.8, 0.9):
            L = next(L for L in range(k, 80) if binom_sf_ge(k, L, q) >= pr)
            res.append(L)
        P(f"      k = {k:2d} litters with a knockout: L = {res[0]}, {res[1]}, {res[2]}")
    P("   number of litters needed so that at least K knockouts are obtained, with probability 0.5 / 0.8 / 0.9 (K total knockouts ~ Binomial(7L, 0.25)):")
    for K in (8, 16):
        res = []
        for pr in (0.5, 0.8, 0.9):
            L = next(L for L in range(1, 80) if binom_sf_ge(K, 7 * L, 0.25) >= pr)
            res.append(L)
        P(f"      K = {K:2d} knockouts: L = {res[0]}, {res[1]}, {res[2]}   (mean-based, 1.75 per litter: {math.ceil(K/1.75)})")
    P("")
    P("Route table (A4 = 8 knockouts + 8 treated controls harvested at P12; A2 untreated comparator 8 + 8 exists in Stage 1):")
    P("   route                         extra animals   litters for A4                      treatment unit           suppression comparator")
    P("   per-pup, own litters             16           5 (mean; 8 KO)                       animal, within litter    A2 untreated knockouts, 24 pup-days")
    P("   per-pup, shared with A2          16           10 litters carry A2 + A4 (16 KO)      animal, within litter    same litters, within-litter allocation")
    L7 = [next(L for L in range(7, 80) if binom_sf_ge(7, L, q) >= pr) for pr in (0.8, 0.9)]
    P(f"   dam treated                      16 or more   {L7[0]} (80 %) to {L7[1]} (90 %) litters give 7 litters with a knockout    litter                   A2 untreated litters; treatment varies only between litters")
    P("   no-suppression satellite          0           0 extra                             none                     none: the table rows that need A4 stay unreachable")
    P("")
    P("Design effect when the litter is the treatment unit (dam route).  ASSUMPTION: intra-litter correlation rho 0.1 to 0.5, none printed anywhere; DE = 1 + (m - 1) rho;")
    P("m = harvested animals per litter in A4.  Effective animals per arm = 8 / DE.  Smallest standardised difference with power 0.80 (two-sided 0.05 t test, unpaired,")
    P("fractional d.f. = 2 k_eff - 2, exact noncentral t by integration; compare 1.507 at 8 real animals per arm in ADV-390):")

    def mdd(keff):
        nu = 2 * keff - 2
        lo, hi = 0.0, 15.0
        for _ in range(50):
            mid = (lo + hi) / 2
            tc = tq(0.975, nu)
            sv = math.sqrt(2.0 / keff)
            p = e_over_s(nu, lambda s: 1 - Phi((tc * s * sv - mid) / sv) + Phi((-tc * s * sv - mid) / sv))
            if p < 0.80:
                lo = mid
            else:
                hi = mid
        return hi

    P("   m (animals/litter)  rho    DE    k_eff   min detectable d")
    for m in (3.2, 2.0, 1.6):
        for rho in (0.1, 0.3, 0.5):
            de = 1 + (m - 1) * rho
            keff = 8 / de
            P(f"   {m:5.1f}              {rho:3.1f}   {de:5.2f}  {keff:5.2f}    {mdd(keff):6.3f}")
    P("   (m = 3.2: 16 animals in 5 litters; m = 2.0: 16 animals in 8 litters; m = 1.6: 16 animals in 10 litters.  Baseline 8 per arm independent animals: " + f"{mdd(8.0):.3f})")
    P("   Exact permutation floors with litters as units (smallest one-sided p): unpaired L per group = 5: %.4f, 7: %.5f; litter-matched sign flip L pairs = 5: %.4f, 7: %.4f"
      % (1 / math.comb(10, 5), 1 / math.comb(14, 7), 1 / 2 ** 5, 1 / 2 ** 7))

    # -- suppression criterion
    out_header(P, "G2  Suppression criterion: which untreated event rate makes the criterion checkable (events per pup-day, P9 to P12 = 3 days)")
    P("Criterion (brief Section 4): treated events per pup-day <= half the untreated, and the exact one-sided 95 % (two-sided 90 %) interval of the ratio excludes 1.")
    P("Conditional on the total N of events, the treated count k ~ Binomial(N, p0) with p0 = Tt / (Tt + Tu); pass if k/Tt <= 0.5 u/Tu and the Clopper-Pearson")
    P("upper 95 % bound of k/N is below p0.  Poisson events, no between-animal overdispersion (so the numbers are floors).")

    def binom_cdf(k, n, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))

    @lru_cache(maxsize=None)
    def cp_upper(k, n):
        if k >= n:
            return 1.0
        lo, hi = k / n, 1.0
        for _ in range(60):
            m = (lo + hi) / 2
            if binom_cdf(k, n, m) > 0.05:
                lo = m
            else:
                hi = m
        return (lo + hi) / 2

    def pass_table(Tt, Tu, kmax=40, umax=160):
        p0 = Tt / (Tt + Tu)
        ok = np.zeros((kmax + 1, umax + 1), dtype=bool)
        for k in range(kmax + 1):
            for u in range(umax + 1):
                N = k + u
                if N == 0:
                    continue
                if (k / Tt) <= 0.5 * (u / Tu) and cp_upper(k, N) < p0:
                    ok[k, u] = True
        return ok

    def poisson_pmf(mu, kmax):
        k = np.arange(kmax + 1)
        return np.exp(-mu + k * math.log(mu) - np.array([math.lgamma(i + 1) for i in k])) if mu > 0 else (k == 0).astype(float)

    def pass_prob(tab, mu_t, mu_u):
        kmax, umax = tab.shape[0] - 1, tab.shape[1] - 1
        pt = poisson_pmf(mu_t, kmax) if mu_t > 0 else (np.arange(kmax + 1) == 0).astype(float)
        pu = poisson_pmf(mu_u, umax)
        return float(pt @ tab.astype(float) @ pu)

    for label, Tu in (("untreated A2 knockouts only: 8 x 3 = 24 pup-days", 24.0), ("A2 + S1 untreated knockouts pooled: 16 x 3 = 48 pup-days (an option, not in the brief)", 48.0)):
        Tt = 24.0
        tab = pass_table(Tt, Tu)
        P(f"\n   {label}; treated 8 x 3 = 24 pup-days")
        # smallest events table at this exposure ratio
        mins = []
        for k in range(0, 4):
            u = next((u for u in range(0, 161) if tab[k, u]), None)
            mins.append((k, u))
        P("   minimum untreated events for the criterion, by treated events: " + ", ".join(f"{k} treated -> {u}" for k, u in mins))
        P("   untreated rate (events per pup-day) at which P(criterion met) first reaches 0.50 / 0.80 / 0.90, by true suppression r = treated rate / untreated rate;")
        P("   and the expected number of untreated events and of events per untreated knockout over the 3-day window at that rate:")
        for r in (0.0, 0.25, 0.5):
            res = []
            for target in (0.5, 0.8, 0.9):
                lam_found = None
                for lam in np.arange(0.01, 4.0, 0.005):
                    if pass_prob(tab, r * lam * Tt, lam * Tu) >= target:
                        lam_found = float(lam)
                        break
                res.append(lam_found)
            mx = max(pass_prob(tab, r * lam * Tt, lam * Tu) for lam in np.arange(0.05, 4.0, 0.05))
            txt = []
            for target, lam in zip((0.5, 0.8, 0.9), res):
                if lam is None:
                    txt.append(f"P>={target}: not reached (max over rates {mx:.3f})")
                else:
                    txt.append(f"P>={target}: lambda={lam:.3f} (E untreated events {lam*Tu:5.1f}; per knockout {lam*3:4.2f})")
            P(f"      r = {r:4.2f}:  " + "; ".join(txt))
        P("   P(criterion met) for chosen rates (r = 0 / 0.25):")
        for lam in (0.1, 0.21, 0.3, 0.4, 0.5, 0.75, 1.0):
            P(f"      lambda = {lam:4.2f} per pup-day (E untreated events {lam*Tu:5.1f}): " + " / ".join(f"{pass_prob(tab, r*lam*Tt, lam*Tu):.3f}" for r in (0.0, 0.25)))

    # ======================================================================== G4
    out_header(P, "G4  Block table: power of the age-by-genotype interaction and of each row of the table")
    P("Model (SCENARIO, provisional numerical readings for computing only; the brief has none): means of six cells (A1, A2, A4; knockout and control), n animals per cell,")
    P("common SD 1, pooled over the six cells (6 (n-1) d.f.).  d1, d2, d4 = knockout minus control in A1, A2, A4 (a deficit is positive).")
    P("interaction I = d2 - d1 (variance 4/n); suppression contrast R4 = d2 - d4 (variance 4/n; correlation 0.5 with I through d2).")
    P("PRESENT leg: one-sided t test at 0.0125 (smallest Holm threshold) on d.  'I larger than zero': one-sided 0.05.")
    P("'No change' / 'not larger' legs: the one-sided 95 % bound excludes an extra deficit of half the A1 deficit (+-0.5 e1 margin; TOST for no change).")
    P("ABSENT at an age: TOST with margin 1.0 SD (the brief's standardised margin).  'A4 smaller than A2 by at least half the extra deficit': lower 95 % bound of R4 > 0.5 x.")
    P("e1 = A1 deficit in SD units; e1 = 1.5 is the size that 8 per arm unpaired just detects with power 0.80 (d = 1.507, ADV-390); x = extra deficit at A2 = 0.5 e1 (SCENARIO).")

    def sim_rows(n, e1, reps=200000):
        x = 0.5 * e1
        nu = 6 * (n - 1)
        out = {}
        worlds = {
            "R1 one block (A1 deficit, A2 same, A4 same)": (e1, e1, e1),
            "R2 two blocks (A1 deficit, A2 larger by x, A4 back to A1)": (e1, e1 + x, e1),
            "R3 seizure-dependent (A1 none, A2 deficit, A4 none)": (0.0, e1, 0.0),
            "R4 age-dependent, not seizure (A1 none, A2 deficit, A4 = A2)": (0.0, e1, e1),
            "R5 no block (A1 none, A2 none)": (0.0, 0.0, 0.0),
            "R6 amplification not removed (A1 deficit, A2 larger by x, A4 = A2)": (e1, e1 + x, e1 + x),
        }
        tc_p = tq(1 - 0.0125, nu)
        tc1 = tq(0.95, nu)
        for name, (t1, t2, t4) in worlds.items():
            # cell means of the three knockout-minus-control differences are independent N(t, 2/n)
            d1 = t1 + rng.standard_normal(reps) * math.sqrt(2.0 / n)
            d2 = t2 + rng.standard_normal(reps) * math.sqrt(2.0 / n)
            d4 = t4 + rng.standard_normal(reps) * math.sqrt(2.0 / n)
            s = np.sqrt(rng.chisquare(nu, reps) / nu)
            se1 = s * math.sqrt(2.0 / n)
            se2 = s * math.sqrt(4.0 / n)
            I = d2 - d1
            R4 = d2 - d4
            half = 0.5 * e1
            legs = {}
            if name.startswith("R1"):
                legs["A1 PRESENT"] = d1 / se1 > tc_p
                legs["I not larger (upper bound < 0.5 e1)"] = (I - half) / se2 < -tc1
                legs["A4 no change (TOST +-0.5 e1)"] = ((R4 + half) / se2 > tc1) & ((half - R4) / se2 > tc1)
            elif name.startswith("R2"):
                legs["A1 PRESENT"] = d1 / se1 > tc_p
                legs["I > 0"] = I / se2 > tc1
                legs["A4 smaller by >= x/2"] = (R4 - 0.5 * x) / se2 > tc1
            elif name.startswith("R3"):
                legs["A1 ABSENT (TOST 1.0)"] = ((d1 + 1.0) / se1 > tc1) & ((1.0 - d1) / se1 > tc1)
                legs["A2 PRESENT"] = d2 / se1 > tc_p
                legs["A4 smaller (R4 > 0)"] = R4 / se2 > tc1
            elif name.startswith("R4"):
                legs["A1 ABSENT (TOST 1.0)"] = ((d1 + 1.0) / se1 > tc1) & ((1.0 - d1) / se1 > tc1)
                legs["A2 PRESENT"] = d2 / se1 > tc_p
                legs["A4 no change (TOST +-0.5 e1)"] = ((R4 + half) / se2 > tc1) & ((half - R4) / se2 > tc1)
            elif name.startswith("R5"):
                legs["A1 ABSENT (TOST 1.0)"] = ((d1 + 1.0) / se1 > tc1) & ((1.0 - d1) / se1 > tc1)
                legs["A2 ABSENT (TOST 1.0)"] = ((d2 + 1.0) / se1 > tc1) & ((1.0 - d2) / se1 > tc1)
            else:
                legs["A1 PRESENT"] = d1 / se1 > tc_p
                legs["I > 0"] = I / se2 > tc1
                legs["A4 no change (TOST +-0.5 e1)"] = ((R4 + half) / se2 > tc1) & ((half - R4) / se2 > tc1)
            joint = np.logical_and.reduce(list(legs.values()))
            single = {k: float(v.mean()) for k, v in legs.items()}
            out[name] = (single, float(joint.mean()))
        return out

    P("")
    P("Single-claim exact powers of the interaction alone (one-sided 0.05; I true = shown; variance 4/n, 6 (n-1) d.f.):")
    P("   e1     I true       n=8      n=12     n=16")
    for e1 in (1.5, 2.0, 3.0):
        for frac in (0.5, 1.0):
            P(f"   {e1:3.1f}   {frac*e1:5.2f}      " + "    ".join(f"{sup_power(4.0/n, 6*(n-1), frac*e1):6.3f}" for n in (8, 12, 16)))
    P("Exact power of 'interaction not larger' (upper 95 % bound < 0.5 e1, true I = 0):")
    for e1 in (1.5, 2.0, 3.0):
        P(f"   e1 = {e1:3.1f}: " + "    ".join(f"n={n}: {sup_power(4.0/n, 6*(n-1), 0.5*e1):.3f}" for n in (8, 12, 16)))
    for e1 in (1.5, 2.0, 3.0):
        P("")
        P(f"Row-level power, e1 = {e1} SD (x = {0.5*e1} SD), {200000} draws per cell of the table, seed {SEED}; single legs, then joint, then minimum and product of the legs:")
        for n in (8, 12, 16):
            res = sim_rows(n, e1)
            P(f"  n = {n} per cell")
            for name, (single, joint) in res.items():
                legs_txt = "; ".join(f"{k} {v:.3f}" for k, v in single.items())
                mn = min(single.values())
                pr = float(np.prod(list(single.values())))
                P(f"     {name:70s} joint {joint:.3f} | min leg {mn:.3f}, product {pr:.3f} | {legs_txt}")

    out_header(P, "G4 larger n: joint row power at n per cell up to 48 (Monte Carlo, 60,000 draws per cell of the table, seed %d)" % SEED)
    P("Same legs and worlds as above.  Smallest listed n per cell with joint power >= 0.80 is marked.")
    for e1 in (1.5, 2.0, 3.0):
        P(f"  e1 = {e1} SD")
        table = {}
        for n in (8, 12, 16, 20, 24, 32, 40, 48):
            res = sim_rows(n, e1, reps=60000)
            for name, (single, joint) in res.items():
                table.setdefault(name, []).append((n, joint))
        for name, lst in table.items():
            first = next((n for n, j in lst if j >= 0.80), None)
            P(f"     {name[:62]:62s} " + " ".join(f"{n}:{j:.2f}" for n, j in lst) + f"   first n with >=0.80: {first}")

    text = "\n".join(o)
    print(text)
    return text


if __name__ == "__main__":
    main()
