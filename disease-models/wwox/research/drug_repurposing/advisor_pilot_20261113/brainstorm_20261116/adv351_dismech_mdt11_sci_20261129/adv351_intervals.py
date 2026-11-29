#!/usr/bin/env python3
"""ADV-351 post hoc (labelled): nucleus-level intervals for the single pool per arm, and an ambient-RNA regression.

Usage: python3 -I adv351_intervals.py --code DIR_OF_adv351_reproduce --geo DIR --out DIR
Nuclei are not replicates (one pool per arm): every interval below is a nucleus-level description, not biological replication.
"""
import argparse
import math
import os
import sys

import numpy as np

ap = argparse.ArgumentParser(description=__doc__)
for k in ("code", "geo", "out"):
    ap.add_argument("--" + k, required=True)
a = ap.parse_args()
sys.path.insert(0, os.path.abspath(a.code))
import adv351_reproduce as R  # noqa: E402

rng = np.random.default_rng(R.SEED)
nu = R.Nuclei(a.geo)
rows = []
for rule, lab in (("R1", nu.assign_r1()), ("R2", nu.assign_r2())):
    n = [int((nu.arm == 0).sum()), int((nu.arm == 1).sum())]
    for name, classes in (("oligodendrocyte", ["oligodendrocyte"]), ("oligodendrocyte+COP_NFOL", ["oligodendrocyte", "COP_NFOL"]),
                          ("OPC", ["OPC"]), ("endothelial", ["endothelial"]), ("excitatory", ["excitatory"]),
                          ("astrocyte", ["astrocyte"])):
        k = [int((np.isin(lab, classes) & (nu.arm == x)).sum()) for x in (0, 1)]
        orr = (k[1] / (n[1] - k[1])) / (k[0] / (n[0] - k[0]))
        se = math.sqrt(1 / k[0] + 1 / (n[0] - k[0]) + 1 / k[1] + 1 / (n[1] - k[1]))
        rows.append((rule, name, k[0], n[0], k[1], n[1], R.fmt(orr, 2), R.fmt(math.exp(math.log(orr) - 1.96 * se), 2),
                     R.fmt(math.exp(math.log(orr) + 1.96 * se), 2)))
R.write(a.out, "composition_odds_nucleus_level.tsv", ["rule", "class", "ctrl_n", "ctrl_total", "ko_n", "ko_total", "odds_ratio_ko_vs_ctrl",
        "wald_95_low", "wald_95_high"], rows)

lab = nu.assign_r1()
exc = lab == "excitatory"
oli = lab == "oligodendrocyte"
opc = lab == "OPC"
st = nu.per_gene_class(exc)
rb = st["rb"]
ok = np.isfinite(rb) & (((st["det"][0] * (nu.arm[exc] == 0).sum() + st["det"][1] * (nu.arm[exc] == 1).sum()) / exc.sum()) > 0.05)


def ctrl_mean(mask):
    m = mask & (nu.arm == 0)
    out = np.zeros(len(nu.genes))
    sel = m[nu.c]
    s = np.bincount(nu.r[sel], weights=nu.ln[sel], minlength=len(nu.genes))
    return s / m.sum()


me, mo, mp = ctrl_mean(exc), ctrl_mean(oli), ctrl_mean(opc)
out = []
for name, other in (("oligodendrocyte", mo), ("OPC", mp)):
    enrich = other - me
    x, y = enrich[ok], rb[ok]
    slope = float(np.polyfit(x, y, 1)[0])
    r = float(np.corrcoef(x, y)[0, 1])
    out.append((name, "slope of excitatory rank-biserial on (control mean in class minus control excitatory mean)", R.fmt(slope, 4), R.fmt(r, 3), int(ok.sum())))
for g in ("Cntn1", "Wwox"):
    i = nu.ix[g]
    for nm, other in (("oligodendrocyte", mo), ("OPC", mp)):
        out.append((g, f"control mean log1p(cp10k) excitatory vs {nm}", R.fmt(float(me[i]), 3), R.fmt(float(other[i]), 3), ""))
R.write(a.out, "ambient_regression.tsv", ["item", "what", "value1", "value2", "n_genes"], out)

# bootstrap of nuclei for Cntn1 rank-biserial in excitatory nuclei and for the sterol-set mean in astrocytes
def boot(gene_list, mask, n_boot=300):
    cells = np.flatnonzero(mask)
    arms = nu.arm[cells]
    idx = {g: nu.row(g) for g in gene_list if g in nu.ix}
    vals = []
    for _ in range(n_boot):
        s0 = rng.choice(cells[arms == 0], (arms == 0).sum())
        s1 = rng.choice(cells[arms == 1], (arms == 1).sum())
        v = []
        for g, row in idx.items():
            x = np.r_[row[s0], row[s1]]
            rk = R.avg_ranks(x)
            n0 = len(s0)
            u = rk[n0:].sum() - len(s1) * (len(s1) + 1) / 2
            v.append(2 * u / (len(s0) * len(s1)) - 1)
        vals.append(np.mean(v))
    return np.percentile(vals, [2.5, 50, 97.5])


b = []
for nm, genes, mask in (("Cntn1 excitatory", ["Cntn1"], exc), ("Cntn1 OPC", ["Cntn1"], opc), ("Apoe excitatory", ["Apoe"], exc),
                        ("STEROL_REPORT19 mean rb astrocyte", R.REPORT19, lab == "astrocyte"),
                        ("STEROL_REPORT19 mean rb excitatory", R.REPORT19, exc)):
    lo, mid, hi = boot(genes, mask)
    b.append((nm, R.fmt(float(lo), 3), R.fmt(float(mid), 3), R.fmt(float(hi), 3), "nucleus resampling, 300 draws, descriptive"))
R.write(a.out, "nucleus_bootstrap_intervals.tsv", ["quantity", "low_2.5", "median", "high_97.5", "note"], b)
print("done")
