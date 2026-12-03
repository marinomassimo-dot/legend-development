#!/usr/bin/env python3
"""ADV-381 own computation: base rate of aberrant RNA among published boundary-base controls.

Input: control_table_from_adv368.tsv (copy of ADV-368 receipts/control_table.tsv).
Only rows with cls in {donor_last, acc_first} are controls (26 rows). Stdlib only.
Outcome column: A = aberrant RNA in the source paper, N = not aberrant.
Unit of replication in every source: one variant (one site, one substitution).
Species: human variants in every row; assay: hybrid minigene (most) or patient-cell RT-PCR (two).
"""
import csv, math, random, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "control_table_from_adv368.tsv")), delimiter="\t"))
ctrl = [r for r in rows if r["cls"] in ("donor_last", "acc_first")]
for r in ctrl:
    r["s"] = float(r["spliceai_max"])
    r["a"] = 1 if r["outcome"] == "A" else 0


def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, k + 1))


def cp(k, n, alpha=0.05):
    def p_ge(p):  # P(X >= k)
        return 1 - binom_cdf(k - 1, n, p) if k > 0 else 1.0
    def p_le(p):  # P(X <= k)
        return binom_cdf(k, n, p)
    lo, hi = 0.0, 1.0
    if k > 0:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if p_ge(m) < alpha / 2:
                a = m
            else:
                b = m
        lo = (a + b) / 2
    if k < n:
        a, b = 0.0, 1.0
        for _ in range(200):
            m = (a + b) / 2
            if p_le(m) > alpha / 2:
                a = m
            else:
                b = m
        hi = (a + b) / 2
    else:
        hi = 1.0
    return lo, hi


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def beta_quantile(a, b, q):
    # regularised incomplete beta by numeric integration of the density (stdlib; n small)
    def pdf(x):
        return math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)) * x ** (a - 1) * (1 - x) ** (b - 1)
    N = 200000
    xs = [(i + 0.5) / N for i in range(N)]
    cum, acc = [], 0.0
    for x in xs:
        acc += pdf(x) / N
        cum.append(acc)
    tot = cum[-1]
    for x, c in zip(xs, cum):
        if c / tot >= q:
            return x
    return 1.0


def jeffreys(k, n):
    return beta_quantile(k + 0.5, n - k + 0.5, 0.025), beta_quantile(k + 0.5, n - k + 0.5, 0.975)


def report(label, sub):
    n = len(sub)
    k = sum(r["a"] for r in sub)
    if n == 0:
        print(f"{label}: n=0")
        return None
    cpl, cpu = cp(k, n)
    wl, wu = wilson(k, n)
    jl, ju = jeffreys(k, n)
    print(f"{label}: {k}/{n} = {k/n:.3f}; Clopper-Pearson {cpl:.3f}-{cpu:.3f}; Wilson {wl:.3f}-{wu:.3f}; Jeffreys {jl:.3f}-{ju:.3f}")
    return k, n


print("=== variant level (unit: variant) ===")
report("all controls", ctrl)
for thr in (0.1, 0.2, 0.3):
    report(f"SpliceAI max < {thr}", [r for r in ctrl if r["s"] < thr])
report("SpliceAI max >= 0.2", [r for r in ctrl if r["s"] >= 0.2])
low = [r for r in ctrl if r["s"] < 0.2]
report("low score, donor last base", [r for r in low if r["cls"] == "donor_last"])
report("low score, acceptor first base", [r for r in low if r["cls"] == "acc_first"])
report("acceptor first base, any score", [r for r in ctrl if r["cls"] == "acc_first"])

print("\n=== site level (unit: genomic site; a site counts aberrant if any listed substitution there is aberrant) ===")
sites = {}
for r in low:
    sites.setdefault(r["pos"], []).append(r["a"])
site_rows = [{"a": 1 if max(v) else 0} for v in sites.values()]
report("low score, sites", site_rows)
mixed = [p for p, v in sites.items() if len(set(v)) > 1]
print("sites with discordant substitutions:", mixed)

print("\n=== source level (leave one source out, low-score set) ===")
for src in sorted(set(r["pmid"] for r in low)):
    sub = [r for r in low if r["pmid"] != src]
    report(f"drop PMID {src}", sub)
for src in sorted(set(r["pmid"] for r in low)):
    sub = [r for r in low if r["pmid"] == src]
    report(f"only PMID {src}", sub)

print("\n=== cluster bootstrap over sites (low-score set; 20000 resamples, seed 1) ===")
random.seed(1)
vals = []
site_list = list(sites.values())
for _ in range(20000):
    pick = [random.choice(site_list) for _ in site_list]
    k = sum(sum(v) for v in pick)
    n = sum(len(v) for v in pick)
    vals.append(k / n)
vals.sort()
print(f"variant-weighted rate, site-cluster bootstrap 95% percentile interval: {vals[500]:.3f}-{vals[19500]:.3f}; median {vals[10000]:.3f}")

print("\n=== likelihood ratio of a low score (post hoc; composition of the set is not a prior) ===")
A = [r for r in ctrl if r["a"]]
Nn = [r for r in ctrl if not r["a"]]
la = sum(1 for r in A if r["s"] < 0.2) / len(A)
ln = sum(1 for r in Nn if r["s"] < 0.2) / len(Nn)
print(f"P(low | aberrant) = {la:.3f}; P(low | not aberrant) = {ln:.3f}; LR(low) = {la/ln:.3f}")

print("\n=== conversion used in the forecast sheet: odds of aberrant given low score ===")
k, n = 6, 11
print(f"odds = {k}/{n-k} = {k/(n-k):.3f}")
