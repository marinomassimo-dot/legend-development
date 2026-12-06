#!/usr/bin/env python3
"""ADV-571 parts B and C: bulk P17 Wwox-deletion TPM tables (GSE158681 hippocampus, GSE158682 cortex) and the wild-type whole-brain time course
(E-MTAB-6798, held) for chloride-handling and GABA-A subunit genes. Transcript level only; read-only on held files; numpy only; deterministic.
Usage: adv571_bulk_and_comparator.py <hippo.txt.gz> <cortex.txt.gz> <Ensembl92 cdna.fa.gz> <Mouse.RPKM.txt> <out_dir>
Statistic (declared in PREREGISTRATION_ADV571_20261206.md): per gene, per contrast, delta = mean log2(TPM+0.5) in the case arm minus the control arm;
the interval is the RANGE over all (case animal, control animal) pairs of the pairwise log2 difference (a range of animals, not a confidence interval).
One GEO column is assumed to be one animal. Background = the same statistic in control-line against control-line contrasts (no deletion)."""
import sys
if len(sys.argv) != 6 or sys.argv[1] in ("-h", "--help"):
    print(__doc__)
    raise SystemExit(0)
import gzip, re, os
import numpy as np
hippo, cortex, fasta, rpkm, out = sys.argv[1:6]
os.makedirs(out, exist_ok=True)

tx2g, gsym = {}, {}
for l in gzip.open(fasta, "rt"):
    if l[0] != ">":
        continue
    tid = l[1:].split(" ", 1)[0]
    gid = re.search(r"gene:(\S+)", l).group(1)
    if "_PATCH" in l.split(" ", 3)[2]:
        continue
    tx2g[tid] = gid
    m = re.search(r"gene_symbol:(\S+)", l)
    gsym[gid] = m.group(1) if m else ""
sym2id = {}
for g, s in gsym.items():
    if s:
        sym2id.setdefault(s, []).append(g)

GENES = ("Wwox Slc12a5 Slc12a2 Slc12a6 Slc12a7 Slc12a4 Wnk1 Wnk3 Stk39 Oxsr1 Clcn2 Clcn3 "
         "Gabra1 Gabra2 Gabra3 Gabra4 Gabra5 Gabrb1 Gabrb2 Gabrb3 Gabrg1 Gabrg2 Gabrg3 Gabrd Gabrq "
         "Mbp Plp1 Snap25 Camk2a Gad1").split()
SEEN = set("Slc12a5 Slc12a2 Gabra1 Gabra2 Gabra5 Gabrg2 Gabrd Gabrb2 Gabrb3 Wwox Mbp Plp1 Snap25 Camk2a Gad1".split())

def load(path):
    f = gzip.open(path, "rt")
    head = f.readline().rstrip("\n").split("\t")
    ids, rows = [], []
    for l in f:
        p = l.rstrip("\n").split("\t")
        ids.append(p[0])
        rows.append(p[3:])
    animals = head[3:]
    M = np.array(rows, dtype=float)
    gl = sorted(set(tx2g[i] for i in ids if i in tx2g))
    gi = {g: k for k, g in enumerate(gl)}
    G = np.zeros((len(gl), M.shape[1]))
    for k, i in enumerate(ids):
        if i in tx2g:
            G[gi[tx2g[i]]] += M[k]
    return animals, gi, G

D = {"hippo": load(hippo), "cortex": load(cortex)}
CONTR = [
    ("H_S", "hippo", ["S_KO_1", "S_KO_2", "S_KO_3"], ["S_Ctrl_1", "S_Ctrl_2"], 1),
    ("H_N", "hippo", ["N_KO_1", "N_KO_2"], ["N_Ctrl_1", "N_Ctrl_2"], 1),
    ("H_null", "hippo", ["KO_1", "KO_2"], ["WT_1", "WT_2", "WT_3"], 1),
    ("C_S", "cortex", ["CRTX_S_KO_1", "CRTX_S_KO_2", "CRTX_S_KO_3"], ["CRTX_S_Ctrl_1", "CRTX_S_Ctrl_2", "CRTX_S_Ctrl_3", "CRTX_S_Ctrl_4"], 1),
    ("CC_SW", "hippo", ["S_Ctrl_1", "S_Ctrl_2"], ["WT_1", "WT_2", "WT_3"], 0),
    ("CC_NW", "hippo", ["N_Ctrl_1", "N_Ctrl_2"], ["WT_1", "WT_2", "WT_3"], 0),
    ("CC_SN", "hippo", ["S_Ctrl_1", "S_Ctrl_2"], ["N_Ctrl_1", "N_Ctrl_2"], 0)]

