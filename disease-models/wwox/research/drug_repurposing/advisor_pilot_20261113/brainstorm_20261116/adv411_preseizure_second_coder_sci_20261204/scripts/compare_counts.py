#!/usr/bin/env python3 -I
"""ADV-411: counts and exact Clopper-Pearson 95% intervals for four sets of cells (stdlib only).
Usage: compare_counts.py <ADV409_TABLE.tsv> <TABLE_SECOND_CODER.tsv> <TABLE_ADV411_SET_B.tsv>
Definitions are those of ADV-409 (fixed 2026-12-03): direction share = deficit / (deficit + none + opposite + mixed),
lower bound treats mixed as not-deficit, upper bound as deficit; any-difference = (deficit + opposite + altered-other) / all.
Sets:  C  = ADV-409 as published (counted == Y);
       A  = second coder as returned (counted_under_rules == Y);
       A' = A after the P35 rule (tier L) is applied mechanically to the second coder's own onset ages (post hoc, labelled);
       B  = SCI-resolved table (TABLE_ADV411_SET_B.tsv, counted == Y)."""
import sys, csv
from math import comb
from collections import Counter

TIER_L_PMIDS = {"26961412", "34826216", "38348743", "21962519", "38214769"}  # second coder's own onset: 8-10 wk, 8-16 wk, ~3 mo, >6 mo, >2 mo

def rd(p):
    return list(csv.DictReader(open(p), delimiter="\t"))

def cdf(k, n, p): return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k + 1))
def bis(f, lo=0.0, hi=1.0):
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m): lo = m
        else: hi = m
    return (lo + hi) / 2
def cp(k, n):
    lo = 0.0 if k == 0 else bis(lambda p: (1 - cdf(k - 1, n, p)) < 0.025)
    hi = 1.0 if k == n else bis(lambda p: cdf(k, n, p) > 0.025)
    return lo, hi
def fmt(k, n):
    if n == 0: return "n/a"
    lo, hi = cp(k, n); return f"{k}/{n} = {k/n:.3f} [{lo:.3f}, {hi:.3f}]"

def norm(r, pm, cls, out, st, dep, cnt, sp="mouse"):
    return dict(pmid=r[pm], cls=r[cls], out=r[out], st=r[st], dep=r[dep], cnt=cnt, sp=r[sp] if sp in r else "mouse")

c409 = [dict(pmid=r["pmid"], cls=r["class"], out=r["outcome"], st=r["stratum"], dep=r["depth"], cnt=r["counted"], sp=r["species"], pup=r["pup_label"]) for r in rd(sys.argv[1])]
sc = [dict(pmid=r["pmid"], cls=r["readout_class"], out=r["outcome"], st=r["stratum"], dep=r["depth"], cnt=r["counted_under_rules"], sp=r["species"], pup=r["pup_label"]) for r in rd(sys.argv[2])]
sb = [dict(pmid=r["pmid"], cls=r["class"], out=r["outcome"], st=r["stratum"], dep=r["depth"], cnt=r["counted"], sp=r["species"], pup=r["pup_label"]) for r in rd(sys.argv[3])]

C = [r for r in c409 if r["cnt"] == "Y"]
A = [r for r in sc if r["cnt"] == "Y"]
Ap = [r for r in A if r["pmid"] not in TIER_L_PMIDS]
B = [r for r in sb if r["cnt"] == "Y"]
sets = [("C: ADV-409 as published", C), ("A: second coder as returned", A), ("A': A with the P35 rule applied (post hoc)", Ap), ("B: SCI-resolved by sentence", B)]

def block(label, rs):
    c = Counter(r["out"] for r in rs); n = len(rs)
    dn = c["deficit"] + c["none"] + c["opposite"] + c["mixed"]
    anyd = c["deficit"] + c["opposite"] + c["altered-other"]
    return (f"| {label} | {n} | {c['deficit']} | {c['none']} | {c['opposite']} | {c['mixed']} | {c['altered-other']} | "
            f"{fmt(c['deficit'], dn)} | {fmt(c['deficit'] + c['mixed'], dn)} | {fmt(anyd, n)} |")
HDR = ("| cell | n | deficit | none | opposite | mixed | altered-other | direction share lower | direction share upper | any-difference |\n"
       "|---|---|---|---|---|---|---|---|---|---|")
for name, S in sets:
    print(f"\n## Set {name}\ncells {len(S)}; papers {len(set(r['pmid'] for r in S))}; species {dict(Counter(r['sp'] for r in S))}; strata {dict(Counter(r['st'] for r in S))}")
    print(HDR)
    print(block("ALL", S))
    for k in ["neuronal", "interneuron", "oligo", "astro", "metabolic", "signalling"]:
        print(block(k, [r for r in S if r["cls"] == k]))
    for k in ["G", "N"]:
        print(block("stratum " + k, [r for r in S if r["st"] == k]))
    for k in ["abstract", "body"]:
        print(block("depth " + k, [r for r in S if r["dep"] == k]))
    pup = Counter(r.get("pup", "-") for r in S)
    print("PUP labels among counted cells:", {k: v for k, v in pup.items() if k not in ("-", "")})
    # paper-level check: one cell per (paper, class), modal outcome, tie -> mixed
    d = {}
    for r in S: d.setdefault((r["pmid"], r["cls"]), []).append(r["out"])
    pl = []
    for k, v in d.items():
        cc = Counter(v).most_common(); m = "mixed" if len(cc) > 1 and cc[0][1] == cc[1][1] else cc[0][0]
        pl.append(dict(out=m))
    print(block("paper-level (paper, class)", pl))
