#!/usr/bin/env python3
"""ADV-352: SREBP-2 versus SREBP-1 target programmes on the four held GEO deposits (lists and criteria frozen beforehand).

Usage: python3 -I adv352_srebp.py --code DIR_OF_adv351_reproduce --geo DIR --ref CDNA_FASTA_GZ --out DIR
Replicate units: animals (mouse bulk), libraries (organoid). Nuclei: one pool per arm, descriptive only.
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

os.makedirs(a.out, exist_ok=True)
G = os.path.join
SETS = {
    "SREBP2_TARGETS": "Hmgcs1 Hmgcr Mvk Pmvk Mvd Idi1 Fdps Fdft1 Sqle Lss Cyp51 Msmo1 Nsdhl Sc5d Dhcr7 Dhcr24 Ldlr Insig1 Pcsk9 Stard4".split(),
    "SREBP2_NOT_SYNTHESIS": "Ldlr Insig1 Pcsk9 Stard4".split(),
    "SREBP1_LIPOGENIC": "Fasn Acaca Acly Scd1 Scd2 Elovl6 Gpam Me1 Fads1 Fads2".split(),
    "EXAMPLE_SREBP2": "Hmgcr Hmgcs1 Ldlr Insig1".split(),
    "EXAMPLE_SREBP1": "Fasn Acly Scd1".split(),
}
GENES = ("Aacs Acss2 Acly Slc25a1 Acat1 Acat2 Bdh1 Oxct1 Slc16a1 Hmgcs2 Srebf1 Srebf2 Fbxw7 Gsk3a Gsk3b Insig1 Insig2 Scap "
         "Mbtps1 Mbtps2 Nr1h2 Nr1h3 Mlxipl Myrf Qk Axin2 Lef1 Sp5 Notum Nkd1").split()
NEURON = "Rbfox3 Snap25 Syn1 Slc17a7 Stmn2 Syt1".split()
ASTRO = "Gfap Aqp4 S100b Aldh1l1 Slc1a3".split()

tx = R.load_tx_map(a.ref)
s2, g2, m2, _ = R.load_tpm(G(a.geo, "GSE158682", "GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz"), tx)
s1, g1, m1, _ = R.load_tpm(G(a.geo, "GSE158681", "GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz"), tx)
so, go, mo = R.load_counts(G(a.geo, "GSE156243", "GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz"))
bulks = [
    R.Contrast("cortex_S", "mouse", "animal", g2, m2, s2, [f"CRTX_S_Ctrl_{i}" for i in (1, 2, 3, 4)], [f"CRTX_S_KO_{i}" for i in (1, 2, 3)]),
    R.Contrast("hippo_S", "mouse", "animal", g1, m1, s1, ["S_Ctrl_1", "S_Ctrl_2"], ["S_KO_1", "S_KO_2", "S_KO_3"]),
    R.Contrast("hippo_Nestin", "mouse", "animal", g1, m1, s1, ["N_Ctrl_1", "N_Ctrl_2"], ["N_KO_1", "N_KO_2"]),
    R.Contrast("hippo_null", "mouse", "animal", g1, m1, s1, ["WT_1", "WT_2", "WT_3"], ["KO_1", "KO_2"]),
    R.Contrast("organoid", "human", "library", go, mo, so, ["cwt1", "cwt2"], ["cko1", "cko2", "cko3", "cko4"]),
]


def sym(c, g, scd=False):
    if c.species != "human":
        return g
    if scd and g in ("Scd1", "Scd2"):
        return "SCD"
    return {"Cyp51": "CYP51A1", "Qk": "QKI"}.get(g, g.upper())


def members(c, genes, scd=False):
    out = []
    for g in genes:
        s = sym(c, g, scd)
        if s not in out:
            out.append(s)
    return c.idx(out)


rows = []
for c in bulks:
    o = c.obs_label
    variants = [(n, g, False) for n, g in SETS.items()]
    if c.species == "human":
        variants.append(("SREBP1_LIPOGENIC_with_SCD_deviation", SETS["SREBP1_LIPOGENIC"], True))
    cache = {}
    for name, genes, scd in variants:
        idx = members(c, genes, scd)
        e = c.eff[idx]
        rbs, meds = c.perm(idx)
        cache[name] = rbs
        rows.append((c.name, name, len(idx), int((e < 0).sum()), R.fmt(float(np.median(e))), R.fmt(R.rb_from_ranks(c.ranks, idx)),
                     int((rbs <= rbs[o] + 1e-12).sum()), int((meds <= meds[o] + 1e-12).sum()), len(rbs)))
    for other in ("SREBP1_LIPOGENIC", "SREBP1_LIPOGENIC_with_SCD_deviation"):
        if other in cache:
            d = cache["SREBP2_TARGETS"] - cache[other]
            rows.append((c.name, "rb_SREBP2_minus_" + other, "", "", "", R.fmt(float(d[o])), int((d <= d[o] + 1e-12).sum()), "", len(d)))
R.write(a.out, "set_statistics.tsv", ["contrast", "set", "n", "n_down", "median_log2", "rank_biserial", "label_rank_rb", "label_rank_median", "labelings"], rows)

rows = []
for g in GENES:
    row = [g]
    for c in bulks:
        i = c.ix.get(sym(c, g))
        row.append("below_filter" if i is None else R.fmt(float(c.eff[i])))
    rows.append(tuple(row))
for g in SETS["SREBP2_TARGETS"] + SETS["SREBP1_LIPOGENIC"]:
    row = [g + " (set member)"]
    for c in bulks:
        i = c.ix.get(sym(c, g, scd=True))
        row.append("below_filter" if i is None else R.fmt(float(c.eff[i])))
    rows.append(tuple(row))
R.write(a.out, "gene_effects.tsv", ["gene"] + [c.name + "_log2_KO_minus_ctrl" for c in bulks], rows)

# organoid per-library scores against lineage panels
org = bulks[-1]


def score(c, genes, scd=False):
    idx = members(c, genes, scd)
    return (c.X[idx] - c.X[idx].mean(1, keepdims=True)).mean(0)


def resid(v, c):
    out = v.copy()
    out[: c.nc] -= v[: c.nc].mean()
    out[c.nc:] -= v[c.nc:].mean()
    return out


rows = []
for name, genes, scd in (("SREBP2_TARGETS", SETS["SREBP2_TARGETS"], False), ("SREBP1_LIPOGENIC", SETS["SREBP1_LIPOGENIC"], False),
                         ("SREBP1_LIPOGENIC_with_SCD_deviation", SETS["SREBP1_LIPOGENIC"], True), ("SREBF2", ["Srebf2"], False), ("SREBF1", ["Srebf1"], False)):
    v = score(org, genes, scd)
    for pname, pg in (("neuron", NEURON), ("astrocyte", ASTRO)):
        p = score(org, pg)
        rows.append((name, pname, R.fmt(float(np.corrcoef(v, p)[0, 1])), R.fmt(float(np.corrcoef(resid(v, org), resid(p, org))[0, 1])), org.X.shape[1]))
R.write(a.out, "organoid_proxy_correlations.tsv", ["score", "panel", "pearson_all_libraries", "pearson_genotype_means_removed", "n_libraries"], rows)

# nuclei: composition-only arithmetic and per-class medians (one pool per arm)
nu = R.Nuclei(a.geo)
n_arm = [int((nu.arm == 0).sum()), int((nu.arm == 1).sum())]
hip_s = bulks[1]
arith, per_class = [], []
for rule, lab in (("R1", nu.assign_r1()), ("R2", nu.assign_r2())):
    classes = list(R.MARKERS) + ["unassigned"]
    prof, mass, fc, fk = [], [], [], []
    for cls in classes:
        mc = (lab == cls) & (nu.arm == 0)
        if mc.sum() == 0:
            continue
        s = nu.pooled(mc)
        prof.append(s / s.sum())
        mass.append(nu.total[mc].mean())
        fc.append(mc.sum() / n_arm[0])
        fk.append(((lab == cls) & (nu.arm == 1)).sum() / n_arm[1])
    prof = np.array(prof)
    wc = np.array(fc) * mass
    wk = np.array(fk) * mass
    pred = np.log2((wk / wk.sum()) @ prof * 1e6 + 1) - np.log2((wc / wc.sum()) @ prof * 1e6 + 1)
    obs = [np.log2(nu.pooled(nu.arm == x) / nu.pooled(nu.arm == x).sum() * 1e6 + 1) for x in (0, 1)]
    for name in ("SREBP2_TARGETS", "SREBP1_LIPOGENIC"):
        genes = [g for g in SETS[name] if g in nu.ix and g in hip_s.ix]
        ii = [nu.ix[g] for g in genes]
        p, h = float(np.median(pred[ii])), float(np.median(hip_s.eff[hip_s.idx(genes)]))
        arith.append((rule, name, len(genes), R.fmt(p), R.fmt(float(np.median((obs[1] - obs[0])[ii]))), R.fmt(h), R.fmt(p / h if h else 0, 2)))
    for cls in ("excitatory", "inhibitory", "astrocyte", "OPC", "COP_NFOL", "oligodendrocyte", "microglia"):
        mask = lab == cls
        st = nu.per_gene_class(mask)
        for name in ("SREBP2_TARGETS", "SREBP1_LIPOGENIC"):
            ii = [nu.ix[g] for g in SETS[name] if g in nu.ix and np.isfinite(st["rb"][nu.ix[g]])]
            per_class.append((rule, cls, name, st["n"][0], st["n"][1], len(ii), R.fmt(float(np.mean(st["rb"][ii])), 4),
                              int((st["rb"][ii] < 0).sum())))
        for g in ("Srebf1", "Srebf2", "Fbxw7", "Gsk3b", "Aacs", "Acss2", "Acly", "Qk"):
            i = nu.ix.get(g)
            if i is not None and np.isfinite(st["rb"][i]):
                per_class.append((rule, cls, g, st["n"][0], st["n"][1], 1, R.fmt(float(st["rb"][i]), 4),
                                  f"detected {st['det'][0, i]:.2f} to {st['det'][1, i]:.2f}"))
R.write(a.out, "nuclei_composition_arithmetic.tsv", ["rule", "set", "n_genes", "share_only_predicted_median_log2", "observed_pooled_nuclei_median_log2",
        "observed_hippo_S_bulk_median_log2", "predicted_over_bulk"], arith)
R.write(a.out, "nuclei_per_class.tsv", ["rule", "class", "set_or_gene", "ctrl_nuclei", "ko_nuclei", "n_genes", "mean_rank_biserial", "n_negative_or_detection"], per_class)
print("done")
