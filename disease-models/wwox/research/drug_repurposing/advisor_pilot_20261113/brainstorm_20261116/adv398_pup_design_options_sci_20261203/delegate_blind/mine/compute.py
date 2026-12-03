import math
import numpy as np

SEED = 12345
NMC = 200000

# ---------- t distribution (own implementation) ----------
def _betacf(a, b, x):
    qab = a + b; qap = a + 1; qam = a - 1
    c = 1.0; d = 1 - qab * x / qap
    if abs(d) < 1e-300: d = 1e-300
    d = 1 / d; h = d
    for m in range(1, 500):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d; d = 1e-300 if abs(d) < 1e-300 else d
        c = 1 + aa / c; c = 1e-300 if abs(c) < 1e-300 else c
        d = 1 / d; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d; d = 1e-300 if abs(d) < 1e-300 else d
        c = 1 + aa / c; c = 1e-300 if abs(c) < 1e-300 else c
        d = 1 / d; de = d * c; h *= de
        if abs(de - 1) < 1e-15: break
    return h

def betainc(a, b, x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x))
    if x < (a + 1) / (a + b + 2):
        return bt * _betacf(a, b, x) / a
    return 1 - bt * _betacf(b, a, 1 - x) / b

def tcdf(t, nu):
    x = nu / (nu + t * t)
    p = 0.5 * betainc(nu / 2, 0.5, x)
    return 1 - p if t > 0 else p

def tppf(p, nu):
    lo, hi = -50.0, 50.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if tcdf(mid, nu) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def Phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))
PhiV = np.vectorize(Phi)

# ---------- s grid: s = sqrt(chi2_nu/nu) ----------
def sgrid(nu, N=4001, smax=None):
    # density of s: f(s) = 2 (nu/2)^(nu/2)/Gamma(nu/2) s^(nu-1) exp(-nu s^2/2)
    if smax is None:
        smax = 1 + 12 / math.sqrt(nu)
    s = np.linspace(1e-9, smax, N)
    logf = math.log(2) + (nu / 2) * math.log(nu / 2) - math.lgamma(nu / 2) + (nu - 1) * np.log(s) - nu * s * s / 2
    f = np.exp(logf)
    w = np.full(N, s[1] - s[0]); w[0] /= 2; w[-1] /= 2
    w = w * f
    w /= w.sum()
    return s, w

def Phi_arr(z):
    return 0.5 * (1 + np.vectorize(math.erf)(z / math.sqrt(2)))

def tost_power(n, delta, true_d=0.0, nu=None, k=None):
    k = n if k is None else k
    nu = 2 * n - 2 if nu is None else nu
    t = tppf(0.95, nu)
    s, w = sgrid(nu)
    se = math.sqrt(2 / k)
    # d ~ N(true_d, se0^2), se0 = sqrt(2/k); claim: -delta + t s se < d < delta - t s se
    lo = -delta + t * s * se; hi = delta - t * s * se
    p = Phi_arr((hi - true_d) / se) - Phi_arr((lo - true_d) / se)
    p = np.where(hi > lo, p, 0.0)
    return float((p * w).sum())

NS = [8, 12, 16, 20, 24]
out = {}
lines = []
def P(*a):
    s = " ".join(str(x) for x in a)
    print(s); lines.append(s)

# T1
P("== T1 ==")
for m in (0.75, 1.0, 1.5):
    for n in (8, 12, 16, 20):
        P(f"T1 power n={n} margin={m}: {tost_power(n, m):.3f}")
for m in (0.75, 1.0, 1.5):
    for n in range(2, 80):
        if tost_power(n, m) >= 0.80:
            P(f"T1 smallest n margin={m}: {n} (power {tost_power(n,m):.3f})"); break
def minmargin(n):
    lo, hi = 0.01, 5.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if tost_power(n, mid) >= 0.8: hi = mid
        else: lo = mid
    return hi
mstar = {n: minmargin(n) for n in NS}
for n in (8, 16, 24):
    P(f"T1 smallest margin n={n}: {mstar[n]:.3f}")
P("mstar", {n: round(v, 4) for n, v in mstar.items()})

# T2
P("== T2 ==")
rng = np.random.default_rng(SEED)
def t_ppf_arr(p, nus):
    return {nu: tppf(p, nu) for nu in nus}
