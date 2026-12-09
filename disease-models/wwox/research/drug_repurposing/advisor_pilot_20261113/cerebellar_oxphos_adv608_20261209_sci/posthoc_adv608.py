"""ADV-608 POST HOC checks (not in the PREREG; written after the main run and labelled so in the RESULT).
(a) collinearity of the class scores with each other over the 7 cerebellar libraries;
(b) the protein-defined oligodendrocyte and astrocyte sets with every lipid or sterol gene removed (the marker lists carry
    Hmgcs1, Hsd17b7 and Gpd1 type genes, which move with the cholesterol and fatty-acid hallmarks);
(c) a glia composite (mean of the three protein-defined glial scores) and neuron-minus-glia, per definition;
(d) the other cerebellar hallmark bars (cholesterol, fatty acid, mTORC1, peroxisome) against the same glia composite and neuron score.
Usage: python3 -I posthoc_adv608.py <run_dir_with_per_animal_scores_adv608.tsv_and_marker_sets_adv608.tsv> <counts.csv.gz> <mh.gmt> <p47t_reanalysis_it12.py>
"""
import csv
import gzip
import sys

if len(sys.argv) != 5:
    print(__doc__)
    raise SystemExit(0)
import itertools
import math

import numpy as np

run, counts_p, gmt_p, it12_p = sys.argv[1:5]
src = open(it12_p).read().split("\n")
exec("\n".join(src[41:125]))  # IT12 helpers verbatim (spearman, tmm_factors, logcpm, ...)

sc = {}
for r in csv.DictReader(open(run + "/per_animal_scores_adv608.tsv"), delimiter="\t"):
    sc.setdefault(r["set"], {})[r["animal"]] = float(r["score_centred_log2cpm"])
animals = ["M3", "M2", "F5", "F4", "M6", "F8", "F10"]
geno = np.array([0, 0, 0, 0, 1, 1, 1])
V = {k: np.array([v[a] for a in animals]) for k, v in sc.items()}


def centred(v):
    o = v.copy()
    for g in (0, 1):
        o[geno == g] -= v[geno == g].mean()
    return o


rows = []
for d in ("M-cult", "M-CGN"):
    names = [d + "|" + c for c in ("NEURON", "ASTRO", "OLIGO", "MICRO")] + ["OXPHOS", "RNA|MATURE_ADV303"]
    for a, b in itertools.combinations(names, 2):
        rows.append([d, a, b, "%.2f" % spearman(V[a], V[b]), "%.2f" % spearman(centred(V[a]), centred(V[b]))])
