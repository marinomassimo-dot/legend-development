#!/usr/bin/env python3
"""ADV-518: recompute the Grik1 insert-fraction numbers on the perampanel card from the
library-level table (perampanel_kainate_20261123/results/isoforms.tsv) and the class weights.
Usage: recompute_grik1.py <results dir>   (no network, no dose)."""
import csv, itertools, sys
from collections import defaultdict

C = sys.argv[1]
rows = list(csv.DictReader(open(C + "/isoforms.tsv"), delimiter="\t"))
by = defaultdict(list)
for r in rows:
    by[r["model"]].append(r)


def num(r, k):
    return float(r[k])


def frac(r):
    return num(r, "insert_TPM") / (num(r, "insert_TPM") + num(r, "skip_TPM"))


def lower(r):
    return num(r, "insert_TPM") / (num(r, "insert_TPM") + num(r, "skip_TPM") + num(r, "other_TPM"))


def upper(r):
    return (num(r, "insert_TPM") + num(r, "other_TPM")) / (num(r, "insert_TPM") + num(r, "skip_TPM") + num(r, "other_TPM"))


def mean(x):
    return sum(x) / len(x)


def arms(rs, fn):
    return [fn(r) for r in rs if r["arm"] == "control"], [fn(r) for r in rs if r["arm"] == "KO"]


for m, rs in by.items():
    c, k = arms(rs, frac)
    print(m, "ctrl %.4f KO %.4f delta %.3f pts n=%d/%d" % (mean(c), mean(k), 100 * (mean(k) - mean(c)), len(c), len(k)))
    loo = []
    for j in range(len(rs)):
        sub = [r for i, r in enumerate(rs) if i != j]
        a, b = arms(sub, frac)
        if a and b:
            loo.append(100 * (mean(b) - mean(a)))
    print("  leave-one-out %.2f to %.2f" % (min(loo), max(loo)))
    cl, kl = arms(rs, lower)
    cu, ku = arms(rs, upper)
    print("  all unclassified TPM adversarial %.2f to %.2f" % (100 * (mean(kl) - mean(cu)), 100 * (mean(ku) - mean(cl))))
    lo, hi = [], []
    for j in range(len(rs)):
        sub = [r for i, r in enumerate(rs) if i != j]
        cl, kl = arms(sub, lower)
        cu, ku = arms(sub, upper)
        if cl and kl:
            lo.append(100 * (mean(kl) - mean(cu)))
            hi.append(100 * (mean(ku) - mean(cl)))
    print("  both together %.2f to %.2f" % (min(lo), max(hi)))
    if m == "neuronal_hippocampus":
        fr = [frac(r) for r in rs]
        assert [r["arm"] for r in rs] == ["control", "control", "KO", "KO", "KO"]
        obs = mean(fr[2:]) - mean(fr[:2])
        d = []
        for ctrl in itertools.combinations(range(5), 2):
            ko = [i for i in range(5) if i not in ctrl]
            d.append(mean([fr[i] for i in ko]) - mean([fr[i] for i in ctrl]))
        print("  relabelings", len(d), "equal-or-larger positive", sum(x >= obs - 1e-12 for x in d),
              "equal-or-larger absolute", sum(abs(x) >= abs(obs) - 1e-12 for x in d))
        print("  insert TPM mean ctrl %.3f KO %.3f" % (mean([num(r, "insert_TPM") for r in rs[:2]]), mean([num(r, "insert_TPM") for r in rs[2:]])))

w = list(csv.DictReader(open(C + "/class_weights.tsv"), delimiter="\t"))
c = {r["class"]: float(r["fraction"]) for r in w if r["pool"] == "ctrl"}
k = {r["class"]: float(r["fraction"]) for r in w if r["pool"] == "ko"}
print("class weights sum ctrl %.4f ko %.4f" % (sum(c.values()), sum(k.values())))
print("total variation distance %.4f" % (0.5 * sum(abs(k[x] - c[x]) for x in c)))