tq = {n: tppf(0.95, 2 * n - 2) for n in NS}
def sim_T2(M, true_d):
    x = rng.standard_normal((NMC, 24)); y = rng.standard_normal((NMC, 24)) + true_d
    pil = np.concatenate([x[:, :5], y[:, :5]], axis=1)
    sb = pil.std(axis=1, ddof=1)
    mh = M / sb
    nsel = np.full(NMC, 8); chosen = np.zeros(NMC, bool)
    for n in reversed(NS):  # assign smallest eligible last
        ok = mh >= mstar[n]
        nsel = np.where(ok, n, nsel); chosen |= ok
    claim = np.zeros(NMC, bool)
    for n in NS:
        idx = (nsel == n) & chosen
        if not idx.any(): continue
        a = x[idx, :n]; b = y[idx, :n]
        d = a.mean(1) - b.mean(1)
        # d here = x - y = -true_d offset; define diff = y - x = true_d
        d = b.mean(1) - a.mean(1)
        s2 = (a.var(1, ddof=1) + b.var(1, ddof=1)) / 2
        se = np.sqrt(s2 * 2 / n)
        claim[idx] = ((d + M) / se > tq[n]) & ((M - d) / se > tq[n])
    return nsel, chosen, claim
for M in (1.0, 1.5):
    nsel, chosen, claim = sim_T2(M, 0.0)
    for n in NS:
        P(f"T2 M={M} P(n={n} chosen)={np.mean((nsel==n)&chosen):.3f}")
    P(f"T2 M={M} P(none)={np.mean(~chosen):.3f}")
    P(f"T2 M={M} mean n={nsel.mean():.3f}  P(claim)={claim.mean():.3f}")
for M in (1.0, 1.5):
    nsel, chosen, claim = sim_T2(M, M)
    P(f"T2 boundary d=M={M}: P(claim)={claim.mean():.3f}  (pilot sd ignores labels so includes group shift)")
# variant: pilot sd under true diff = M but not including shift (pooled within)  -- reported as a sensitivity
# T3 (independent final sample; margin = s_b)
P("== T3 ==")
s9, w9 = sgrid(9)
for n in (8, 16, 20):
    pw = sum(wi * tost_power(n, si) for si, wi in zip(s9[::10], w9[::10] * 1.0))
    wsum = w9[::10].sum()
    P(f"T3 n={n}: {pw/wsum:.3f}")

# T4
P("== T4 ==")
pl = 1 - 0.75 ** 7
P(f"T4a P(litter>=1 KO)={pl:.4f}")
def binom_sf_ge(N, p, k):
    return sum(math.comb(N, i) * p ** i * (1 - p) ** (N - i) for i in range(k, N + 1))
for tgt in (0.80, 0.90):
    for L in range(1, 100):
        if binom_sf_ge(L, pl, 7) >= tgt:
            P(f"T4b target {tgt}: L={L} (prob {binom_sf_ge(L,pl,7):.3f})"); break
for L in range(1, 100):
    if binom_sf_ge(7 * L, 0.25, 16) >= 0.8:
        P(f"T4c L={L} (prob {binom_sf_ge(7*L,0.25,16):.3f})"); break
n = 16
ko = [n, n, 8, 8, 8]; ct = [n, n, 8, 8, 4]
P(f"T4d KO={sum(ko)} controls={sum(ct)} total={sum(ko)+sum(ct)} litters={math.ceil(sum(ko)/1.75)}")

# T5
P("== T5 ==")
def power2(d, k):
    nu = 2 * k - 2
    t = tppf(0.975, nu)
    s, w = sgrid(nu, N=8001)
    lam = d * math.sqrt(k / 2)
    p = (1 - Phi_arr(t * s - lam)) + Phi_arr(-t * s - lam)
    return float((p * w).sum())
def solve_d(k):
    lo, hi = 0.01, 10.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if power2(mid, k) >= 0.8: hi = mid
        else: lo = mid
    return hi
for lab, de in (("m3.2 rho0.1", 1 + 2.2 * 0.1), ("m3.2 rho0.5", 1 + 2.2 * 0.5), ("independent", 1.0)):
    k = 8 / de
    P(f"T5 {lab}: DE={de:.2f} k_eff={k:.3f} d={solve_d(k):.3f}")

