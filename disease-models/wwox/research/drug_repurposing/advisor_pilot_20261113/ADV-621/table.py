import gzip, sys, numpy as np
job = sys.argv[1]
rows = [l.rstrip("\n").split("\t") for l in gzip.open(job + "/geo/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz", "rt")]
assert rows[0][1:] == ["cko1", "cko2", "cko3", "cko4", "cwt1", "cwt2"]
g = [r[0] for r in rows[1:]]; X = np.array([[float(v) for v in r[1:]] for r in rows[1:]]); w = g.index("WWOX")
tot = X.sum(0); pos = (X > 0).all(1); L = np.log(X[pos]); sf = np.exp(np.median(L - L.mean(1, keepdims=True), axis=0))
print("genes", len(g), "WWOX", X[w], "totals(M)", np.round(tot/1e6, 2), "size factors", np.round(sf, 3))
for name, d in (("raw counts", np.ones(6)), ("per table total", tot/1e6), ("median of ratios", sf)):
    N = X / d; ko = N[:, :4].mean(1); wt = N[:, 4:].mean(1); r = ko[w] / wt[w]
    for lo, hi in ((0.8, 1.25), (0.67, 1.5)):
        m = (wt >= lo*wt[w]) & (wt <= hi*wt[w]); m[w] = False; R = ko[m]/wt[m]
        print(f"{name}: WWOX KO/WT {r:.3f}; band {lo}-{hi}: n {m.sum()} percentile {100*(R<r).mean():.1f} p5 {np.percentile(R,5):.2f} p95 {np.percentile(R,95):.2f}; KO below lower WT: {int((N[w,:4] < N[w,4:].min()).sum())}/4")
