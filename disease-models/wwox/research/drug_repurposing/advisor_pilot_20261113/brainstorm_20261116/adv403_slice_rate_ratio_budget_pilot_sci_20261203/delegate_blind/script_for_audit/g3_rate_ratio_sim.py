"""ADV-403 G3: sizing of the rate-ratio condition of the decision rules (simulation).
numpy only; run with  python3 -I g3_rate_ratio_sim.py [outfile]
Every input is a printed number (label beside it) or is marked ASSUMED; nothing is fitted; no drug amount appears.

Printed inputs: 36 of 42 knockout slices burst, 24 mice (Breton 2021 Results 2.1; unit slice; mouse) -> 0.857 bursting, 1.75 slices per animal.
Baseline-window event counts E: brief section 2.5 (about 20 events = 9 to 24 min, 50 events = 22 to 61 min for a 50 percent change).
Rules (brief 2.3, addendum 5), over n baseline-bursting slices of one arm, K = observed silent count (no event in the drug window),
survivors c = n - K, median = median over survivors of (drug-window count / baseline-window count), windows of equal length:
  R1 graded rejected    : K >= 0.30 n  and  0.85 <= median <= 1.15   (reading of "within 15 percent of baseline": two-sided; ASSUMED reading)
  R2 threshold rejected : K <= 0.10 n  and  median <= 0.65
  R3 E2 retained        : K <= 0.10 n  and  median >= 0.65
ASSUMED: tau (between-slice SD of log rate ratio) 0.25 or 0.50; rho (intra-animal correlation of silence and of log ratio) 0, 0.2, 0.5;
q0 (silence not due to the drug) in the scenarios; Poisson counts; animals contribute 2 slices (share (n-A)/A) or 1 slice to the arm.
Scenario = (true silent share s, true median rate ratio r of survivors).
"""
import sys
import numpy as np
from math import ceil, floor, sqrt, log, comb
from multiprocessing import Pool

P_BURST = 36 / 42
M = 1.75
COARSE = [6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 34, 38, 42, 46, 50, 56, 60]
SCEN = {"Sa": (0.05, 1.0), "Sb": (0.05, 0.5), "Sc": (0.30, 1.0), "Sd": (0.40, 1.0)}
# rule -> (favourable scenario, unfavourable scenarios)
RULES = {"R1": ("Sd", ("Sb", "Sa")), "R2": ("Sb", ("Sc", "Sa")), "R3": ("Sa", ("Sb", "Sc"))}
LEGU = {"R1": ("Sb", "Sa"), "R2": ("Sc",), "R3": ("Sc",)}
ALPHA, POWER = 0.05, 0.80


def structure(n):
    A = ceil(n / M)
    pairs = n - A
    idx = np.concatenate([np.repeat(np.arange(pairs), 2), np.arange(pairs, A)])
    assert len(idx) == n
    return A, idx


