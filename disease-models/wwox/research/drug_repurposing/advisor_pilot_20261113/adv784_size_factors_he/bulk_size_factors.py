"""ADV-784 part 1 (HE): size factors for the bulk GSE158681 S libraries (S_Ctrl_1-2 against S_KO_1-3) and what they do to IT's global shift.
Read-only, held material. Run: python3 -I bulk_size_factors.py <repo root> <files dir> <f013_ranked.json> <out dir>
RULES FIXED BEFORE THE FIRST RUN
 R1 normalisation: median-of-ratios (DESeq2 type) applied to the TPM table, because raw counts are not held. Gene = sum of transcript TPM by symbol
    (ganaxolone_20261123 reference map, as in the earlier rounds). Reference per gene = geometric mean over the 5 libraries; library factor s_i = median over the gene
    set of TPM_i / reference. Gene set (primary): genes with TPM > 0 in all five libraries and mean TPM >= 10 (IT's rule, 7,376 genes expected).
 R2 sensitivity of the factor to the gene set (reported, none preferred): all genes positive in all libraries; mean TPM >= 10 excluding mt- genes; mean TPM >= 10 and
    |observed contrast| inside the middle 50 % (a trimmed set that cannot be pulled by changed genes; selected on the outcome, so a bound, not a primary);
    500 random half-subsets of the primary set (spread of s_i).
 R3 the contrast is log2 of the mean of the three KO libraries over the mean of the two controls on s-corrected TPM, median over the primary set; IT's quantity (log2(1+TPM)
    contrast, uncorrected) is recomputed as the check that this script reproduces -0.404 and, after removing mt- genes and renormalising to 1e6, -0.219.
 R4 published-normalisation check: File013 carries DESeq2 normalised counts for the same five libraries. Per library, median over genes of log2(NrmlCount / gene TPM)
    centred over the five libraries is the published normalisation expressed relative to TPM; it is compared with log2 s_i.
 R5 tracing the residual: after removing mt- genes and renormalising each library to 1e6, per-gene change in share (KO mean minus control mean); the share gained by the
    top-N gainers is set against the share a uniform shift of the median size would require, 1 - 2^median.
 R6 (POST HOC, added after the first run showed Klf10 at 10-16 % of a KO library): library factor predicted from composition alone, log2(1 - m_i - k_i) centred, where m_i is the
    mt- share and k_i the share of the named set {Klf10, Gm29013} (chosen by looking at the top gainers: outcome-selected, so it explains, it does not test); set against log2 s_i.
 No claim on animals (3 against 2 libraries); the half-subset spread is over genes, not over animals."""
import gzip, csv, sys, json
from pathlib import Path
import numpy as np
root, files, f013, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
sys.path.insert(0, str(root / "disease-models/wwox/research/drug_repurposing/ganaxolone_20261123"))
from analyze import reference
t = reference(files)[0]
p, = (files / "geo/GSE158681").glob("*TPM_Table.txt.gz"); d = {}
with gzip.open(p, "rt") as f:
    r = csv.reader(f, delimiter="\t"); h = next(r)
    for row in r:
        g = t.get(row[0].split(".")[0])
        if g: d[g] = d.get(g, 0) + np.array(row[3:8], float)
LIB = h[3:8]; genes = sorted(d); X = np.array([d[g] for g in genes]); mt = np.array([g.startswith("mt-") for g in genes])
KO, CT = [2, 3, 4], [0, 1]
def sf(M):
    ref = np.exp(np.log(M).mean(1, keepdims=True)); return np.median(M / ref, axis=0)
def contrast(M, s=None):
    M = M / s if s is not None else M
    return float(np.median(np.log2(M[:, KO].mean(1) / M[:, CT].mean(1))))
