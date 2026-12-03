import math, numpy as np
from math import comb, ceil, floor, log, erf, sqrt
out = []
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
def cdf(k, n, q): return sum(comb(n, i) * q**i * (1 - q)**(n - i) for i in range(0, k + 1))
def sf(k, n, q): return sum(comb(n, i) * q**i * (1 - q)**(n - i) for i in range(k, n + 1))
P("T1a")
for q in (0.05, 0.10):
    for n in (10, 19, 20, 29, 30, 100):
        P(" q", q, "n", n, "%.3f" % cdf(floor(0.1 * n + 1e-9), n, q))
def firstrun(f, span=60, nmax=400):
    ok = {n: f(n) for n in range(10, nmax + span + 1)}
    for n in range(10, nmax + 1):
        if all(ok[m] for m in range(n, n + span)): return n
    return "none"
P("T1b")
for q in (0.05, 0.10):
    P(" q", q, firstrun(lambda n: cdf(floor(0.1 * n + 1e-9), n, q) >= 0.80))
P("T1c max n10..399 q=0.10", "%.3f" % max(cdf(floor(0.1 * n + 1e-9), n, 0.10) for n in range(10, 400)))
P("T1d", firstrun(lambda n: sf(ceil(0.3 * n - 1e-9), n, 0.40) >= 0.80))
def Phi(x): return 0.5 * (1 + erf(x / sqrt(2)))
P("T2a")
for mu in (0.805, 0.890, 0.940, 0.970):
    P(" mu", mu, " ".join("SD%s=%.3f" % (sd, 1 - Phi((0.90 - mu) / sd)) for sd in (0.04, 0.087, 0.12)))
z = 0.8416212335729143
P("T2b mu needed:", " ".join("SD%s=%.4f" % (sd, 0.90 + z * sd) for sd in (0.04, 0.087, 0.12)))
def bsf(s, k, v): return sum(comb(k, i) * v**i * (1 - v)**(k - i) for i in range(s, k + 1))
found = None
for k in range(3, 16):
    for s in range(0, k + 1):
        if bsf(s, k, 0.30) <= 0.05 and bsf(s, k, 0.75) >= 0.80: found = (k, s); break
    if found: break
k, s = found
P("T3a k", k, "s", s, "P|0.30 %.3f P|0.75 %.3f" % (bsf(s, k, .3), bsf(s, k, .75)),
  " ".join("v%s=%.3f" % (v, bsf(s, k, v)) for v in (0.18, 0.45, 0.68)))
up = log(0.80 / 0.05); lo = log(0.20 / 0.95)
def seq(v, kmax=12):
    st = {(0, 0): 1.0}; R = Nn = 0.0; mean = 0.0
    for k in range(1, kmax + 1):
        new = {}
        for (S, F), p in st.items():
            for o, pr in ((1, v), (0, 1 - v)):
                S2, F2 = S + o, F + 1 - o; pp = p * pr
                l = S2 * log(0.75 / 0.30) + F2 * log(0.25 / 0.70)
                if l >= up: R += pp; mean += pp * k
                elif l <= lo: Nn += pp; mean += pp * k
                else: new[(S2, F2)] = new.get((S2, F2), 0) + pp
        st = new
    U = sum(st.values()); mean += U * kmax
    return R, Nn, U, mean
P("T3b")
for v in (0.18, 0.45, 0.68, 0.75):
    R, Nn, U, m = seq(v); P(" v", v, "REACH %.3f NOTREACH %.3f UNDEC %.3f mean %.2f" % (R, Nn, U, m))
def nreq(D, SD): return ceil(2 * ((1.96 + 0.8416) * SD / D)**2 + 1.96**2 / 4)
P("T4a", {SD: nreq(15, SD) for SD in (8, 12, 15.4)})
for rho in (0, 0.2, 0.5):
    DE = 1 + 2 * rho; ne = 18 / DE
    SD = 15 * sqrt((ne - 1.96**2 / 4) / 2) / (1.96 + 0.8416)
    P(" T4b rho", rho, "DE", DE, "neff %.2f maxSD %.2f" % (ne, SD))
