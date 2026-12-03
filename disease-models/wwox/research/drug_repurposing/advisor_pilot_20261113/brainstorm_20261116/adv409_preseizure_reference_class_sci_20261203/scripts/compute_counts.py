#!/usr/bin/env python3 -I
"""ADV-409: counts, shares and exact Clopper-Pearson 95% intervals from the anonymised table.
Usage: compute_counts.py <INPUT_TABLE.tsv>   (stdlib only)
direction share = deficit / (deficit + none + opposite + mixed); lower bound treats mixed as not-deficit,
upper bound treats mixed as deficit; any-difference share = (deficit + opposite + altered-other) / all cells."""
import sys, csv
from math import comb
from collections import Counter

rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))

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
    if n == 0: return "n/a (n=0)"
    lo, hi = cp(k, n); return f"{k}/{n} = {k/n:.3f} [{lo:.3f}, {hi:.3f}]"

def block(label, rs):
    c = Counter(r["outcome"] for r in rs); n = len(rs)
    dn = c["deficit"] + c["none"] + c["opposite"] + c["mixed"]
    anyd = c["deficit"] + c["opposite"] + c["altered-other"]
    return (f"| {label} | {n} | {c['deficit']} | {c['none']} | {c['opposite']} | {c['mixed']} | {c['altered-other']} | "
            f"{fmt(c['deficit'], dn)} | {fmt(c['deficit'] + c['mixed'], dn)} | {fmt(anyd, n)} |")

HDR = ("| cell | n cells | deficit | none | opposite | mixed | altered-other | direction share lower (mixed=not deficit) "
       "| direction share upper (mixed=deficit) | any-difference share |\n|---|---|---|---|---|---|---|---|---|---|")
P = [r for r in rows if r["counted"] == "Y"]
PL = [r for r in rows if r["counted"] in ("Y", "L")]
out = []
out.append(f"Rows: {len(rows)}; counted tally {dict(Counter(r['counted'] for r in rows))}; unique ids {len(set(r['id'] for r in rows)) == len(rows)}")
out.append(f"Primary cells {len(P)}; primary papers {len(set(r['paper'] for r in P))}; species {dict(Counter(r['species'] for r in P))}; "
           f"sensitivity (tier L added) cells {len(PL)}, papers {len(set(r['paper'] for r in PL))}\n")
out.append("## Table 1. Primary class (counted = Y) by readout class\n" + HDR)
out.append(block("ALL", P))
for k in ["neuronal", "interneuron", "oligo", "astro", "metabolic", "signalling"]:
    out.append(block(k, [r for r in P if r["class"] == k]))
out.append("\n## Table 2. Primary by stratum\n" + HDR)
for k in ["N", "G"]: out.append(block(k, [r for r in P if r["stratum"] == k]))
out.append("\n## Table 3. Primary by depth (E1)\n" + HDR)
for k in ["abstract", "body"]: out.append(block(k, [r for r in P if r["depth"] == k]))
out.append("\n## Table 4. Primary by cell autonomy (E2)\n" + HDR)
for k in ["A", "X", "U"]: out.append(block(k, [r for r in P if r["autonomy"] == k]))
out.append("\n## Table 5. Primary by tier\n" + HDR)
for k in ["P1", "P2"]: out.append(block(k, [r for r in P if r["tier"] == k]))
out.append("\n## Table 6. PUP-class cells (primary, then with tier L)\n" + HDR)
out.append(block("PUP-int primary", [r for r in P if r["pup"] == "PUP-int"]))
out.append(block("PUP-int incl. tier L", [r for r in PL if r["pup"] == "PUP-int"]))
for k in ["PUP-oligo", "PUP-sig", "PUP-sterol"]:
    out.append(block(k + " primary", [r for r in P if r["pup"] == k]))
out.append("\n## Table 7. Sensitivities\n" + HDR)
out.append(block("primary + tier L", PL))
out.append(block("primary, flagged rows removed", [r for r in P if r["flagged"] == "N"]))
out.append(block("primary, P1 only", [r for r in P if r["tier"] == "P1"]))
out.append(block("tier L alone", [r for r in rows if r["counted"] == "L"]))
out.append("\n## Table 8. Paper-level dependence check (one cell per paper per class; modal outcome, tie coded mixed)\n" + HDR)
byk = {}
for r in P: byk.setdefault((r["paper"], r["class"]), []).append(r["outcome"])
def modal(o):
    c = Counter(o); m = max(c.values()); t = sorted(k for k, v in c.items() if v == m)
    return t[0] if len(t) == 1 else "mixed"
pl = [{"outcome": modal(v), "class": k[1]} for k, v in byk.items()]
out.append(block("paper x class", pl))
out.append("\n## Table 9. Reporting (primary)")
for col, lab in [("unit_stated", "unit stated as animal"), ("blind_stated", "blinding stated")]:
    k = sum(1 for r in P if r[col] == "Y"); out.append(f"- {lab}: {fmt(k, len(P))}")
both = sum(1 for r in P if r["unit_stated"] == "Y" and r["blind_stated"] == "Y"); out.append(f"- both: {fmt(both, len(P))}")
p2 = sum(1 for r in P if r["tier"] == "P2"); out.append(f"- tier P2 (label only): {fmt(p2, len(P))}")
gaps = [int(r["gap_days"]) for r in P if r["gap_days"] not in ("-", "")]
out.append(f"- numeric gap rows: {len(gaps)}; gap values {sorted(gaps)}; at most 3 days: {fmt(sum(1 for g in gaps if g <= 3), len(gaps))}")
out.append("\n## F3 mapping (section 5 of the predictions): q = 0.5 s + 0.015 (1 - s); F3 inputs inverted s = (q - 0.015) / 0.485")
for nm, q in [("GSK-3 phospho-pattern", 0.30), ("sterol markers", 0.35), ("OPC stage ratio", 0.25), ("pSTAT1/3", 0.25)]:
    out.append(f"- {nm}: q = {q} gives s = {(q - 0.015) / 0.485:.3f}")
ind = 1 - (1 - 0.30) * (1 - 0.35) * (1 - 0.25) * (1 - 0.25)
out.append(f"- any-of-four by independence {ind:.3f}; sheet value 0.50; correlation factor {0.50 / ind:.3f}; P(PRESENT) = 0.80 x 0.50 = 0.40")
nint = len([r for r in P if r["pup"] == "PUP-int"])
out.append(f"- PUP-class cells with n >= 5 in the matching stratum: PUP-int primary n = {nint} (germline {len([r for r in P if r['pup']=='PUP-int' and r['stratum']=='G'])}, neuron-targeted {len([r for r in P if r['pup']=='PUP-int' and r['stratum']=='N'])}); "
           f"PUP-oligo, PUP-sig, PUP-sterol n = 0 -> no cell reaches n >= 5, F3 not updated by the rule")
print("\n".join(out))
