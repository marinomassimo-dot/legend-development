#!/usr/bin/env python3 -I
"""ADV-410: compare the ADV-408 coding (A) with the second coder's table (B), cell by cell.
Usage: compare_codings.py <A_TABLE.tsv> <B_TABLE.tsv> <OUT_DIR>   (stdlib only)
Writes OUT_DIR/B_AS_A_FORMAT.tsv (B converted to the A column layout, for compute_counts.py),
OUT_DIR/compare_output.txt and OUT_DIR/disagreements.tsv."""
import csv, sys, os
from math import comb
from collections import Counter, defaultdict

A_path, B_path, out = sys.argv[1:4]

def cp(k, n):
    def cdf(kk, nn, p):
        return sum(comb(nn, i) * p**i * (1 - p)**(nn - i) for i in range(0, kk + 1))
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

# ---- load A (counted = Y only)
A = [r for r in csv.DictReader(open(A_path), delimiter="\t") if r["counted"] == "Y"]
# ---- load B (table above '## Route log')
lines = []
for ln in open(B_path):
    if ln.startswith("## Route log"):
        break
    if ln.strip():
        lines.append(ln.rstrip("\n"))
B = list(csv.DictReader(lines, delimiter="\t"))

def stratum_b(r):
    s, sub = r["stratum"].strip(), r.get("stratum_sub", "-").strip()
    if s == "A":
        return "A-LowMg" if "low" in sub.lower() else "A-other"
    return s

def region_class(x):
    x = x.lower()
    if "hippoc" in x or "ca1" in x or "ca3" in x or "subic" in x:
        return "hippocampus" if "entorh" not in x else "hippocampus+entorhinal"
    if "cortex" in x or "neocort" in x:
        return "neocortex"
    return "other"

def species_class(x):
    x = x.lower()
    return "mouse" if "mouse" in x and "rat" not in x else ("rat" if "rat" in x and "mouse" not in x and "guinea" not in x else "mixed")

OUTCOMES = ("abolished", "reduced", "unchanged", "increased")
fam = {}
for r in A:
    if r["family"] != "-":
        fam[r["pmid"]] = r["family"]

# B converted to A layout
conv = []
for i, r in enumerate(B, 1):
    ok = r["outcome"] in OUTCOMES and r["timing"].strip() == "E" and r["tier"].strip() in ("T1", "T2") and stratum_b(r) in ("G", "A-LowMg", "A-other", "O")
    flag = "Y" if ok else ("S" if r["outcome"] in OUTCOMES else "N")
    conv.append({"row": f"B{i:02d}", "pmid": r["pmid"].strip(), "year": "", "species": r["species"], "age_label": r["age_label"],
                 "tier": r["tier"].strip(), "region": r["region"], "stratum": stratum_b(r), "model": r["model_label"],
                 "family": fam.get(r["pmid"].strip(), "-") if r["block"].strip() == "AMPAR" else "-",
                 "block": r["block"].strip(), "timing": r["timing"].strip(), "outcome": r["outcome"], "depth": r["depth"],
                 "verified": r["verified"], "counted": flag, "note": r.get("note", "")})
