"""ADV-467 recompute of MDT_26 kainate-subunit numbers from the series' own processed files.

usage: python3 -I recompute.py FILES_ROOT OUTDIR
FILES_ROOT = the shared `files/` directory (geo/, deepening_downloads/, reference_ensembl_r92/).
Reads only public GEO processed files and the Ensembl r92 cDNA headers; writes TSVs to OUTDIR.
No external service, no individual-level data.
"""
import csv
import gzip
import math
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

GENES = ["Grik1", "Grik2", "Grik3", "Grik4", "Grik5", "Neto1", "Neto2", "Slc12a5", "Wwox", "Mbp"]
HGENES = ["GRIK1", "GRIK2", "GRIK3", "GRIK4", "GRIK5", "NETO1", "NETO2", "SLC12A5", "WWOX", "MBP"]


def tx2gene():
    m = {}
    with gzip.open(ROOT / "reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz", "rt") as f:
        for line in f:
            if line.startswith(">"):
                tid = line[1:].split()[0]
                g = re.search(r"gene_symbol:(\S+)", line)
                if g:
                    m[tid.split(".")[0]] = g.group(1)
    return m


def tpm_series(path, mapping):
    """Gene-summed TPM per sample from a per-transcript TPM table."""
    with gzip.open(path, "rt") as f:
        r = csv.reader(f, delimiter="\t")
        head = next(r)
        samples = head[3:]
        acc = {g: np.zeros(len(samples)) for g in GENES}
        ntx = {g: 0 for g in GENES}
        total = np.zeros(len(samples))
        for row in r:
            v = np.array(row[3:], float)
            total += v
            g = mapping.get(row[0].split(".")[0])
            if g in acc:
                acc[g] += v
                ntx[g] += 1
    return samples, acc, ntx, total


def fmt(x):
    return f"{x:.4g}"


mapping = tx2gene()
rows = []  # long table: series, sample, group, gene, value, unit
summary = []


def groups(samples, spec):
    return {s: next(g for p, g in spec if s.startswith(p)) for s in samples}


SPEC_HIP = [("S_Ctrl", "Syn_ctrl"), ("S_KO", "Syn_cKO"), ("N_Ctrl", "Nestin_ctrl"), ("N_KO", "Nestin_cKO"),
            ("KO_", "germline_KO"), ("WT_", "germline_WT")]
SPEC_CTX = [("CRTX_S_Ctrl", "Syn_ctrl"), ("CRTX_S_KO", "Syn_cKO")]

series_tpm = [("GSE158681", "hippocampus P17", ROOT / "geo/GSE158681/GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz", SPEC_HIP),
              ("GSE158682", "cortex P17", ROOT / "geo/GSE158682/GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz", SPEC_CTX)]
store = {}
for acc, tissue, path, spec in series_tpm:
    samples, g, ntx, total = tpm_series(path, mapping)
    grp = groups(samples, spec)
    print(acc, "transcripts mapped per gene:", ntx, "column sums (TPM):", [round(t) for t in total[:3]], "...")
    for i, s in enumerate(samples):
        for gene in GENES:
            rows.append([acc, tissue, s, grp[s], gene, g[gene][i], "TPM_gene_sum"])
    store[acc] = (samples, grp, g)

# organoids (Salmon count table, gene symbols human) -> CPM computed here
with gzip.open(ROOT / "geo/GSE156243/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz", "rt") as f:
    r = csv.reader(f, delimiter="\t")
    head = next(r)
    osamples = head[1:]
    odata = {}
    ototal = np.zeros(len(osamples))
    for row in r:
        v = np.array(row[1:], float)
        ototal += v
        odata[row[0]] = v
ogrp = {s: ("WT" if s.startswith("cwt") else "KO") for s in osamples}
print("organoid library sizes (sum of table):", [round(t) for t in ototal])
for i, s in enumerate(osamples):
    for gene, hg in zip(GENES, HGENES):
        v = odata.get(hg, np.zeros(len(osamples)))[i]
        rows.append(["GSE156243", "organoid 15wk", s, ogrp[s], hg, v / ototal[i] * 1e6, "CPM_from_table_counts"])
        rows.append(["GSE156243", "organoid 15wk", s, ogrp[s], hg, v, "table_value"])

