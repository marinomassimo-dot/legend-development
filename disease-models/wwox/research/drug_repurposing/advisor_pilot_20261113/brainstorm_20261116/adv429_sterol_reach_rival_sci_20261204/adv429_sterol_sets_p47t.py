#!/usr/bin/env python3
"""ADV-429: SREBP-2 target-set statistic on the P47T knock-in deposit (GSE215425), by region, same statistic as ADV-352.

Usage: python3 -I adv429_sterol_sets_p47t.py --code DIR_OF_adv351_reproduce --counts GSE215425_processed_data.csv.gz --out DIR
Replicate unit: animal (libraries are one per animal per region). Effect = mean log2(CPM+1) knockin minus WT.
Lists frozen before this run (PREDICTIONS_ADV429_FIXED_BEFORE_COMPUTING.md; lists copied from ADV-352 and ADV-303):
SREBP2_TARGETS and SREBP1_LIPOGENIC from adv352_srebp.py; MATURE_OL from stage_markers_adv303.py.
"""
import argparse
import csv
import gzip
import os
import sys

import numpy as np

ap = argparse.ArgumentParser(description=__doc__)
for k in ("code", "counts", "out"):
    ap.add_argument("--" + k, required=True)
a = ap.parse_args()
sys.path.insert(0, os.path.abspath(a.code))
import adv351_reproduce as R  # noqa: E402

os.makedirs(a.out, exist_ok=True)
SETS = {
    "SREBP2_TARGETS": "Hmgcs1 Hmgcr Mvk Pmvk Mvd Idi1 Fdps Fdft1 Sqle Lss Cyp51 Msmo1 Nsdhl Sc5d Dhcr7 Dhcr24 Ldlr Insig1 Pcsk9 Stard4".split(),
    "SREBP2_NOT_SYNTHESIS": "Ldlr Insig1 Pcsk9 Stard4".split(),
    "SREBP1_LIPOGENIC": "Fasn Acaca Acly Scd1 Scd2 Elovl6 Gpam Me1 Fads1 Fads2".split(),
}
MATURE = ["Mbp", "Plp1", "Mobp", "Mog", "Mag", "Mal", "Opalin", "Aspa", "Ermn", "Klk6", "Cnp"]

with gzip.open(a.counts, "rt") as fh:
    rd = csv.reader(fh, delimiter="\t")
    hdr = next(rd)
    rows = list(rd)
samples = hdr[2:]
genes_all = [r[1] for r in rows]
dup = len(genes_all) - len(set(genes_all))
mat = np.array([[float(x) for x in r[2:]] for r in rows])
# duplicate symbols: keep the row with the larger total count (recorded)
keep_idx = {}
for i, g in enumerate(genes_all):
    if g not in keep_idx or mat[i].sum() > mat[keep_idx[g]].sum():
        keep_idx[g] = i
order = sorted(keep_idx.values())
genes = [genes_all[i] for i in order]
mat = mat[order]
cpm = mat / mat.sum(0, keepdims=True) * 1e6
col = {s: j for j, s in enumerate(samples)}

out_rows = []
animal_rows = []
facts = [("duplicate_symbol_rows_collapsed", dup), ("genes_after_collapse", len(genes)), ("libraries", len(samples))]
for reg in ("PFC", "CTX", "HPC", "CB"):
    wt = [s for s in samples if s.startswith(reg + "_WT/WT")]
    ko = [s for s in samples if s.startswith(reg + "_P47T/P47T")]
    c = R.Contrast("P47T_" + reg, "mouse", "animal", genes, cpm, samples, wt, ko)
    o = c.obs_label
    for name, gl in SETS.items():
        idx = c.idx(gl)
        e = c.eff[idx]
        rbs, meds = c.perm(idx)
        rb = R.rb_from_ranks(c.ranks, idx)
        out_rows.append((reg, f"{len(wt)}v{len(ko)}", name, len(idx), int((e < 0).sum()), R.fmt(float(np.median(e))), R.fmt(rb),
                         int((rbs >= rbs[o] - 1e-12).sum()), int((rbs <= rbs[o] + 1e-12).sum()), len(rbs)))
    # single genes used in earlier notes
    sq = c.eff[c.ix["Sqle"]]
    facts.append((f"{reg}_Sqle_log2_ko_minus_wt", R.fmt(float(sq))))
    # per-animal scores: z of log2CPM across the region's libraries, mean over set genes
    def zscore(gl):
        ii = c.idx(gl)
        X = c.X[ii]
        Z = (X - X.mean(1, keepdims=True)) / np.where(X.std(1, keepdims=True) == 0, 1, X.std(1, keepdims=True))
        return Z.mean(0), len(ii)
    s2, n2 = zscore(SETS["SREBP2_TARGETS"])
    mo, nm = zscore(MATURE)
    labels = c.samples
    g = np.array([1 if "P47T" in l else 0 for l in labels])
    def spearman(x, y):
        rx, ry = R.avg_ranks(np.asarray(x)), R.avg_ranks(np.asarray(y))
        return float(np.corrcoef(rx, ry)[0, 1])
    pooled = spearman(s2, mo)
    # genotype-centred: remove genotype means, then Spearman of residuals
    s2c = s2 - np.array([s2[g == k].mean() for k in g])
    moc = mo - np.array([mo[g == k].mean() for k in g])
    centred = spearman(s2c, moc)
    ko_only = spearman(s2[g == 1], mo[g == 1])
    wt_only = spearman(s2[g == 0], mo[g == 0])
    facts.append((f"{reg}_corr_sterolset_vs_matureOL_pooled_centred_koonly_wtonly", f"{pooled:.3f} {centred:.3f} {ko_only:.3f} {wt_only:.3f} (n {len(labels)}; set genes {n2}, mature genes {nm})"))
    # genotype difference of the mature-OL score and of the sterol score in z units (mean KI minus mean WT)
    facts.append((f"{reg}_mean_z_diff_sterol_and_matureOL", f"{s2[g==1].mean()-s2[g==0].mean():.3f} {mo[g==1].mean()-mo[g==0].mean():.3f}"))
    for l, x, y in zip(labels, s2, mo):
        animal_rows.append((reg, l, f"{x:.3f}", f"{y:.3f}"))

with open(os.path.join(a.out, "set_statistics_p47t.tsv"), "w") as f:
    f.write("region\tn_wt_v_ki\tset\tn_genes\tn_down\tmedian_log2\trank_biserial\tperm_rank_ge_obs\tperm_rank_le_obs\tlabelings\n")
    for r in out_rows:
        f.write("\t".join(map(str, r)) + "\n")
with open(os.path.join(a.out, "per_animal_scores_p47t.tsv"), "w") as f:
    f.write("region\tlibrary\tsterol_set_z\tmature_ol_z\n")
    for r in animal_rows:
        f.write("\t".join(r) + "\n")
with open(os.path.join(a.out, "run_facts_p47t.tsv"), "w") as f:
    for k, v in facts:
        f.write(f"{k}\t{v}\n")
print(open(os.path.join(a.out, "set_statistics_p47t.tsv")).read())
print(open(os.path.join(a.out, "run_facts_p47t.tsv")).read())
