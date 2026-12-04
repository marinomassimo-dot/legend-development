import sys, gzip, csv, math, statistics, collections
import numpy as np
# usage: python3 -I campbell_wwox.py DGE.gz METADATA.gz OUTDIR
dge, meta, out = sys.argv[1:4]
pool = "Hprt Tbp Polr2a Ywhaz Ppia Ube2d3 Csnk2b Psmb4 Arf1 Tmem59 Sdha Gusb Tfrc Hmbs Pgk1 Rab7 Vcp Eef2 Naca Snrpd1".split()
extra = ["Wwox", "Agrp", "Npy", "Pomc", "Slc17a6", "Gad1", "Gad2", "Mbp", "Plp1", "Gfap", "Aqp4", "Pdgfra", "Cx3cr1", "Rbfox3", "Snap25"]
want = set(pool + extra)
rows = {}
tot = None
ngenes = None
with gzip.open(dge, "rt") as fh:
    header = fh.readline().rstrip("\n").split("\t")
    cells = header
    n = len(cells)
    tot = np.zeros(n, dtype=np.float64)
    ngenes = np.zeros(n, dtype=np.int32)
    for line in fh:
        name, rest = line.split("\t", 1)
        v = np.array(rest.rstrip("\n").split("\t"), dtype=np.float32)
        tot += v
        ngenes += (v > 0)
        if name in want:
            rows[name] = v > 0
idx = {c: i for i, c in enumerate(cells)}
# metadata
r = csv.reader(gzip.open(meta, "rt"), delimiter="\t")
hdr = next(r)
lab_a = {}
lab_n = {}
cell_a = {}
cell_n = {}
cell_grp = {}
for row in r:
    cid = row[0]
    if cid in idx:
        cell_a[cid] = row[6]      # clust_all
        cell_n[cid] = row[9]      # clust_neurons
        cell_grp[cid] = (row[3], row[4], row[5])  # sex, diet, fed/fasted
    # code-name lists live in last 3 columns
    if len(row) >= 14:
        for col, d in ((12, lab_a), (13, None), (14, lab_n)):
            pass
    if len(row) > 12 and row[12]:
        nm = row[12]
        d = nm.split(".", 1)
        lab_a[d[0]] = nm
    if len(row) > 14 and row[14]:
        nm = row[14]
        d = nm.split(".", 1)
        lab_n[d[0]] = nm
print("cells in matrix", n, "with metadata", len(cell_a), "a-codes", len(lab_a), "n-codes", len(lab_n))
w = rows["Wwox"]
print("Wwox detection overall", w.mean(), "n expressing", int(w.sum()))
ctl = [g for g in pool if g in rows and abs(rows[g].mean() - w.mean()) <= 0.25 * w.mean()]
print("controls", ctl, "all pool det", {g: round(float(rows[g].mean()), 3) for g in pool if g in rows})

def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)

def table(groupmap, labmap, fname, minn=50):
    g = collections.defaultdict(list)
    for cid, code in groupmap.items():
        g[code].append(idx[cid])
    with open(f"{out}/{fname}", "w") as o:
        o.write("code\tname\tn_cells\tWwox_expressing\tWwox_detect\twilson_lo\twilson_hi\tmedian_UMI\tmedian_genes\tcontrol_median_detect\tratio_Wwox_over_control\tAgrp_detect\tPomc_detect\tSlc17a6_detect\tGad1_detect\n")
        for code, ii in sorted(g.items(), key=lambda kv: -len(kv[1])):
            ii = np.array(ii)
            if len(ii) < minn: continue
            k = int(w[ii].sum())
            lo, hi = wilson(k, len(ii))
            cm = statistics.median([float(rows[c][ii].mean()) for c in ctl]) if ctl else float("nan")
            ratio = (k / len(ii)) / cm if cm and cm == cm else float("nan")
            o.write(f"{code}\t{labmap.get(code, code)}\t{len(ii)}\t{k}\t{k/len(ii):.4f}\t{lo:.4f}\t{hi:.4f}\t{np.median(tot[ii]):.0f}\t{np.median(ngenes[ii]):.0f}\t{cm:.4f}\t{ratio:.3f}\t{rows['Agrp'][ii].mean():.3f}\t{rows['Pomc'][ii].mean():.3f}\t{rows['Slc17a6'][ii].mean():.3f}\t{rows['Gad1'][ii].mean():.3f}\n")

table(cell_a, lab_a, "campbell_all_clusters.tsv")
nn = {c: v for c, v in cell_n.items() if v != "miss" and v != ""}
table(nn, lab_n, "campbell_neuron_subclusters.tsv", minn=30)
# diet/state strata for Wwox overall in neurons vs non-neuronal (fed/fasted, chow)
import itertools
for key in sorted(set(cell_grp.values())):
    ii = np.array([idx[c] for c, g in cell_grp.items() if g == key])
    print("stratum", key, len(ii), round(float(w[ii].mean()), 4))