# T6
P("== T6 ==")
def pois_pmf(mu, kmax):
    ks = np.arange(kmax + 1)
    return np.exp(-mu + ks * math.log(mu) - np.array([math.lgamma(i + 1) for i in ks])) if mu > 0 else np.eye(1, kmax + 1, 0)[0]
def bcdf(K, N, p):
    return sum(math.comb(N, i) * p ** i * (1 - p) ** (N - i) for i in range(K + 1))
def crit(K, U, p0=0.5, ratio=0.5, expK=24, expU=24):
    if U < 0: return False
    if K / expK > ratio * U / expU: return False
    if K + U == 0: return False
    return bcdf(K, K + U, p0) < 0.05
for K in range(4):
    for U in range(0, 200):
        if crit(K, U): P(f"T6a K={K}: smallest U={U}"); break
def pcrit(lam, r, expU=24, expK=24, p0=0.5, ratio=0.5):
    kmax = 60; umax = 400
    mu_u = expU * lam; mu_k = expK * r * lam
    # build pmfs
    def pm(mu, m):
        if mu == 0:
            v = np.zeros(m + 1); v[0] = 1; return v
        return np.array([math.exp(-mu + i * math.log(mu) - math.lgamma(i + 1)) for i in range(m + 1)])
    pu = pm(mu_u, umax); pk = pm(mu_k, kmax)
    tot = 0.0
    for K in range(kmax + 1):
        if pk[K] < 1e-14: continue
        # smallest U meeting for this K
        Umin = None
        for U in range(0, umax + 1):
            if crit(K, U, p0, ratio, expK, expU): Umin = U; break
        if Umin is None: continue
        # criterion monotone in U (more U easier)
        tot += pk[K] * pu[Umin:].sum()
    return tot
def smallest_lam(r, **kw):
    lam = 0.005
    while lam < 3:
        if pcrit(lam, r, **kw) >= 0.80: return lam
        lam = round(lam + 0.005, 3)
for r in (0, 0.25):
    l = smallest_lam(r); P(f"T6b r={r}: smallest lambda={l} (P={pcrit(l,r):.3f})")
P(f"T6c P(criterion) lambda=0.30 r=0: {pcrit(0.30,0):.3f}")
for K in range(4):
    for U in range(0, 400):
        if crit(K, U, p0=24 / 72, ratio=0.5, expK=24, expU=48): P(f"T6d K={K}: smallest U={U}"); break
l = smallest_lam(0, expU=48, expK=24, p0=24 / 72)
P(f"T6d (b, r=0) smallest lambda={l} (P={pcrit(l,0,expU=48,expK=24,p0=24/72):.3f})")

# T7
P("== T7 ==")
for n in (8, 12, 16):
    nu = 6 * (n - 1); t = tppf(0.95, nu)
    s, w = sgrid(nu)
    lam = 0.75 / math.sqrt(4 / n)
    p = 1 - Phi_arr(t * s - lam)
    P(f"T7a n={n}: {float((p*w).sum()):.3f}")
rng = np.random.default_rng(SEED + 1)
def sim7(n, td1, td2, td4, kind):
    nu = 6 * (n - 1)
    sd = math.sqrt(2 / n)
    d1 = td1 + sd * rng.standard_normal(NMC)
    d2 = td2 + sd * rng.standard_normal(NMC)
    d4 = td4 + sd * rng.standard_normal(NMC)
    s = np.sqrt(rng.chisquare(nu, NMC) / nu)
    I = d2 - d1; R4 = d2 - d4
    se2 = s * math.sqrt(2 / n); se4 = s * math.sqrt(4 / n)
    if kind == "W2":
        c = (d1 / se2 > tppf(0.9875, nu)) & (I / se4 > tppf(0.95, nu)) & ((R4 - 0.375) / se4 > tppf(0.95, nu))
    else:
        t95 = tppf(0.95, nu)
        c = ((d1 + 1.0) / se2 > t95) & ((1.0 - d1) / se2 > t95) & (d2 / se2 > tppf(0.9875, nu)) & (R4 / se4 > t95)
    return c.mean()
for n in (8, 16):
    P(f"T7b W2 n={n}: {sim7(n,1.5,2.25,1.5,'W2'):.3f}")
for n in (8, 16):
    P(f"T7c W3 n={n}: {sim7(n,0,1.5,0,'W3'):.3f}")
open(__file__.replace("compute.py", "my_output.txt"), "w").write("\n".join(lines))
