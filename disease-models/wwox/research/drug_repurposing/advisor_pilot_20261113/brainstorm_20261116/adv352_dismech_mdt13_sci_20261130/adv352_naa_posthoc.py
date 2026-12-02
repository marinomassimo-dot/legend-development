#!/usr/bin/env python3
"""ADV-352 POST HOC (not in the frozen lists): NAA-route and acetate-activating genes in the five bulk contrasts and in nuclei detection.

Usage: python3 -I adv352_naa_posthoc.py --code DIR_OF_adv351_reproduce --geo DIR --ref CDNA_FASTA_GZ --out DIR
"""
import argparse
import os
import sys

ap = argparse.ArgumentParser(description=__doc__)
for k in ("code", "geo", "ref", "out"):
    ap.add_argument("--" + k, required=True)
a = ap.parse_args()
sys.path.insert(0, os.path.abspath(a.code))
import adv351_reproduce as R  # noqa: E402

G = os.path.join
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
rows = []
for g in ("Nat8l", "Aspa", "Acss1", "Acss2"):
    row = [g]
    for c in bulks:
        s = g.upper() if c.species == "human" else g
        i = c.ix.get(s)
        row.append("below_filter" if i is None else R.fmt(float(c.eff[i])))
    rows.append(tuple(row))
nu = R.Nuclei(a.geo)
lab = nu.assign_r1()
for g in ("Nat8l", "Aspa"):
    for cls in ("excitatory", "oligodendrocyte", "OPC", "astrocyte"):
        mask = lab == cls
        x = nu.row(g)
        d = [float((x[mask & (nu.arm == k)] > 0).mean()) for k in (0, 1)]
        rows.append((f"{g}_nuclei_{cls}", f"detected {d[0]:.2f} control", f"detected {d[1]:.2f} knockout", "", "", ""))
R.write(a.out, "posthoc_naa_route.tsv", ["gene"] + [c.name for c in bulks], rows)
print("done")
