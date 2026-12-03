#!/usr/bin/env python3
"""ADV-394 POST HOC (not pre-declared; written after the primary S1/S2 values were read).

Question: the Vex-seq reporters are cassette exons with very different reference inclusion; a change of
10 points is easy from a reference PSI near 50 and impossible downward from near 0. The target exon of
the forecast is a near-constitutive exon. So: reference PSI implied by the table = mean_PSI - delta_PSI
(assumes delta_PSI = variant PSI minus the reference-allele PSI of the same reporter family; checked only
by plausibility, 0 to 100). Split sets at implied reference PSI >= 70 (threshold chosen post hoc; 60 and 80
also printed so the choice can be judged).

Usage: python3 -I post_hoc_baseline.py <deposit dir> <S1 rows tsv from compute_prior.py> <out dir>
Re-uses compute_prior.py's placement logic by importing nothing: it re-derives positions the same way.
"""
import csv, sys, os, math, collections

D, S1F, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
comp = str.maketrans("ACGT", "TGCA")


def cdf(x, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(x + 1))


def cp(k, n, alpha=0.05):
    if n == 0:
        return (float("nan"), float("nan"))
    lo = 0.0
    if k > 0:
        a, b = 0.0, 1.0
        for _ in range(100):
            m = (a + b) / 2
            if 1 - cdf(k - 1, n, m) < alpha / 2:
                a = m
            else:
                b = m
        lo = (a + b) / 2
    hi = 1.0
    if k < n:
        a, b = 0.0, 1.0
        for _ in range(100):
            m = (a + b) / 2
            if cdf(k, n, m) > alpha / 2:
                a = m
            else:
                b = m
        hi = (a + b) / 2
    return lo, hi


seq = {}
for r in csv.DictReader(open(os.path.join(D, "preprocess_data_68_97_final_sequences_fixed.tsv")), delimiter="\t"):
    if r["reference"] != "Control":
        seq.setdefault("_".join([r["chromosome"], r["position"], r["reference"], r["alternative"]]), r)

rows = []
for d in csv.DictReader(open(os.path.join(D, "processed_files_delta_PSI_values.tsv")), delimiter="\t"):
    r = seq.get(d["variant"])
    if r is None or len(r["reference"]) != 1 or len(r["alternative"]) != 1:
        continue
    pos = int(r["position"]); eu = int(r["Exon up"]); ed = int(r["Exon down"])
    first, last = (eu, ed) if r["strand"] == "+" else (ed, eu)
    ex_len = ed - eu + 1
    rel = pos - first + 1 if r["strand"] == "+" else first - pos + 1
    if rel < 1 or rel > ex_len:
        continue
    cls = "first" if rel == 1 else ("last" if rel == ex_len else "internal")
    base = float(d["mean_PSI"]) - float(d["delta_PSI"])
    rows.append((cls, base, float(d["delta_PSI"]), d["variant"]))

print("implied reference PSI outside 0..100 (plausibility check):", sum(1 for x in rows if x[1] < -1 or x[1] > 101), "of", len(rows))
out = ["class\tbaseline_cut\tstratum\tn\tk10\tfrac10\tCP_lo\tCP_hi\tk20\tfrac20"]
for cut in (60, 70, 80):
    for cls in ("first", "last", "internal"):
        for lab, sel in ((">=%d" % cut, lambda b: b >= cut), ("<%d" % cut, lambda b: b < cut)):
            xs = [x for x in rows if x[0] == cls and sel(x[1])]
            n = len(xs); k10 = sum(1 for x in xs if abs(x[2]) >= 10); k20 = sum(1 for x in xs if abs(x[2]) >= 20)
            lo, hi = cp(k10, n)
            out.append("%s\t%d\t%s\t%d\t%d\t%.3f\t%.3f\t%.3f\t%d\t%.3f" % (cls, cut, lab, n, k10, k10 / n if n else float("nan"), lo, hi, k20, k20 / n if n else float("nan")))
print("\n".join(out))
open(os.path.join(OUT, "post_hoc_baseline_strata.tsv"), "w").write("\n".join(out) + "\n")
print("\nS1 rows with implied reference PSI:")
for x in rows:
    if x[0] == "first":
        print("%s\tref_PSI~%.1f\tdelta=%.2f" % (x[3], x[1], x[2]))