# P47T processed matrix (counts per file) -> CPM computed here
with gzip.open(ROOT / "deepening_downloads/gse215425/GSE215425_processed_data.csv.gz", "rt") as f:
    r = csv.reader(f, delimiter="\t")  # file is named .csv but tab-delimited
    head = next(r)
    psamples = head[2:]
    pdata = {}
    ptotal = np.zeros(len(psamples))
    for row in r:
        v = np.array(row[2:], float)
        ptotal += v
        if row[1] in GENES:
            pdata[row[1]] = v
print("P47T library sizes (min,max):", ptotal.min(), ptotal.max())
for i, s in enumerate(psamples):
    gtype = "P47T" if "P47T/P47T" in s else "WT"
    region, rest = s.split("_", 1)
    for gene in GENES:
        v = pdata[gene][i] if gene in pdata else 0.0
        rows.append(["GSE215425", f"{region} adult", s, gtype, gene, v / ptotal[i] * 1e6, "CPM_from_processed_counts"])

with open(OUT / "long_values.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["series", "tissue", "sample", "group", "gene", "value", "unit"])
    for r_ in rows:
        w.writerow(r_[:5] + [fmt(r_[5]), r_[6]])

# group means and GluK5/GluK1 ratios (mean-of-values and mean-of-per-sample-ratios)
import collections

by = collections.defaultdict(dict)
for ser, tis, s, grp, gene, val, unit in rows:
    if unit == "table_value":
        continue
    by[(ser, tis, grp, unit)].setdefault(gene.capitalize() if ser == "GSE156243" else gene, {})[s] = val

lines = []
for key, gd in sorted(by.items()):
    ser, tis, grp, unit = key
    n = len(gd["Grik5"])
    mean = {g: float(np.mean(list(gd[g].values()))) for g in gd}
    samples = sorted(gd["Grik5"])
    pr = [gd["Grik5"][s] / gd["Grik1"][s] if gd["Grik1"][s] > 0 else float("inf") for s in samples]
    lines.append([ser, tis, grp, unit, n] + [fmt(mean[g]) for g in ["Grik5", "Grik4", "Grik3", "Grik2", "Grik1"]]
                 + [fmt(mean["Grik5"] / mean["Grik1"]), fmt(min(pr)), fmt(max(pr))])
with open(OUT / "group_means_and_ratios.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["series", "tissue", "group", "unit", "n", "Grik5", "Grik4", "Grik3", "Grik2", "Grik1",
                "ratio_Grik5_over_Grik1_of_means", "ratio_min_per_sample", "ratio_max_per_sample"])
    w.writerows(lines)
print(open(OUT / "group_means_and_ratios.tsv").read())

# contrast log2FC with pseudocount 0.1 and Welch t on log2(x+0.1); P47T region animal pairing
def lfc(a, b, pc):
    la, lb = np.log2(np.array(a) + pc), np.log2(np.array(b) + pc)
    d = lb.mean() - la.mean()
    se = math.sqrt(la.var(ddof=1) / len(la) + lb.var(ddof=1) / len(lb)) if len(la) > 1 and len(lb) > 1 else float("nan")
    return d, (d / se if se else float("nan"))


def contrast(ser, tis, ctrl, ko, unit, genes):
    gd = by[(ser, tis, ctrl, unit)]
    kd = by[(ser, tis, ko, unit)]
    out = {}
    for g in genes:
        a = [gd[g][s] for s in sorted(gd[g])]
        b = [kd[g][s] for s in sorted(kd[g])]
        pc = 0.1 if unit.startswith("TPM") else 1.0
        out[g] = lfc(a, b, pc)
    return out


CG = ["Grik1", "Grik2", "Grik3", "Grik4", "Grik5", "Neto1", "Neto2", "Slc12a5", "Wwox", "Mbp"]
c_lines = []
mouse_c = [("GSE158682", "cortex P17", "Syn_ctrl", "Syn_cKO", "TPM_gene_sum"),
           ("GSE158681", "hippocampus P17", "Syn_ctrl", "Syn_cKO", "TPM_gene_sum"),
           ("GSE158681", "hippocampus P17", "Nestin_ctrl", "Nestin_cKO", "TPM_gene_sum"),
           ("GSE158681", "hippocampus P17", "germline_WT", "germline_KO", "TPM_gene_sum")]