def simulate(n, s, r, E, tau, rho, reps, seed):
    rng = np.random.default_rng(seed)
    A, idx = structure(n)
    if rho > 0 and 0 < s < 1:
        a, b = s * (1 - rho) / rho, (1 - s) * (1 - rho) / rho
        p = rng.beta(a, b, (reps, A))[:, idx]
    else:
        p = s
    silent_true = rng.random((reps, n)) < p
    u = rng.normal(0, sqrt(rho) * tau, (reps, A))[:, idx]
    e = rng.normal(0, sqrt(1 - rho) * tau, (reps, n))
    lam = E * np.exp(log(r) + u + e)
    B = np.maximum(rng.poisson(E, (reps, n)), 1)
    D = rng.poisson(lam)
    D = np.where(silent_true, 0, D)
    obs_silent = D == 0
    K = obs_silent.sum(1)
    ratio = np.where(obs_silent, np.inf, D / B)
    srt = np.sort(ratio, axis=1)
    c = n - K
    lo = np.clip((c - 1) // 2, 0, n - 1)
    hi = np.clip(c // 2, 0, n - 1)
    med = 0.5 * (np.take_along_axis(srt, lo[:, None], 1)[:, 0] + np.take_along_axis(srt, hi[:, None], 1)[:, 0])
    med = np.where(c >= 1, med, np.nan)
    return K, med


def claims(n, K, med):
    k10 = floor(0.10 * n + 1e-9)
    k30 = ceil(0.30 * n - 1e-9)
    ok = ~np.isnan(med)
    out = {
        "R1": ((K >= k30) & ok & (med >= 0.85) & (med <= 1.15)),
        "R2": ((K <= k10) & ok & (med <= 0.65)),
        "R3": ((K <= k10) & ok & (med >= 0.65)),
    }
    legs = {"R1": K >= k30, "R2": K <= k10, "R3": K <= k10}
    return out, legs


def probs(n, E, tau, rho, reps, seed0):
    res = {}
    for j, (nm, (s, r)) in enumerate(SCEN.items()):
        K, med = simulate(n, s, r, E, tau, rho, reps, seed0 + 1000 * j + n)
        cl, lg = claims(n, K, med)
        res[nm] = ({k: float(v.mean()) for k, v in cl.items()}, {k: float(v.mean()) for k, v in lg.items()})
    return res


def passes(res, rule, leg_only=False):
    F, Us = RULES[rule]
    i = 1 if leg_only else 0
    pf = res[F][i][rule]
    if leg_only:   # silent leg alone: only the unfavourable scenarios whose silent share differs from the favourable one
        Us = LEGU[rule]
    pu = [res[u][i][rule] for u in Us]
    return (pf >= POWER) and (max(pu) <= ALPHA), pf, max(pu)


def search(args):
    E, tau, rho = args
    cache = {}
    def get(n, reps):
        key = (n, reps)
        if key not in cache:
            cache[key] = probs(n, E, tau, rho, reps, 7)
        return cache[key]
    out = {}
    for rule in RULES:
        for leg in (False, True):
            ok = {n: passes(get(n, 20000), rule, leg)[0] for n in COARSE}
            nc = None
            for n in COARSE:
                if all(ok[m] for m in COARSE if m >= n):
                    nc = n
                    break
            if nc is None:
                best = max(COARSE, key=lambda n: passes(get(n, 20000), rule, leg)[1])
                pf = passes(get(best, 20000), rule, leg)[1]
                out[(rule, leg)] = (None, best, pf, None)
                continue
            win = list(range(max(5, nc - 6), nc + 11))
            okf = {n: passes(get(n, 60000), rule, leg) for n in win}
            nstar = None
            for n in win:
                if all(okf[m][0] for m in win if m >= n):
                    nstar = n
                    break
            if nstar is None:
                nstar = nc
            out[(rule, leg)] = (nstar, None, okf.get(nstar, (0, 0, 0))[1], okf.get(nstar, (0, 0, 0))[2])
    return (E, tau, rho), out


def ratio_leg_only(E, tau):
    """Survivors only (s = 0), rho = 0: n survivors for the median-ratio leg alone."""
    res = {}
    for name, (cond, r_fav, r_unf) in {
        "median<=0.65 (R2 leg): true 0.5 vs 0.8": ("le", 0.5, 0.8),
        "median>=0.65 (R3 leg): true 1.0 vs 0.5": ("ge", 1.0, 0.5),
        "median in [0.85,1.15] (R1 leg): true 1.0 vs 0.5": ("in", 1.0, 0.5),
    }.items():
        def hit(n, r):
            rng = np.random.default_rng(11 + n)
            lam = E * np.exp(log(r) + rng.normal(0, tau, (60000, n)))
            B = np.maximum(rng.poisson(E, (60000, n)), 1)
            D = rng.poisson(lam)
            med = np.median(D / B, axis=1)
            if cond == "le":
                return float((med <= 0.65).mean())
            if cond == "ge":
                return float((med >= 0.65).mean())
            return float(((med >= 0.85) & (med <= 1.15)).mean())
        okn = {n: (hit(n, r_fav) >= POWER and hit(n, r_unf) <= ALPHA) for n in range(3, 81)}
        nstar = next((n for n in range(3, 81) if all(okn[m] for m in range(n, min(n + 8, 81)))), None)
        res[name] = nstar
    return res


def self_check():
    lines = []
    n, s = 9, 0.70
    K, med = simulate(n, s, 1.0, 50, 0.25, 0.0, 200000, 5)
    sim = float((K <= floor(0.4 * n)).mean())
    ex = sum(comb(n, k) * s**k * (1 - s) ** (n - k) for k in range(0, floor(0.4 * n) + 1))
    lines.append(f"check 1: n=9, true silent 0.70, rho 0: P(K <= 3) simulated {sim:.4f}, exact binomial {ex:.4f} (noise: Poisson zeros add < 1e-6)")
    for n in (12, 30):
        for rho in (0.2, 0.5):
            K, med = simulate(n, 0.3, 1.0, 50, 0.25, rho, 200000, 6)
            A, idx = structure(n)
            ms = np.bincount(idx)
            deff = 1 + ((ms**2).sum() - n) / n * rho
            lines.append(f"check 2: n={n}, rho={rho}: var(K)/(n s (1-s)) simulated {K.var() / (n * 0.3 * 0.7):.3f}, design effect for this structure {deff:.3f}, brief formula 1+0.75 rho = {1 + 0.75 * rho:.3f}")
    return lines


if __name__ == "__main__":
    out_lines = []
    P = out_lines.append
    P("# ADV-403 G3 receipt (numpy simulation; seeds fixed in the script)")
    P("## self-checks")
    out_lines.extend(self_check())
    groups = [(E, tau, rho) for E in (50, 20) for tau in (0.25, 0.5) for rho in (0.0, 0.2, 0.5)]
    with Pool(4) as pool:
        results = dict(pool.map(search, groups))
    P("\n## n = smallest stable number of baseline-bursting slices per arm (criteria hold at n and at every larger value tested)")
    P("Joint rule: P(claim | favourable) >= 0.80 and P(claim | each unfavourable scenario) <= 0.05. 'leg' = silent-share leg alone (ratio condition ignored).")
    P("Scenarios (true silent share, true median ratio of survivors): " + "; ".join(f"{k}={v}" for k, v in SCEN.items()))
    P("Rules: " + "; ".join(f"{r}: favourable {f}, unfavourable {','.join(u)}" for r, (f, u) in RULES.items()))
    P("rule | E | tau | rho | n joint | P(fav) | max P(unfav) | n leg-alone | KO slices to cut (joint) | animals at 1.75 (joint) | note")
    for (E, tau, rho), out in results.items():
        for rule in RULES:
            nj, bestj, pfj, pu = out[(rule, False)]
            nl, bestl, pfl, _ = out[(rule, True)]
            if nj is None:
                P(f"{rule} | {E} | {tau} | {rho} | not reached by 60 | best P(fav) {pfj:.3f} at n={bestj} | - | {nl if nl else 'not reached'} | - | - | ")
            else:
                cut = ceil(nj / P_BURST)
                P(f"{rule} | {E} | {tau} | {rho} | {nj} | {pfj:.3f} | {pu:.3f} | {nl if nl else 'not reached'} | {cut} | {ceil(cut / M)} | ")
    P("\n## ratio leg alone (survivors only, rho 0): n survivors, favourable power >= 0.80 and unfavourable <= 0.05")
    for E in (50, 20):
        for tau in (0.25, 0.5):
            P(f"E={E} tau={tau}: " + "; ".join(f"{k}: {v}" for k, v in ratio_leg_only(E, tau).items()))
    txt = "\n".join(out_lines)
    print(txt)
    if len(sys.argv) > 1:
        open(sys.argv[1], "w").write(txt + "\n")
