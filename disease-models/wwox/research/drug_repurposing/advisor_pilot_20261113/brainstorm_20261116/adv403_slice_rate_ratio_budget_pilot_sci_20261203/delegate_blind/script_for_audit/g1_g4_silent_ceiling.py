"""ADV-403: silent-leg ceiling (G3), verified-block pilot (G1) and native-fraction SD reachability (G4). Exact arithmetic, stdlib only.
Run with  python3 -I g1_g4_silent_ceiling.py [outfile]
Inputs (printed or ASSUMED, labelled): block of the same-pocket tool 80.5 percent (entorhinal, 5 cells, SEM 3.9 -> SD 8.7), 89 percent (barrel cortex layer V,
5 cells), about 94 percent at the top of one curve (3 cells) (Digby 2017, PMID 27838344, held audit ampa_comparison_it41); SD is held for the first only.
No drug amount appears: exposures are written as fractions of an unspecified reference R (the highest exposure the laboratory validates).
"""
import sys
from math import comb, floor, ceil, sqrt, log
from statistics import NormalDist

N = NormalDist()
ZA, ZB = N.inv_cdf(0.975), N.inv_cdf(0.80)
OUT = []


def P(s=""):
    OUT.append(s)
    print(s)


def bcdf(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, min(k, n) + 1)) if k >= 0 else 0.0


# ---------------- A. silent leg of R2 and R3 ("at most 10 percent silent") ----------------
P("## A. Silent leg 'at most 10 percent silent' of rules R2 and R3: P(K <= floor(0.1 n)) when the true silent share is q0 (exact binomial, independent slices)")
P("n | q0 0.00 | q0 0.05 | q0 0.10 | q0 0.15")
for n in (5, 8, 9, 10, 12, 15, 17, 19, 20, 24, 29, 30, 40, 60, 100, 200):
    P(f"{n} | " + " | ".join(f"{bcdf(floor(0.1 * n + 1e-9), n, q):.3f}" for q in (0.0, 0.05, 0.10, 0.15)))
for q in (0.05, 0.10):
    ok = lambda n: bcdf(floor(0.1 * n + 1e-9), n, q) >= 0.80
    st = next((n for n in range(1, 400) if all(ok(m) for m in range(n, n + 60))), None)
    mx = max(bcdf(floor(0.1 * n + 1e-9), n, q) for n in range(10, 400))
    P(f"q0={q}: smallest n with power >= 0.80 for every n up to n+59: {st}; maximum of the leg over n 10 to 399: {mx:.3f}")
P("Silent leg 'at least 30 percent silent' (R1) at true silent share 0.40, 0.50: smallest stable n (power >= 0.80 for n..n+59)")
for q in (0.40, 0.50):
    ok = lambda n: 1 - bcdf(ceil(0.3 * n - 1e-9) - 1, n, q) >= 0.80
    P(f"true {q}: " + str(next((n for n in range(1, 400) if all(ok(m) for m in range(n, n + 60))), None)))

# ---------------- B. verified share and pilot of the block curve (G1) ----------------
P("\n## B1. Per-slice verified share v = P(g >= 0.90) if g ~ Normal(mu, SD) (crude: g is bounded near 1; the per-slice rule of addendum section 1)")
P("mu \\ SD (points) | 4 | 8.7 (held, entorhinal, from SEM x sqrt 5) | 12")
for mu in (0.805, 0.85, 0.89, 0.94, 0.97, 0.99):
    P(f"{mu:.3f} | " + " | ".join(f"{1 - N.cdf((0.90 - mu) / (sd / 100)):.2f}" for sd in (4, 8.7, 12)))
