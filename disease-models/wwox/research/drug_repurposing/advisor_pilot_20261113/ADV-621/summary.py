import json, sys, gzip, re, numpy as np
job = sys.argv[1]
d = json.load(open(job + "/out/counts.json"))
J = json.load(open(job + "/ref/targets.json"))
runs = [f"SRR124535{n}" for n in (40, 41, 42, 43, 44, 45)]      # WT1 WT2 KO1 KO2 KO3 KO4
tot = np.array([d[r]["total"] for r in runs], float)
genes = list(J["genes"]); G = np.array([[d[r]["gene"][g] for r in runs] for g in genes], float); w = genes.index("WWOX")
pos = (G > 0).all(1); pos[w] = False; L = np.log(G[pos]); sf = np.exp(np.median(L - L.mean(1, keepdims=True), axis=0))
rows = [l.rstrip("\n").split("\t") for l in gzip.open(job + "/geo/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz", "rt")]
X = np.array([[float(v) for v in r[1:]] for r in rows[1:]]); T = X.sum(0)[[4, 5, 0, 1, 2, 3]]
tabw = np.array([float(v) for r in rows[1:] if r[0] == "WWOX" for v in r[1:]])[[4, 5, 0, 1, 2, 3]]
norm = {"total reads": tot / 1e6, "k-mer median-of-ratios": sf * np.median(tot) / 1e6, "deposited table total": T / 1e6}
kr = lambda v: v[2:].mean() / v[:2].mean()
def series(k): return np.array([d[r]["wwox"][k] for r in runs], float)
print("genes with all counts >0:", pos.sum(), " size factors", np.round(sf, 3))
for k in ("exons2_9", "exon1", "any"):
    for name, n in norm.items():
        v = series(k) / n
        print(f"{k:9s} {name:24s} counts {series(k).astype(int).tolist()} per-M {np.round(v,3).tolist()} KO/WT {kr(v):.3f} WT2/WT1 {v[1]/v[0]:.3f} KO<lowerWT {int((v[2:]<v[:2].min()).sum())}")
for name, n in norm.items():
    N = G / n; R = N[:, 2:].mean(1) / np.where(N[:, :2].mean(1) == 0, np.nan, N[:, :2].mean(1)); r = R[w]
    O = np.delete(R, w); O = O[np.isfinite(O)]
    print(f"matched genes, {name}: WWOX {r:.3f} percentile {100*(O<r).mean():.1f} n {len(O)} p5 {np.percentile(O,5):.2f} median {np.median(O):.2f} p95 {np.percentile(O,95):.2f}")
# fidelity to the deposited table, per library, over all matched genes
idx = {r[0]: i for i, r in enumerate(rows[1:])}
M = np.array([X[idx[g]][[4, 5, 0, 1, 2, 3]] for g in genes])
print("WWOX k-mer / table", np.round(G[w] / tabw, 3).tolist(), "pearson", round(float(np.corrcoef(G[w], tabw)[0, 1]), 3))
print("all matched genes, median k-mer/table per library", np.round([np.median(G[M[:, i] > 0, i] / M[M[:, i] > 0, i]) for i in range(6)], 3).tolist())
names = [f"E{i}-E{i+1}" for i in range(1, 9)]
for r, lab in zip(runs, ("WT1", "WT2", "KO1", "KO2", "KO3", "KO4")):
    j = [d[r]["junctions"][n] for n in names]
    print(lab, "junctions", j, "median", np.median(j), "alleles", d[r]["alleles"])
j = np.array([[d[r]["junctions"][n] for n in names] for r in runs], float)
v = np.median(j, 1) / (tot / 1e6); s = j.sum(1) / (tot / 1e6)
print("junction KO/WT: per-M summed", round(kr(s), 3), "per-M median", round(kr(v), 3))
