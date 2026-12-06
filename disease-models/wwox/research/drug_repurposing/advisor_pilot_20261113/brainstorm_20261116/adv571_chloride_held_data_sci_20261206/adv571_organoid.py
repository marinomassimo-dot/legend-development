#!/usr/bin/env python3
"""ADV-571 addendum 1: GSE156243 human WWOX-knockout cerebral organoids (15 weeks, hESC line WiBR3), raw Salmon counts, 4 KO against 2 WT organoid samples.
Statistic fixed in PREREGISTRATION_ADV571_20261206.md (Addendum 1): log2(CPM + 0.5), mean KO minus mean WT; range over all (KO, WT) pairs; no test.
Usage: adv571_organoid.py <GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz> <out.tsv>"""
import sys, gzip
import numpy as np
if len(sys.argv) != 3 or sys.argv[1] in ("-h", "--help"):
    print(__doc__)
    raise SystemExit(0)
f = gzip.open(sys.argv[1], "rt")
head = f.readline().rstrip("\n").split("\t")
names = head[1:]
rows = {}
for l in f:
    p = l.rstrip("\n").split("\t")
    rows[p[0]] = np.array(p[1:], dtype=float)
M = np.array(list(rows.values()))
lib = M.sum(0)
print("samples", names, "library sums", [int(x) for x in lib])
ko = [names.index(n) for n in names if n.startswith("cko")]
wt = [names.index(n) for n in names if n.startswith("cwt")]
PANEL = ("SLC12A5 SLC12A2 SLC12A6 SLC12A7 WNK1 STK39 OXSR1 GABRA1 GABRA2 GABRA3 GABRA4 GABRA5 GABRB1 GABRB2 GABRB3 GABRG1 GABRG2 GABRG3 GABRD "
         "MAP2 SYT1 GAD1 GAD2 SLC17A7 MBP PLP1 WWOX").split()
out = [["gene", "status", "counts_KO", "counts_WT", "cpm_KO_mean", "cpm_WT_mean", "delta_log2_KO_minus_WT", "pair_range_lo", "pair_range_hi", "all_KO_below_all_WT", "all_KO_above_all_WT"]]
cpm = {}
for g in PANEL:
    if g not in rows:
        out.append([g, "absent", "", "", "", "", "", "", "", "", ""])
        continue
    c = rows[g] / lib * 1e6
    cpm[g] = c
    lk, lw = np.log2(c[ko] + 0.5), np.log2(c[wt] + 0.5)
    pairs = lk[:, None] - lw[None, :]
    out.append([g, "measured", ";".join("%d" % x for x in rows[g][ko]), ";".join("%d" % x for x in rows[g][wt]), "%.2f" % c[ko].mean(), "%.2f" % c[wt].mean(),
                "%+.2f" % (lk.mean() - lw.mean()), "%+.2f" % pairs.min(), "%+.2f" % pairs.max(), bool(c[ko].max() < c[wt].min()), bool(c[ko].min() > c[wt].max())])
if all(g in cpm for g in ("GABRA1", "GABRA2", "GABRA3")):
    R = np.log2((cpm["GABRA1"] + 1e-9) / (cpm["GABRA2"] + cpm["GABRA3"] + 1e-9))
    print("R_h per sample", dict(zip(names, ["%.2f" % x for x in R])), "KO minus WT mean %+.2f" % (R[ko].mean() - R[wt].mean()))
with open(sys.argv[2], "w") as g:
    for r in out:
        g.write("\t".join(str(x) for x in r) + "\n")