cols = ["row", "pmid", "year", "species", "age_label", "tier", "region", "stratum", "model", "family", "block", "timing", "outcome", "depth", "verified", "counted", "note"]
with open(os.path.join(out, "B_AS_A_FORMAT.tsv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, delimiter="\t")
    w.writeheader()
    w.writerows(conv)

Bc = [r for r in conv if r["counted"] == "Y"]
# pair A and B cells within (pmid, block): same stratum first, then remaining in order
from itertools import count
ag, bg = defaultdict(list), defaultdict(list)
for r in A:
    ag[(r["pmid"], r["block"])].append(r)
for r in Bc:
    bg[(r["pmid"], r["block"])].append(r)
pairs, onlyA, onlyB = [], [], []
for k in sorted(set(ag) | set(bg)):
    la, lb = list(ag.get(k, [])), list(bg.get(k, []))
    for a in list(la):
        m = next((b for b in lb if b["stratum"] == a["stratum"]), None)
        if m:
            pairs.append((k, a, m)); la.remove(a); lb.remove(m)
    for a, b in zip(list(la), list(lb)):
        pairs.append((k, a, b)); la.remove(a); lb.remove(b)
    onlyA += [(k, a) for a in la]
    onlyB += [(k, b) for b in lb]

O = open(os.path.join(out, "compare_output.txt"), "w")
def P(*a):
    print(*a, file=O)
P("A cells (counted=Y):", len(A), "papers:", len({r["pmid"] for r in A}))
P("B rows:", len(B), "B rows counted (E, T1/T2, valid stratum, 4-category outcome):", len(Bc), "papers with a B counted cell:", len({r["pmid"] for r in Bc}))
P("B not-eligible / not_codable / other rows:", [(r["pmid"], r["outcome"], r["block"]) for r in conv if r["counted"] == "N"])
P("B timing-P or other S rows:", [(r["pmid"], r["block"], r["timing"], r["outcome"]) for r in conv if r["counted"] == "S"])
P(f"\nCELL SET: paired {len(pairs)} of {len(A)} A cells; only A {len(onlyA)}: {[(k, a['row'], a['stratum'], a['outcome']) for k, a in onlyA]}; only B {len(onlyB)}: {[(k, b['row'], b['stratum'], b['outcome']) for k, b in onlyB]}")

def lab(k, n):
    lo, hi = cp(k, n) if n else (0, 0)
    return f"{k}/{n}={k/n if n else float('nan'):.3f} [{lo:.3f},{hi:.3f}]"

fields = {
    "species": lambda a, b: species_class(a["species"]) == species_class(b["species"]),
    "tier": lambda a, b: a["tier"] == b["tier"],
    "region_class": lambda a, b: region_class(a["region"]) == region_class(b["region"]),
    "stratum": lambda a, b: a["stratum"] == b["stratum"],
    "outcome": lambda a, b: a["outcome"] == b["outcome"],
    "M1_binary": lambda a, b: (a["outcome"] in ("abolished", "reduced")) == (b["outcome"] in ("abolished", "reduced")),
    "depth": lambda a, b: a["depth"] == b["depth"],
    "timing": lambda a, b: a["timing"] == b["timing"],
}
dis = []
P("\nFIELD AGREEMENT on matched cells (exact category; species and region as classes):")
for fn, f in fields.items():
    agree = 0
    for k, a, b in pairs:
        if f(a, b):
            agree += 1
        else:
            dis.append((fn, k, a, b))
    P(f"  {fn}: {lab(agree, len(pairs))}")

# Cohen's kappa on outcome
n = len(pairs)
if n:
    ca = Counter(a["outcome"] for k, a, b in pairs)
    cb = Counter(b["outcome"] for k, a, b in pairs)
    po = sum(1 for k, a, b in pairs if a["outcome"] == b["outcome"]) / n
    pe = sum((ca[c] / n) * (cb[c] / n) for c in OUTCOMES)
    P(f"  Cohen kappa (outcome, 4 categories): {(po - pe) / (1 - pe) if pe < 1 else float('nan'):.3f} (po {po:.3f}, pe {pe:.3f})")
    P("  outcome confusion (A rows, B columns):")
    P("   " + "\t" + "\t".join(OUTCOMES))
    for x in OUTCOMES:
        P("   " + x + "\t" + "\t".join(str(sum(1 for k, a, b in pairs if a["outcome"] == x and b["outcome"] == y)) for y in OUTCOMES))
    d_dir = Counter()
    rank = {"abolished": 3, "reduced": 2, "unchanged": 1, "increased": 0}
    for fn, k, a, b in dis:
        if fn == "outcome":
            d_dir["B less" if rank[b["outcome"]] < rank[a["outcome"]] else "B more"] += 1
    P("  outcome disagreement direction (severity rank abolished > reduced > unchanged > increased):", dict(d_dir))
    m1 = Counter()
    for fn, k, a, b in dis:
        if fn == "M1_binary":
            m1["B toward persistence/rise" if b["outcome"] in ("unchanged", "increased") else "B toward reduction/abolition"] += 1
    P("  M1-relevant disagreements by direction:", dict(m1))

with open(os.path.join(out, "disagreements.tsv"), "w") as f:
    f.write("field\trows\tpmid\tblock\tA_value\tB_value\tA_row_note\tB_fragment_or_note\n")
    for fn, k, a, b in dis:
        av = {"species": a["species"], "tier": a["tier"], "region_class": a["region"], "stratum": a["stratum"], "outcome": a["outcome"], "M1_binary": a["outcome"], "depth": a["depth"], "timing": a["timing"]}[fn]
        bv = {"species": b["species"], "tier": b["tier"], "region_class": b["region"], "stratum": b["stratum"], "outcome": b["outcome"], "M1_binary": b["outcome"], "depth": b["depth"], "timing": b["timing"]}[fn]
        f.write(f"{fn}\t{a['row']}|{b['row']}\t{k[0]}\t{k[1]}\t{av}\t{bv}\t{a['note']}\t{b['note']}\n")
P("\nDisagreement rows written:", len(dis))
O.close()
print(open(os.path.join(out, "compare_output.txt")).read())