rng = np.random.default_rng(20261203)
N = 200000
def sim(n, E, tau, s, r, rho, rule):
    A = ceil(n / 1.75); two = n - A
    idx = np.array([a for a in range(A) for _ in range(2 if a < two else 1)])
    assert len(idx) == n
    if rho == 0: p = np.full((N, A), s)
    else:
        a = s * (1 - rho) / rho; b = (1 - s) * (1 - rho) / rho; p = rng.beta(a, b, size=(N, A))
    sil = rng.random((N, n)) < p[:, idx]
    u = rng.normal(0, sqrt(rho) * tau, size=(N, A))[:, idx] if rho > 0 else 0.0
    e = rng.normal(0, sqrt(1 - rho) * tau, size=(N, n))
    lr = log(r) + u + e
    B = np.maximum(rng.poisson(E, size=(N, n)), 1)
    D = rng.poisson(E * np.exp(lr)); D = np.where(sil, 0, D)
    obs = (D == 0); K = obs.sum(1); c = n - K
    ratio = np.where(obs, np.inf, D / B); ratio.sort(1)
    lo_i = np.clip((c - 1) // 2, 0, n - 1); hi_i = np.clip(c // 2, 0, n - 1)
    rr = np.arange(N)
    med = 0.5 * (ratio[rr, lo_i] + ratio[rr, hi_i])
    ok = c > 0
    if rule == 'A': m = (K <= floor(0.1 * n + 1e-9)) & (med >= 0.65) & ok
    elif rule == 'B': m = (K <= floor(0.1 * n + 1e-9)) & (med <= 0.65) & ok
    else: m = (K >= ceil(0.3 * n - 1e-9)) & (med >= 0.85) & (med <= 1.15) & ok
    return m.mean()
P("T5 draws", N, "seed 20261203")
P("(i) Rule A n24 E50 tau.25")
for rho in (0, 0.5):
    for s, r in ((0.05, 1.0), (0.05, 0.5), (0.30, 1.0)): P(" rho", rho, (s, r), "%.3f" % sim(24, 50, .25, s, r, rho, 'A'))
P("(ii) Rule B rho0")
for s, r in ((0.05, 0.5), (0.30, 1.0), (0.05, 1.0)): P(" ", (s, r), "%.3f" % sim(24, 50, .25, s, r, 0, 'B'))
P("(iii) Rule C n30 E20 tau.5")
for rho in (0, 0.5):
    for s, r in ((0.40, 1.0), (0.05, 0.5)): P(" rho", rho, (s, r), "%.3f" % sim(30, 20, .5, s, r, rho, 'C'))
grid = list(range(10, 41, 2)); res = {}
for n in grid:
    res[n] = (sim(n, 50, .25, .05, 1.0, 0, 'A'), sim(n, 50, .25, .05, .5, 0, 'A'), sim(n, 50, .25, .30, 1.0, 0, 'A'))
    P(" (iv) n", n, " ".join("%.3f" % x for x in res[n]))
good = [n for n in grid if res[n][0] >= .8 and res[n][1] <= .05 and res[n][2] <= .05]
ans = "none"
for n in grid:
    if all(m in good for m in grid if m >= n): ans = n; break
P("T5iv smallest n:", ans)
def cut(nb, v): return ceil(nb / (0.857142857 * v) - 1e-9)
arms = {'A1': (9, 1, 2, 2), 'A2': (9, 1, 2, 2), 'A3': (25, 0.68, 2, 3)}
cuts = {k: cut(a[0], a[1]) for k, a in arms.items()}
tot = sum(cuts.values()); P("T6 cuts", cuts, "total", tot, "animals", ceil(tot / 1.75))
for W in (22, 61):
    wo = sum(cuts[k] * arms[k][2] for k in arms) * W / 60
    wi = sum(cuts[k] * arms[k][3] for k in arms) * W / 60
    P(" W", W, "hours without extra %.2f with extra %.2f" % (wo, wi),
      "per arm w/o", {k: round(cuts[k] * arms[k][2] * W / 60, 2) for k in arms},
      "with", {k: round(cuts[k] * arms[k][3] * W / 60, 2) for k in arms})
