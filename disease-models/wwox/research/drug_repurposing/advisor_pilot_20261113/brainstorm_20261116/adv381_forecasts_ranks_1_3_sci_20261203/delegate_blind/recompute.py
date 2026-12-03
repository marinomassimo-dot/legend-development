import csv, math, sys, os
from math import comb
path = sys.argv[1] if len(sys.argv) > 1 else 'INPUT_control_table_26.tsv'
rows = list(csv.DictReader(open(path), delimiter='\t'))
for r in rows:
    r['s'] = float(r['spliceai_max'])

def cdf(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k + 1))

def bis(f, lo=0.0, hi=1.0):
    # smallest p in [lo,hi] with f(p) True, f monotone False->True
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m): hi = m
        else: lo = m
    return (lo + hi) / 2

def cp(k, n, a=0.025):
    # lower: P(X>=k | p) = a ; upper: P(X<=k | p) = a
    lo = 0.0 if k == 0 else bis(lambda p: 1 - cdf(k - 1, n, p) >= a)
    hi = 1.0 if k == n else bis(lambda p: cdf(k, n, p) <= a, 0.0, 1.0)
    return lo, hi

def wil(k, n, z=1.959963984540054):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, c - h), min(1, c + h)

def rep(lab, k, n):
    if n == 0:
        print(f"{lab}: n=0, not computable"); return
    c = cp(k, n); w = wil(k, n)
    print(f"{lab}: {k}/{n} = {k/n:.4f}; CP [{c[0]:.4f},{c[1]:.4f}]; Wilson [{w[0]:.4f},{w[1]:.4f}]")

A = lambda rs: sum(r['outcome'] == 'A' for r in rs)
rep("1 all", A(rows), len(rows))
lo = [r for r in rows if r['s'] < 0.2]
rep("2 score<0.2", A(lo), len(lo))
la = [r for r in lo if r['class'] == 'acc_first']
rep("3 acc_first score<0.2", A(la), len(la))
sites = {}
for r in lo:
    sites.setdefault(r['site'], []).append(r['outcome'])
rep("4 site units score<0.2", sum('A' in v for v in sites.values()), len(sites))
for p in sorted({r['source_pmid'] for r in rows}):
    s = [r for r in lo if r['source_pmid'] != p]
    rep(f"5 leave out {p}", A(s), len(s))
hi = [r for r in rows if r['s'] >= 0.2]
a_lo, n_lo, a_hi, n_hi = A(lo), len(lo) - A(lo), A(hi), len(hi) - A(hi)
print(f"6 table: <0.2: A={a_lo} N={n_lo}; >=0.2: A={a_hi} N={n_hi}")
pa = a_lo / (a_lo + a_hi); pn = n_lo / (n_lo + n_hi)
print(f"P(<0.2|A)={a_lo}/{a_lo+a_hi}={pa:.4f}; P(<0.2|N)={n_lo}/{n_lo+n_hi}={pn:.4f}; LR={pa/pn:.4f}")