pos = (X > 0).all(1); prim = pos & (X.mean(1) >= 10)
res = {"libs": LIB, "n_genes_total": len(genes), "n_primary": int(prim.sum()), "n_positive_all_libs": int(pos.sum())}
# R3 check on IT's quantity
l2 = lambda M: np.log2(1 + M)
it = X[X.mean(1) >= 10]; res["IT_check_median_log2p1_contrast_TPM_ge10"] = {"n": int(len(it)), "value": round(float(np.median(l2(it[:, KO]).mean(1) - l2(it[:, CT]).mean(1))), 3)}
nm = X[~mt]; nm = nm / nm.sum(0) * 1e6; nmg = nm[X[~mt].mean(1) >= 10]
res["IT_check_after_mt_removal_renorm"] = round(float(np.median(l2(nmg[:, KO]).mean(1) - l2(nmg[:, CT]).mean(1))), 3)
res["mt_share_of_TPM"] = {LIB[i]: round(float(X[mt, i].sum() / X[:, i].sum()), 4) for i in range(5)}
# R1/R2 size factors
sets = {"primary_pos_meanTPM_ge10": prim, "all_positive": pos, "primary_without_mt": prim & ~mt}
raw_c = np.log2(X[:, KO].mean(1) / np.where(X[:, CT].mean(1) > 0, X[:, CT].mean(1), np.nan))
q = np.nanpercentile(raw_c[prim], [25, 75]); sets["primary_middle50pct_of_contrast_(outcome_selected)"] = prim & (raw_c >= q[0]) & (raw_c <= q[1])
res["size_factors"] = {}
for k, m in sets.items():
    s = sf(X[m]); s = s / np.exp(np.log(s).mean())     # centred so the geometric mean over libraries is 1
    res["size_factors"][k] = {"n_genes": int(m.sum()), "s": {LIB[i]: round(float(s[i]), 4) for i in range(5)}, "log2_s": {LIB[i]: round(float(np.log2(s[i])), 3) for i in range(5)},
        "median_log2_contrast_raw_TPM": round(contrast(X[m]), 3), "median_log2_contrast_after_s": round(contrast(X[m], s), 3)}
