#!/usr/bin/env python3
"""ADV-351 post hoc (labelled as such): does the sterol-set score track a lineage or maturity proxy across samples?

Usage: python3 -I adv351_confound.py --code DIR_OF_adv351_reproduce --geo DIR --ref FASTA --out DIR
Added after the first run showed the organoid proxy table; not in the frozen predictions.
"""
import argparse
import os
import sys

import numpy as np

ap = argparse.ArgumentParser(description=__doc__)
for k in ("code", "geo", "ref", "out"):
    ap.add_argument("--" + k, required=True)
a = ap.parse_args()
sys.path.insert(0, os.path.abspath(a.code))
import adv351_reproduce as R  # noqa: E402

PROXIES = {"neuron_general": ["Snap25", "Syt1", "Rbfox3"], "neuron_wide": "Snap25 Syt1 Rbfox3 Stmn2 Dcx Map2 Gap43 Syn1 Nefm Elavl4".split(),
           "astrocyte": R.MARKERS["astrocyte"], "oligodendrocyte": R.MARKERS["oligodendrocyte"], "OPC": R.MARKERS["OPC"],
           "proliferation": ["Mki67", "Top2a", "Cdk1"]}
rng = np.random.default_rng(R.SEED)
tx = R.load_tx_map(a.ref)
G = os.path.join
s2, g2, m2, _ = R.load_tpm(G(a.geo, "GSE158682", "GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz"), tx)
s1, g1, m1, _ = R.load_tpm(G(a.geo, "GSE158681", "GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz"), tx)
so, go, mo = R.load_counts(G(a.geo, "GSE156243", "GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz"))
cons = [R.Contrast("cortex_S", "mouse", "animal", g2, m2, s2, [f"CRTX_S_Ctrl_{i}" for i in (1, 2, 3, 4)], [f"CRTX_S_KO_{i}" for i in (1, 2, 3)]),
        R.Contrast("organoid", "human", "library", go, mo, so, ["cwt1", "cwt2"], ["cko1", "cko2", "cko3", "cko4"]),
        R.Contrast("hippo_S", "mouse", "animal", g1, m1, s1, ["S_Ctrl_1", "S_Ctrl_2"], ["S_KO_1", "S_KO_2", "S_KO_3"]),
        R.Contrast("hippo_Nestin", "mouse", "animal", g1, m1, s1, ["N_Ctrl_1", "N_Ctrl_2"], ["N_KO_1", "N_KO_2"]),
        R.Contrast("hippo_null", "mouse", "animal", g1, m1, s1, ["WT_1", "WT_2", "WT_3"], ["KO_1", "KO_2"])]
rows, per_sample = [], []
for c in cons:
    L = c.X - c.X.mean(1, keepdims=True)
    n = c.nc + c.nk
    geno = np.r_[np.zeros(c.nc), np.ones(c.nk)]
    sym = (lambda g: R.H(g)) if c.species == "human" else (lambda g: g)
    sidx = c.idx([sym(g) for g in R.REPORT19])
    st = L[sidx].mean(0)
    W = L.copy()  # genotype means removed
    for m in (geno == 0, geno == 1):
        W[:, m] -= W[:, m].mean(1, keepdims=True)
    stw = W[sidx].mean(0)
    per_sample.append([c.name, "STEROL_REPORT19"] + [R.fmt(float(x)) for x in st])
    bins = R.quantile_bins(c.mean_expr)
    draws = R.matched_draws(rng, bins, sidx, 2000)
    for name, genes in PROXIES.items():
        pidx = c.idx([sym(g) for g in genes])
        if len(pidx) < 2:
            continue
        p = L[pidx].mean(0)
        pw = W[pidx].mean(0)
        per_sample.append([c.name, name] + [R.fmt(float(x)) for x in p])
        r_all = np.corrcoef(st, p)[0, 1]
        r_within = np.corrcoef(stw, pw)[0, 1]
        r_rand = np.array([np.corrcoef(W[d].mean(0), pw)[0, 1] for d in draws])
        X = np.c_[np.ones(n), geno, p]
        beta = np.linalg.lstsq(X, st, rcond=None)[0]
        raw = st[geno == 1].mean() - st[geno == 0].mean()
        # slope estimated within genotype only, then applied to the genotype difference
        slope = float((stw @ pw) / (pw @ pw))
        dp = p[geno == 1].mean() - p[geno == 0].mean()
        rows.append((c.name, c.species, c.unit, n, name, len(pidx), R.fmt(float(r_all)), R.fmt(float(r_within)),
                     R.fmt(float((np.abs(r_rand) >= abs(r_within)).mean())), R.fmt(float(raw)), R.fmt(float(beta[1])),
                     R.fmt(float(slope * dp))))
R.write(a.out, "confound_proxy.tsv", ["contrast", "species", "replicate_unit", "n_samples", "proxy", "n_proxy_genes", "pearson_all_samples",
        "pearson_within_genotype", "fraction_expression_matched_sets_with_abs_within_r_as_large", "genotype_effect_on_sterol_score",
        "genotype_effect_adjusted_for_proxy_joint_fit", "part_predicted_by_within_genotype_slope"], rows)
R.write(a.out, "confound_per_sample.tsv", ["contrast", "score", "s1", "s2", "s3", "s4", "s5", "s6", "s7"], [tuple(r) + ("",) * (9 - len(r)) for r in per_sample])
print("done")
