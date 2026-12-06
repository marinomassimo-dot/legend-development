#!/usr/bin/env python3
"""ADV-571 part A: per-class single-nucleus panel for chloride-handling and GABA-A subunit genes in the S-line hippocampus deposit GSE158684
(P17; one pooled library per genotype; the unit is the nucleus; intervals are bootstrap over nuclei and are PSEUDO-REPLICATED; no significance claimed).
Same classification code path and class rule as the [4c] script (snuc_4c.py): marker-set argmax over log1p(count/library*1e4), classes
excitatory, inhibitory, astrocyte, oligodendrocyte, microglia; a row is readable if at least 30 nuclei express the gene in each genotype.
Adds the alpha ratio R = log2(CPM Gabra1 / (CPM Gabra2 + CPM Gabra3)) per class (pseudobulk CPM), KO minus control.
Usage: adv571_snuc_panel.py run <dir with GSE158684_{ctrl,ko}_filtered_{matrix.mtx,barcodes.tsv,features.tsv}.gz> <out_prefix>"""
import sys
if len(sys.argv) != 4 or sys.argv[1] != "run":
    print(__doc__)
    raise SystemExit(0)
import gzip
import numpy as np
D, PFX = sys.argv[2], sys.argv[3]
SETS = {"excitatory": ["Slc17a7", "Slc17a6", "Camk2a"], "inhibitory": ["Gad1", "Gad2", "Slc32a1"], "astrocyte": ["Aqp4", "Gja1", "Slc1a2", "Aldh1l1"],
        "oligodendrocyte": ["Mbp", "Plp1", "Mog", "Mobp"], "microglia": ["Cx3cr1", "P2ry12", "Csf1r"]}
PANEL = ("Slc12a5 Slc12a2 Slc12a6 Slc12a7 Slc12a4 Wnk1 Wnk3 Stk39 Oxsr1 Clcn2 Clcn3 "
         "Gabra1 Gabra2 Gabra3 Gabra4 Gabra5 Gabrb1 Gabrb2 Gabrb3 Gabrg1 Gabrg2 Gabrg3 Gabrd Gabrq Wwox").split()
SEEN = set("Slc12a5 Slc12a2 Gabra1 Gabra5 Gabrg2 Gabrd Wwox".split())
WANT = sorted(set(sum(SETS.values(), [])) | set(PANEL))
rng = np.random.default_rng(20261206)

def load(geno):
    feats = [l.rstrip("\n").split("\t") for l in gzip.open("%s/GSE158684_%s_filtered_features.tsv.gz" % (D, geno), "rt")]
    sym = [f[1] for f in feats]
    raw = gzip.open("%s/GSE158684_%s_filtered_matrix.mtx.gz" % (D, geno), "rb").read().split(b"\n")
    i = 0
    while raw[i].startswith(b"%"):
        i += 1
    ng, nb, nnz = (int(x) for x in raw[i].split())
    body = np.array(b" ".join(raw[i + 1:]).split(), dtype=np.int64).reshape(-1, 3)
    g = body[:, 0] - 1
    b = body[:, 1] - 1
    v = body[:, 2].astype(np.float64)
    lib = np.bincount(b, weights=v, minlength=nb)
    X = {}
    for k, s in enumerate(sym):
        if s in WANT and s not in X:
            m = g == k
            arr = np.zeros(nb)
            np.add.at(arr, b[m], v[m])
            X[s] = arr
    return lib, X, set(sym)

data = {}
for geno in ("ctrl", "ko"):
    lib, X, allsym = load(geno)
    data[geno] = (lib, X)
    print(geno, "nuclei", len(lib), "genes absent from features:", sorted(set(WANT) - allsym))

def classify(lib, X):
    nb = len(lib)
    sc = {}
    for c, gs in SETS.items():
        vals = [np.log1p(X[g] / lib * 1e4) for g in gs if g in X]
        sc[c] = np.mean(vals, axis=0) if vals else np.zeros(nb)
    M = np.column_stack([sc[c] for c in SETS])
    best = M.argmax(1)
    top = M.max(1)
    return np.array([list(SETS)[k] if t > 0 else "unassigned" for k, t in zip(best, top)])