rng = np.random.default_rng(20261221); idx = np.where(prim)[0]; L = []
for b in range(500):
    sub = rng.choice(idx, len(idx) // 2, replace=False); s = sf(X[sub]); L.append(np.log2(s / np.exp(np.log(s).mean())))
L = np.array(L); res["random_half_subsets_log2_s_2.5_97.5pct"] = {LIB[i]: [round(float(np.percentile(L[:, i], 2.5)), 3), round(float(np.percentile(L[:, i], 97.5)), 3)] for i in range(5)}
# predicted composition factor from the mt share alone: factor on nuclear genes proportional to (1 - m_i)
m_i = np.array([X[mt, i].sum() / X[:, i].sum() for i in range(5)]); pred = np.log2(1 - m_i); pred -= pred.mean()
res["mt_only_prediction_log2_(1-m)_centred"] = {LIB[i]: round(float(pred[i]), 3) for i in range(5)}
k_i = np.array([sum(X[gi_, i] for gi_ in [genes.index("Klf10"), genes.index("Gm29013")]) / X[:, i].sum() for i in range(5)])
pr2 = np.log2(1 - m_i - k_i); pr2 -= pr2.mean()
res["R6_klf10_gm29013_share_of_TPM"] = {LIB[i]: round(float(k_i[i]), 4) for i in range(5)}
res["R6_prediction_log2_(1-m-k)_centred"] = {LIB[i]: round(float(pr2[i]), 3) for i in range(5)}
res["R6_prediction_minus_log2_s_primary"] = {LIB[i]: round(float(pr2[i] - np.log2(sf(X[prim])[i] / np.exp(np.log(sf(X[prim])).mean()))), 3) for i in range(5)}
# R4 published normalisation relative to TPM
R = json.load(open(f013)); S = ["S-KO1", "S-KO2", "S-KO3", "S-Ctrl1", "S-Ctrl2"]; order = [3, 4, 0, 1, 2]   # file013 order -> table order Ctrl1 Ctrl2 KO1 KO2 KO3
gi = {g: i for i, g in enumerate(genes)}; rows = []; tp = []
for r in R:
    i = gi.get(r["symbol"])
    if i is None or not prim[i]: continue
    v = [float(r[s + "_Hippo_NrmlCount"]) for s in S]
    if min(v) <= 0: continue
    rows.append([v[j] for j in order]); tp.append(X[i])
rows, tp = np.array(rows), np.array(tp); rat = np.log2(rows / tp); pub = np.median(rat - rat.mean(1, keepdims=True), axis=0)
res["published_vs_TPM_log2_(NrmlCount/TPM)_median_centred"] = {"n_genes": int(len(rows)), **{LIB[i]: round(float(pub[i] - pub.mean()), 3) for i in range(5)}}
ps = np.array(list(res["size_factors"]["primary_pos_meanTPM_ge10"]["log2_s"].values()))
res["published_minus_our_log2_s"] = {LIB[i]: round(float(-(pub[i] - pub.mean()) - ps[i]), 3) for i in range(5)}
res["published_median_log2_contrast_all_genes_baseMean_ge10_syn_column"] = round(float(np.median([r["syn"] for r in R if r["baseMean"] >= 10])), 3)
# R5 tracing
share = nm / nm.sum(0) * 1e6 / 1e6; gnm = [g for g, m in zip(genes, mt) if not m]
dshare = share[:, KO].mean(1) - share[:, CT].mean(1)
med = res["IT_check_after_mt_removal_renorm"]; need = 1 - 2 ** med
o = np.argsort(-dshare); cum = np.cumsum(dshare[o])
res["R5_trace"] = {"median_shift_after_mt_removal": med, "share_a_uniform_shift_of_that_size_removes_from_nuclear_genes": round(float(need), 4),
    "total_share_gained_by_all_gainers": round(float(dshare[dshare > 0].sum()), 4), "total_share_lost_by_all_losers": round(float(dshare[dshare < 0].sum()), 4),
    "cumulative_share_gained_top_N_gainers": {n: round(float(cum[n - 1]), 4) for n in (5, 10, 20, 50, 100, 200)},
    "top20_gainers": [[gnm[i], round(float(dshare[i]), 4), round(float(share[i, CT].mean()), 4), round(float(share[i, KO].mean()), 4)] for i in o[:20]],
    "top10_losers": [[gnm[i], round(float(dshare[i]), 4)] for i in np.argsort(dshare)[:10]]}
sp = np.array(list(res["size_factors"]["primary_pos_meanTPM_ge10"]["s"].values()))
res["R7_selected_genes_contrast_raw_vs_after_s"] = {}
for g in ("Gss", "Gclc", "Gldc", "Slc7a10", "Atp5a1", "Atp5b", "Ckb", "Pgk1", "Pkm", "Klf10", "Gm29013", "Plp1", "Mbp", "Gfap"):
    if g not in gi: continue
    v = X[gi[g]]; a = lambda u: float(np.log2(1 + u[KO]).mean() - np.log2(1 + u[CT]).mean())
    res["R7_selected_genes_contrast_raw_vs_after_s"][g] = {"mean_TPM": round(float(v.mean()), 1), "log2p1_raw": round(a(v), 2), "log2p1_after_s": round(a(v / sp), 2),
        "log2_mean_ratio_after_s": round(float(np.log2((v / sp)[KO].mean() / (v / sp)[CT].mean())), 2) if v.min() > 0 else None}
(out / "bulk_results.json").write_text(json.dumps(res, indent=1) + "\n")
with open(out / "size_factors_bulk.tsv", "w") as f:
    f.write("library\tmt_share_of_TPM\tlog2_s_primary\ts_primary\tlog2_s_without_mt\tlog2_s_all_positive\tlog2_s_trimmed_middle50\tpublished_log2_vs_TPM\n")
    sfz = res["size_factors"]; k = list(sfz)
    for i in range(5):
        f.write("\t".join([LIB[i], "%.4f" % m_i[i], "%.3f" % sfz[k[0]]["log2_s"][LIB[i]], "%.4f" % sfz[k[0]]["s"][LIB[i]], "%.3f" % sfz[k[2]]["log2_s"][LIB[i]], "%.3f" % sfz[k[1]]["log2_s"][LIB[i]], "%.3f" % sfz[k[3]]["log2_s"][LIB[i]], "%.3f" % (pub[i] - pub.mean())]) + "\n")
print(json.dumps({k: v for k, v in res.items() if k != "R5_trace"}, indent=1)); print(json.dumps(res["R5_trace"], indent=1))