P("mean g needed for v = 0.80 / 0.70 / 0.50: " + "; ".join(f"SD {sd}: " + ", ".join(f"{0.90 + N.inv_cdf(v) * sd / 100:.3f}" for v in (0.80, 0.70, 0.50)) for sd in (4, 8.7, 12)))
P("\n## B2. Fixed plan at the top exposure label R: k slices, 'reachable' if at least s verified. Error: declare reachable when true v = 0.30 (alpha <= 0.05); power: v = 0.75 (>= 0.80)")
P("k | s | alpha at v=0.30 | power at v=0.75 | power at v=0.80 | P(declared) at v=0.18 (held 80.5) | 0.45 (held 89) | 0.68 (held 94)")
fixed = []
for k in range(3, 16):
    for s in range(1, k + 1):
        a, pw = 1 - bcdf(s - 1, k, 0.30), 1 - bcdf(s - 1, k, 0.75)
        if a <= 0.05 and pw >= 0.80:
            fixed.append((k, s))
            P(f"{k} | {s} | {a:.3f} | {pw:.3f} | {1 - bcdf(s - 1, k, 0.80):.3f} | " + " | ".join(f"{1 - bcdf(s - 1, k, v):.3f}" for v in (0.18, 0.45, 0.68)))
            break
    if len(fixed) >= 3:
        break

P("\n## B3. Truncated sequential plan (Wald log-likelihood-ratio boundaries for v0 = 0.30 against v1 = 0.75, alpha 0.05, beta 0.20; stop at kmax; exact enumeration)")
LS, LF = log(0.75 / 0.30), log(0.25 / 0.70)
UP, LOW = log(0.80 / 0.05), log(0.20 / 0.95)
for kmax in (10, 12):
    P(f"kmax = {kmax}: outcomes REACHABLE (upper boundary), NOT REACHABLE (lower boundary), UNDECIDED (kmax reached between boundaries)")
    P("true v | P(REACHABLE) | P(NOT REACHABLE) | P(UNDECIDED) | mean slices | worst case")
    for v in (0.18, 0.30, 0.45, 0.68, 0.75, 0.90):
        states = {(0, 0): 1.0}
        pr = pn = 0.0
        mean_n = 0.0
        for k in range(1, kmax + 1):
            new = {}
            for (kk, s), pm in states.items():
                for succ, pp in ((1, v), (0, 1 - v)):
                    s2 = s + succ
                    new[(k, s2)] = new.get((k, s2), 0) + pm * pp
            states = {}
            for (kk, s), pm in new.items():
                llr = s * LS + (k - s) * LF
                if llr >= UP:
                    pr += pm
                    mean_n += pm * k
                elif llr <= LOW:
                    pn += pm
                    mean_n += pm * k
                else:
                    states[(kk, s)] = pm
        und = sum(states.values())
        mean_n += und * kmax
        P(f"{v:.2f} | {pr:.3f} | {pn:.3f} | {und:.3f} | {mean_n:.1f} | {kmax}")
P("(slices must come from at least 3 animals, at most 2 per animal; with an intra-animal correlation of 0.5 the effective number is 1.375 times smaller)")

# ---------------- C. G4 reachability of the native-fraction cut-offs ----------------
P("\n## C. Native-fraction cut-offs: largest SD (percentage points) at which a difference D is resolved (two-sided 0.05, power 0.80; normal approximation with the small-sample correction used in brief section 5)")
P("check against the brief section 5 table (SD 7.9 / 15.4 / 21 at D = 10, 15, 20): cells per type " + "; ".join(
    f"D{d}: " + ", ".join(str(ceil(2 * ((ZA + ZB) * sd / d) ** 2 + ZA**2 / 4)) for sd in (7.9, 15.4, 21)) for d in (10, 15, 20)) + "  (brief: 11 39 72 / 6 18 33 / 4 11 19)")
def sd_max(d, neff):
    return d * sqrt((neff - ZA**2 / 4) / 2) / (ZA + ZB)
P("cells per type | cells per animal 3: design effect rho 0 / 0.2 / 0.5 -> SD max at D = 15 | at D = 10 | at D = 20")
for n in (6, 12, 18, 24, 33, 57):
    row = []
    for d in (15, 10, 20):
        row.append(" / ".join(f"{sd_max(d, n / (1 + 2 * rho)):.1f}" for rho in (0.0, 0.2, 0.5)))
    P(f"{n} | " + " | ".join(row))
P("cells per type needed at D = 15 for an SD of 4 / 6 / 8 / 10 / 12 / 15.4 (rho 0; x1.4 at rho 0.2; x2 at rho 0.5): " + ", ".join(f"{ceil(2 * ((ZA + ZB) * sd / 15) ** 2 + ZA**2 / 4)}" for sd in (4, 6, 8, 10, 12, 15.4)))

if len(sys.argv) > 1:
    open(sys.argv[1], "w").write("\n".join(OUT) + "\n")