cls = {g: classify(*data[g]) for g in data}
for g in cls:
    print(g, {k: int((cls[g] == k).sum()) for k in list(SETS) + ["unassigned"]})

def cpm(c, l):
    return c / l * 1e6

def cpm_log(c, l):
    return np.log2(c / l * 1e6 + 1.0)

res = [["gene", "seen_before", "class", "C_log2_KO_over_ctrl", "ci_low", "ci_high", "n_nuclei_ctrl", "n_nuclei_ko", "n_expressing_ctrl", "n_expressing_ko", "readable(>=30 each)", "unit"]]
for gene in PANEL:
    for klass in SETS:
        mc = cls["ctrl"] == klass
        mk = cls["ko"] == klass
        if gene not in data["ctrl"][1] or mc.sum() < 30 or mk.sum() < 30:
            continue
        xc, lc = data["ctrl"][1][gene][mc], data["ctrl"][0][mc]
        xk, lk = data["ko"][1][gene][mk], data["ko"][0][mk]
        d = cpm_log(xk.sum(), lk.sum()) - cpm_log(xc.sum(), lc.sum())
        bt = []
        for _ in range(1000):
            ic = rng.integers(0, len(xc), len(xc))
            ik = rng.integers(0, len(xk), len(xk))
            bt.append(cpm_log(xk[ik].sum(), lk[ik].sum()) - cpm_log(xc[ic].sum(), lc[ic].sum()))
        ec, ek = int((xc > 0).sum()), int((xk > 0).sum())
        res.append([gene, "yes" if gene in SEEN else "no", klass, "%+.2f" % d, "%+.2f" % np.percentile(bt, 2.5), "%+.2f" % np.percentile(bt, 97.5),
                    len(xc), len(xk), ec, ek, "yes" if min(ec, ek) >= 30 else "no", "nucleus (pseudo-replicated)"])
with open(PFX + "_genes.tsv", "w") as f:
    for r in res:
        f.write("\t".join(str(x) for x in r) + "\n")

def ratio(a1, a2, a3, l):
    return np.log2((cpm(a1.sum(), l.sum()) + 1e-9) / (cpm(a2.sum(), l.sum()) + cpm(a3.sum(), l.sum()) + 1e-9))
rrows = [["class", "R_ctrl", "R_ko", "delta_R_ko_minus_ctrl", "ci_low", "ci_high", "nuclei_ctrl", "nuclei_ko", "UMI_a1_a2_a3_ctrl", "UMI_a1_a2_a3_ko", "unit"]]
for klass in SETS:
    mc = cls["ctrl"] == klass
    mk = cls["ko"] == klass
    if mc.sum() < 30 or mk.sum() < 30:
        continue
    A = {g: [data[g][1][s][(cls[g] == klass)] for s in ("Gabra1", "Gabra2", "Gabra3")] for g in data}
    lc, lk = data["ctrl"][0][mc], data["ko"][0][mk]
    rc = ratio(*A["ctrl"], lc)
    rk = ratio(*A["ko"], lk)
    bt = []
    for _ in range(1000):
        ic = rng.integers(0, len(lc), len(lc))
        ik = rng.integers(0, len(lk), len(lk))
        bt.append(ratio(*[a[ik] for a in A["ko"]], lk[ik]) - ratio(*[a[ic] for a in A["ctrl"]], lc[ic]))
    rrows.append([klass, "%+.2f" % rc, "%+.2f" % rk, "%+.2f" % (rk - rc), "%+.2f" % np.percentile(bt, 2.5), "%+.2f" % np.percentile(bt, 97.5), len(lc), len(lk),
                  "/".join(str(int(a.sum())) for a in A["ctrl"]), "/".join(str(int(a.sum())) for a in A["ko"]), "nucleus (pseudo-replicated)"])
with open(PFX + "_alpha_ratio.tsv", "w") as f:
    for r in rrows:
        f.write("\t".join(str(x) for x in r) + "\n")
print("wrote", PFX + "_genes.tsv", PFX + "_alpha_ratio.tsv")