res = {}
for ser, tis, c, k, u in mouse_c:
    res[(ser, c)] = contrast(ser, tis, c, k, u, CG)
    for g, (d, z) in res[(ser, c)].items():
        c_lines.append([ser, tis, f"{c}->{k}", u, g, fmt(d), fmt(z)])
for reg in ["PFC", "HPC", "CTX"]:
    res[("GSE215425", reg)] = contrast("GSE215425", f"{reg} adult", "WT", "P47T", "CPM_from_processed_counts", CG)
    for g, (d, z) in res[("GSE215425", reg)].items():
        c_lines.append(["GSE215425", f"{reg} adult", "WT->P47T", "CPM_from_processed_counts", g, fmt(d), fmt(z)])
org = contrast("GSE156243", "organoid 15wk", "WT", "KO", "CPM_from_table_counts",
               [g.capitalize() for g in HGENES])
for g, (d, z) in org.items():
    c_lines.append(["GSE156243", "organoid 15wk", "WT->KO", "CPM_from_table_counts", g, fmt(d), fmt(z)])
with open(OUT / "contrasts_log2fc_welch_z.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["series", "tissue", "contrast", "unit", "gene", "log2FC(pseudocount)", "welch_z_on_log2"])
    w.writerows(c_lines)

# Stouffer over four mouse contrasts (as the report did), and over three P47T regions, with and without
# the dependence (same animals in all three regions) taken into account
def stouffer(zs):
    zs = [z for z in zs if not math.isnan(z)]
    return sum(zs) / math.sqrt(len(zs))


st = []
for g in ["Grik1", "Grik2", "Grik3", "Grik4", "Grik5", "Neto1", "Neto2", "Slc12a5", "Mbp"]:
    zs = [res[(s, c)][g][1] for s, tis, c, k, u in [(m[0], m[1], m[2], m[3], m[4]) for m in mouse_c]]
    ds = [res[(s, c)][g][0] for s, tis, c, k, u in [(m[0], m[1], m[2], m[3], m[4]) for m in mouse_c]]
    zp = [res[("GSE215425", r_)][g][1] for r_ in ["PFC", "HPC", "CTX"]]
    dp = [res[("GSE215425", r_)][g][0] for r_ in ["PFC", "HPC", "CTX"]]
    st.append([g, fmt(np.mean(ds)), sum(d < 0 for d in ds), fmt(stouffer(zs)),
               fmt(np.mean(dp)), sum(d < 0 for d in dp), fmt(stouffer(zp)),
               fmt(np.mean(zp))])
with open(OUT / "stouffer_check.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["gene", "mouse4_mean_log2FC", "mouse4_n_negative", "mouse4_stouffer_z",
                "P47T3_mean_log2FC", "P47T3_n_negative", "P47T3_stouffer_z_if_independent",
                "P47T3_mean_z_if_same_animals_fully_correlated"])
    w.writerows(st)
print(open(OUT / "stouffer_check.tsv").read())

# GRIK5 vs GRIK1 gene-length term: mean transcript length of mapped transcripts (Ensembl r92 cdna lengths)
lens = collections_len = {}
with gzip.open(ROOT / "reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz", "rt") as f:
    cur = None
    for line in f:
        if line.startswith(">"):
            g = re.search(r"gene_symbol:(\S+)", line)
            cur = g.group(1) if g and g.group(1) in ("Grik1", "Grik5") else None
            if cur:
                lens.setdefault(cur, []).append(0)
        elif cur:
            lens[cur][-1] += len(line.strip())
with open(OUT / "length_term.tsv", "w") as f:
    f.write("gene\tn_transcripts\tmax_len\tmedian_len\n")
    for g, v in lens.items():
        f.write(f"{g}\t{len(v)}\t{max(v)}\t{int(np.median(v))}\n")
print(open(OUT / "length_term.tsv").read())
