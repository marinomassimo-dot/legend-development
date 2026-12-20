"""ADV-776 contrast (stdlib + numpy). Usage: python3 -I contrast.py <files_dir> <top132_grp.json> <outdir>
Reads held GSE158681 transcript TPM, Ensembl r92 cdna headers (transcript->gene_symbol), and the 46-gene OL set."""
import gzip, csv, json, re, sys, itertools, hashlib
from pathlib import Path
import numpy as np
files, grpjson, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
tpm = files/"geo/GSE158681/GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz"
assert hashlib.sha256(tpm.read_bytes()).hexdigest().startswith("52ff4f078fc3d760")
top = json.load(open(grpjson))
OL = [r["symbol"] for r in top if r["grp"] == "OL"]
assert len(OL) == 46 and len(set(OL)) == 46, len(OL)
f13 = {r["symbol"]: r for r in top}
# transcript -> gene symbol, Ensembl r92
t2g = {}
with gzip.open(next((files/"reference_ensembl_r92").glob("*.fa.gz")), "rt") as f:
    for l in f:
        if l.startswith(">"):
            m = re.search(r"gene_symbol:(\S+)", l)
            if m: t2g[l[1:].split(".")[0].split()[0]] = m[1]
want = set(OL) | {"Wwox"}
with gzip.open(tpm, "rt") as f:
    rd = csv.reader(f, delimiter="\t"); h = next(rd); names = h[3:]
    acc = {}; ntx = {}
    for row in rd:
        g = t2g.get(row[0].split(".")[0])
        if g in want:
            acc[g] = acc.get(g, 0) + np.array(row[3:], float); ntx[g] = ntx.get(g, 0) + 1
missing = sorted(want - set(acc)); print("genes without transcripts in map/table:", missing)
ix = {n: i for i, n in enumerate(names)}
ARMS = {"Syn1": (["S_Ctrl_1", "S_Ctrl_2"], ["S_KO_1", "S_KO_2", "S_KO_3"]),
        "Nestin": (["N_Ctrl_1", "N_Ctrl_2"], ["N_KO_1", "N_KO_2"]),
        "global null": (["WT_1", "WT_2", "WT_3"], ["KO_1", "KO_2"])}
F13 = {"Syn1": "syn", "Nestin": "nes", "global null": "nul"}
L = {g: np.log2(1 + v) for g, v in acc.items()}
def eff(g, c, k, drop=None):
    c = [x for x in c if x != drop]; k = [x for x in k if x != drop]
    return L[g][[ix[x] for x in k]].mean() - L[g][[ix[x] for x in c]].mean()
genes = [g for g in OL if g in L]
res = {}
w = csv.writer(open(out/"per_gene.tsv", "w"), delimiter="\t", lineterminator="\n")
w.writerow(["gene", "ntx", "arm", "tpm_effect_log2p1", "file013_counts_ratio", "loo_min", "loo_max", "ctrl_mean_tpm"])
for a, (c, k) in ARMS.items():
    e = np.array([eff(g, c, k) for g in genes])
    loo = []
    for d in c + k:
        loo.append(np.median([eff(g, c, k, d) for g in genes]))
    # exact label permutation of the median
    libs = c + k; obs = np.median(e); cnt = 0; tot = 0
    for kk in itertools.combinations(libs, len(k)):
        cc = [x for x in libs if x not in kk]
        tot += 1
        if np.median([eff(g, cc, list(kk)) for g in genes]) <= obs + 1e-12: cnt += 1
    wl = [eff("Wwox", c, k, d) for d in c + k]
    f13e = np.array([f13[g][F13[a]] for g in genes])
    res[a] = dict(n_c=len(c), n_k=len(k), median=float(obs), loo_min=min(loo), loo_max=max(loo),
        n_neg=int((e < 0).sum()), n_genes=len(e), q25=float(np.percentile(e, 25)), q75=float(np.percentile(e, 75)),
        perm_le=cnt, perm_total=tot, wwox=float(eff("Wwox", c, k)), wwox_loo=(min(wl), max(wl)),
        f13_median=float(np.median(f13e)), f13_neg=int((f13e < 0).sum()), corr_tpm_f13=float(np.corrcoef(e, f13e)[0, 1]))
    for g, x, y in zip(genes, e, f13e):
        lo = [eff(g, c, k, d) for d in c + k]
        w.writerow([g, ntx[g], a, f"{x:.4f}", f"{y:.4f}", f"{min(lo):.4f}", f"{max(lo):.4f}", f"{L[g][[ix[z] for z in c]].mean():.3f}"])
# paired arm-versus-arm per gene
S = np.array([eff(g, *ARMS["Syn1"]) for g in genes]); N = np.array([eff(g, *ARMS["Nestin"]) for g in genes]); G = np.array([eff(g, *ARMS["global null"]) for g in genes])
res["paired"] = dict(median_N_minus_S=float(np.median(N - S)), n_N_more_neg=int((N < S).sum()), median_G_minus_S=float(np.median(G - S)), n_G_more_neg=int((G < S).sum()),
                     median_ratio_N_over_S_per_gene=float(np.median(N[S < -0.2] / S[S < -0.2])), n_S_below_m02=int((S < -0.2).sum()))
# floor genes: low expression
res["genes"] = genes; res["libraries"] = names; res["ntx_total"] = {g: ntx[g] for g in genes}
json.dump(res, open(out/"summary.json", "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in res.items() if k not in ("genes", "libraries", "ntx_total")}, indent=1, default=float))
