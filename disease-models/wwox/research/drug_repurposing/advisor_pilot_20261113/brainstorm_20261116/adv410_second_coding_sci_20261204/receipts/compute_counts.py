#!/usr/bin/env python3 -I
"""ADV-408: counts, mappings M1/M2, exact intervals, splits and shrunk prior from the coded table.
Usage: compute_counts.py <TABLE.tsv>   (stdlib only)"""
import csv, sys
from math import comb
from collections import Counter, defaultdict

def cdf(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(0, k + 1))

def cp(k, n):
    """exact Clopper-Pearson 95% interval by bisection on the binomial CDF"""
    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = (lo + hi) / 2
            if f(mid):
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2
    lower = 0.0 if k == 0 else solve(lambda p: 1 - cdf(k - 1, n, p) >= 0.025)
    upper = 1.0 if k == n else solve(lambda p: cdf(k, n, p) <= 0.025)
    return lower, upper

rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
prim = [r for r in rows if r["counted"] == "Y"]
keys = Counter((r["pmid"], r["stratum"], r["block"]) for r in prim)
assert max(keys.values()) == 1, "counting unit violated"

def stratum_ok(r, s):
    if s == "A":
        return r["stratum"] in ("A-LowMg", "A-other")
    return r["stratum"] == s

def tally(sel):
    c = Counter(r["outcome"] for r in sel)
    return c

def line(label, sel):
    n = len(sel)
    c = tally(sel)
    ab, rd, un, inc = c["abolished"], c["reduced"], c["unchanged"], c["increased"]
    m1 = ab + rd
    l1, u1 = cp(m1, n) if n else (0, 0)
    l2, u2 = cp(ab, n) if n else (0, 0)
    print(f"{label}\tn={n}\tabolished={ab}\treduced={rd}\tunchanged={un}\tincreased={inc}"
          f"\tM1_red_or_abol={m1}/{n}={m1/n if n else float('nan'):.3f} [{l1:.3f},{u1:.3f}]"
          f"\tM2_abol={ab}/{n}={ab/n if n else float('nan'):.3f} [{l2:.3f},{u2:.3f}]"
          f"\tpersist_M1={un}/{n}\trise={inc}/{n}")

print("== PRIMARY (counted=Y, tiers T1+T2, timing E, depth body+abstract)")
for blk in ("AMPAR", "NMDAR", "BOTH"):
    for s in ("G", "A", "A-LowMg", "A-other", "O"):
        sel = [r for r in prim if r["block"] == blk and stratum_ok(r, s)]
        line(f"{blk}\t{s}", sel)
print("== T1 only")
for blk in ("AMPAR", "NMDAR", "BOTH"):
    for s in ("A", "O"):
        sel = [r for r in prim if r["block"] == blk and stratum_ok(r, s) and r["tier"] == "T1"]
        line(f"{blk}\t{s}\tT1", sel)
print("== depth split (E1): abstract vs body, stratum A")
for blk in ("AMPAR", "NMDAR"):
    for dpt in ("abstract", "body"):
        sel = [r for r in prim if r["block"] == blk and stratum_ok(r, "A") and r["depth"] == dpt]
        line(f"{blk}\tA\t{dpt}", sel)
print("== family F1 collapsed (one count for the 4-aminopyridine juvenile CA3 family, modal outcome), AMPAR, A")
f1 = [r for r in prim if r["family"] == "F1" and r["block"] == "AMPAR"]
rest = [r for r in prim if r["family"] != "F1" and r["block"] == "AMPAR" and stratum_ok(r, "A")]
print("F1 AMPAR rows:", len(f1), Counter(r["outcome"] for r in f1))
sel = rest + [dict(f1[0])]
line("AMPAR\tA\tF1 collapsed to one row", sel)
print("== paper-level (one count per paper per block class, stratum ignored; modal outcome, tie -> reduced), A+O")
byp = defaultdict(list)
for r in prim:
    byp[(r["pmid"], r["block"])].append(r["outcome"])
def modal(os_):
    c = Counter(os_).most_common()
    if len(c) > 1 and c[0][1] == c[1][1]:
        return "reduced"
    return c[0][0]
for blk in ("AMPAR", "NMDAR", "BOTH"):
    sel = [{"outcome": modal(v)} for (p, b), v in byp.items() if b == blk]
    line(f"{blk}\tpaper-level", sel)
print("== sensitivity: add timing-P rows and unresolved stratum (counted=S)")
sens = [r for r in rows if r["counted"] in ("Y", "S")]
for blk in ("AMPAR", "NMDAR"):
    sel = [r for r in sens if r["block"] == blk]
    line(f"{blk}\tall Y+S", sel)

print("== shrunk prior (Dirichlet, prior 0.6/0.3/0.1 under M1; strength n0), only cells with n>=5")
prior = {"RA": 0.6, "P": 0.3, "U": 0.1}
for blk in ("AMPAR",):
    for s in ("A", "A-LowMg", "A-other", "O"):
        sel = [r for r in prim if r["block"] == blk and stratum_ok(r, s)]
        n = len(sel)
        if n < 5:
            print(f"{blk}\t{s}\tn={n}\tnot informative (n<5), prior not updated")
            continue
        c = tally(sel)
        k = {"RA": c["abolished"] + c["reduced"], "P": c["unchanged"], "U": c["increased"]}
        for n0 in (5, 10):
            post = {x: (n0 * prior[x] + k[x]) / (n0 + n) for x in prior}
            print(f"{blk}\t{s}\tn={n}\tn0={n0}\tRA={post['RA']:.3f}\tP={post['P']:.3f}\tU={post['U']:.3f}")
print("== exclusion of sensitivity: M2 shrunk (prior RA=abolished only is not defined in the prior; not computed)")