def stat(a, b):
    """a, b: arrays of per-animal values (TPM). returns delta, lo, hi over animal pairs"""
    la, lb = np.log2(a + 0.5), np.log2(b + 0.5)
    pairs = la[:, None] - lb[None, :]
    return la.mean() - lb.mean(), pairs.min(), pairs.max()

rows = [["contrast", "kind", "gene", "status", "seen_before", "n_case", "n_ctrl", "mean_tpm_case", "mean_tpm_ctrl", "delta_log2", "pair_range_lo", "pair_range_hi", "animal_tpm_case", "animal_tpm_ctrl"]]
for name, tis, case, ctl, deletion in CONTR:
    animals, gi, G = D[tis]
    ci = [animals.index(a) for a in case]
    ki = [animals.index(a) for a in ctl]
    for sym in GENES:
        ids = sym2id.get(sym, [])
        if len(ids) != 1 or ids[0] not in gi:
            rows.append([name, "deletion" if deletion else "background", sym, "unmapped(%d ids)" % len(ids), "yes" if sym in SEEN else "no", len(ci), len(ki)] + [""] * 7)
            continue
        v = G[gi[ids[0]]]
        a, b = v[ci], v[ki]
        d, lo, hi = stat(a, b)
        rows.append([name, "deletion" if deletion else "background", sym, "measured", "yes" if sym in SEEN else "no", len(ci), len(ki),
                     "%.2f" % a.mean(), "%.2f" % b.mean(), "%+.2f" % d, "%+.2f" % lo, "%+.2f" % hi,
                     ";".join("%.1f" % x for x in a), ";".join("%.1f" % x for x in b)])
with open(os.path.join(out, "bulk_wwox_contrasts.tsv"), "w") as f:
    for r in rows:
        f.write("\t".join(str(x) for x in r) + "\n")
print("bulk rows", len(rows) - 1)

# ---- part C: wild-type whole-brain development, E-MTAB-6798 (held), RPKM, 4 replicates per age
f = open(rpkm)
cols = re.findall(r'"([^"]+)"', f.readline())
idx = {}
for k, c in enumerate(cols):
    m = re.match(r"Brain\.(P\d+)\.(\d)$", c)
    if m:
        idx.setdefault(m.group(1), []).append(k)
want = {}
for sym in GENES:
    ids = sym2id.get(sym, [])
    if len(ids) == 1:
        want[ids[0].split(".")[0]] = sym   # the time-course table carries unversioned Ensembl gene ids
vals = {}
for l in f:
    p = l.rstrip("\n").split(" ")
    gid = p[0].strip('"')
    if gid in want:
        vals[want[gid]] = np.array(p[1:], dtype=float)
crow = [["gene", "seen_before", "age_a", "age_b", "mean_rpkm_a", "mean_rpkm_b", "delta_log2_b_over_a", "pair_range_lo", "pair_range_hi", "replicates_a", "replicates_b"]]
for sym in GENES:
    if sym not in vals:
        crow.append([sym, "", "", "", "", "", "unmapped", "", "", "", ""])
        continue
    v = vals[sym]
    for a, b in (("P3", "P14"), ("P14", "P28"), ("P28", "P63")):
        x, y = v[idx[a]], v[idx[b]]
        d, lo, hi = stat(y, x)
        crow.append([sym, "yes" if sym in SEEN else "no", a, b, "%.2f" % x.mean(), "%.2f" % y.mean(), "%+.2f" % d, "%+.2f" % lo, "%+.2f" % hi,
                     len(idx[a]), len(idx[b])])
with open(os.path.join(out, "wt_whole_brain_development.tsv"), "w") as g:
    for r in crow:
        g.write("\t".join(str(x) for x in r) + "\n")
print("comparator rows", len(crow) - 1, "ages", {k: len(v) for k, v in idx.items()})