with open(run + "/posthoc_collinearity_adv608.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["definition", "score_a", "score_b", "spearman_pooled_n7", "spearman_genotype_centred_n7"])
    w.writerows(rows)

# (b) recompute with lipid / sterol genes removed
with gzip.open(counts_p, "rt") as fh:
    rd = csv.reader(fh, delimiter="\t")
    head = next(rd)
    data = list(rd)
cols = head[2:]
sym = [r[1] for r in data]
C = np.array([[float(v) for v in r[2:]] for r in data])
by = {}
for i, s in enumerate(sym):
    if s not in by or C[i].sum() > C[by[s]].sum():
        by[s] = i
hall = {}
for line in open(gmt_p):
    p = line.rstrip("\n").split("\t")
    hall[p[0]] = set(g for g in p[2:] if g)
OX = sorted(hall["HALLMARK_OXIDATIVE_PHOSPHORYLATION"])
lipid = hall["HALLMARK_CHOLESTEROL_HOMEOSTASIS"] | hall["HALLMARK_FATTY_ACID_METABOLISM"] | hall["HALLMARK_PEROXISOME"] | hall["HALLMARK_ADIPOGENESIS"]
pref = ("Hmg", "Cyp51", "Sqle", "Fdps", "Idi1", "Lss", "Dhcr", "Sc5d", "Msmo1", "Nsdhl", "Hsd17b", "Ebp", "Mvk", "Pmvk", "Mvd", "Fdft1", "Insig", "Ldlr", "Acox", "Fabp", "Gpd1", "Acsl", "Elovl", "Scd", "Fasn", "Acly", "Acat")
cidx = [j for j, c in enumerate(cols) if c.startswith("CB_")]
assert [cols[j].split("_", 2)[2] for j in cidx] == animals
cnt = C[:, cidx]
f, ref = tmm_factors(cnt[cnt.sum(1) > 0])
lib_eff = cnt.sum(0) * f
lc = logcpm(cnt, lib_eff)
cpm_mean = (cnt / lib_eff * 1e6).mean(1)
cen = lc - lc.mean(1, keepdims=True)


def score(genes):
    ii = [by[g] for g in genes if g in by and cpm_mean[by[g]] >= 1]
    return cen[ii].mean(0), len(ii)


MK = {}
for r in csv.DictReader(open(run + "/marker_sets_adv608.tsv"), delimiter="\t"):
    MK.setdefault((r["definition"], r["class"]), []).append(r["gene"])
ox, _ = score(OX)
out = []
for d in ("M-cult", "M-CGN"):
    for cl in ("OLIGO", "ASTRO", "MICRO", "NEURON"):
        genes = MK[(d, cl)]
        drop = [g for g in genes if g in lipid or g.startswith(pref)]
        keep = [g for g in genes if g not in drop]
        s, n = score(keep)
        un = [ox[k] - ox[geno == 0].mean() for k in (4, 5, 6)]
        slope = np.polyfit(s, ox, 1)
        res = ox - (slope[1] + slope[0] * s)
        rd_ = [res[k] - res[:4].mean() for k in (4, 5, 6)]
        verdict = ["n/a" if u <= 0 else ("survives" if r_ > 0 and r_ >= 0.25 * u else "absent") for u, r_ in zip(un, rd_)]
        out.append([d, cl, str(len(drop)), ",".join(drop), str(n), "%.2f" % spearman(ox, s), "%.2f" % spearman(centred(ox), centred(s)), "%.3f" % (s[geno == 1].mean() - s[geno == 0].mean())] + ["%.3f" % x for x in rd_] + verdict)
    # glia composite
    g3 = (V[d + "|ASTRO"] + V[d + "|OLIGO"] + V[d + "|MICRO"]) / 3
    slope = np.polyfit(g3, ox, 1)
    res = ox - (slope[1] + slope[0] * g3)
    rd_ = [res[k] - res[:4].mean() for k in (4, 5, 6)]
    un = [ox[k] - ox[geno == 0].mean() for k in (4, 5, 6)]
    verdict = ["survives" if r_ > 0 and r_ >= 0.25 * u else "absent" for u, r_ in zip(un, rd_)]
    out.append([d, "GLIA_COMPOSITE_mean_of_3_scores", "0", "", "", "%.2f" % spearman(ox, g3), "%.2f" % spearman(centred(ox), centred(g3)), "%.3f" % (g3[geno == 1].mean() - g3[geno == 0].mean())] + ["%.3f" % x for x in rd_] + verdict)
    ng = V[d + "|NEURON"] - g3
    out.append([d, "NEURON_minus_GLIA_COMPOSITE", "0", "", "", "%.2f" % spearman(ox, ng), "%.2f" % spearman(centred(ox), centred(ng)), "%.3f" % (ng[geno == 1].mean() - ng[geno == 0].mean()), "", "", "", "", "", ""])
with open(run + "/posthoc_lipid_removed_adv608.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["definition", "class", "n_lipid_genes_removed", "removed", "n_genes_scored", "spearman_pooled_n7", "spearman_centred_n7", "group_diff_P47T_minus_WT", "residual_diff_M6", "residual_diff_F8", "residual_diff_F10", "verdict_M6", "verdict_F8", "verdict_F10"])
    w.writerows(out)
# (d) the other cerebellar hallmark bars on the same table: do they lie on the same glia axis?
rows2 = []
for hk in ("HALLMARK_CHOLESTEROL_HOMEOSTASIS", "HALLMARK_FATTY_ACID_METABOLISM", "HALLMARK_MTORC1_SIGNALING", "HALLMARK_PEROXISOME", "HALLMARK_OXIDATIVE_PHOSPHORYLATION"):
    y, n = score(sorted(hall[hk]))
    un = [y[k] - y[geno == 0].mean() for k in (4, 5, 6)]
    for d in ("M-cult", "M-CGN"):
        g3 = (V[d + "|ASTRO"] + V[d + "|OLIGO"] + V[d + "|MICRO"]) / 3
        for lab, S in (("GLIA_COMPOSITE", g3), ("NEURON", V[d + "|NEURON"])):
            slope = np.polyfit(S, y, 1)
            res = y - (slope[1] + slope[0] * S)
            rd_ = [res[k] - res[:4].mean() for k in (4, 5, 6)]
            vv = ["n/a" if u <= 0 else ("survives" if r_ > 0 and r_ >= 0.25 * u else "absent") for u, r_ in zip(un, rd_)]
            rows2.append([hk.replace("HALLMARK_", ""), str(n), d, lab, "%.2f" % spearman(y, S), "%.2f" % spearman(centred(y), centred(S))] + ["%.3f" % u for u in un] + ["%.3f" % x for x in rd_] + vv)
with open(run + "/posthoc_other_bars_adv608.tsv", "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["hallmark", "n_genes_scored", "definition", "partialled_score", "spearman_pooled_n7", "spearman_centred_n7", "unadj_M6", "unadj_F8", "unadj_F10", "residual_M6", "residual_F8", "residual_F10", "verdict_M6", "verdict_F8", "verdict_F10"])
    w.writerows(rows2)
print("done")
