"""ADV-784 part 2 (HE): the observed bulk contrast (File013 'syn' = log2 of mean DESeq2-normalised counts, S-KO against S-Ctrl) is median-of-ratios normalised (part 1:
median across genes 0.00-0.02). ADV-780/783 compare it with an expectation built as a share of total UMI of the nuclei mixture, which is NOT centred. This script puts
both on the same convention and asks what the 45-gene residual becomes.
Run: python3 -I matched_normalisation.py <files dir> <f013_ranked.json> <variants_per_gene.tsv (ADV-783)> <out dir>
RULES FIXED BEFORE THE FIRST RUN
 N1 reproduction first: variants A, B, C, D of ADV-783 are rebuilt for ALL genes (same assignment, same formulas) and must reproduce the 45-gene median residuals
    -0.7823, -0.3293, -0.6453, -0.5116 (assert, tolerance 0.005). The 45 OL gene names are the set=OL45 rows of ADV-783 variants_per_gene.tsv (filter by the set column).
 N2 matched convention: expected_v' = expected_v - median over reference genes of expected_v; observed' = observed - median over the same genes of observed.
    Reference genes (primary): in File013 with baseMean >= 10, and >= 30 UMI in the control nuclei pool (ADV-780's own informativeness rule).
 N3 sensitivity of the centring constant to the reference set, none preferred: >= 100 UMI; >= 300 UMI; primary excluding the 9 classifier-marker-bearing OL genes and every
    gene of the 45; primary restricted to the middle 50 % of the observed contrast (outcome-selected, so a bound).
 N4 nucleus bootstrap (200 resamples within arm, multiplicity weights, seed 20261221, constants recomputed in every resample): a lower bound on uncertainty, one pool per genotype.
 N5 report: per variant the constant c_v (median expected), residual median (IQR) of the 45 before and after, number of the 45 with observed below expected after, and the same
    for the report and negative genes of ADV-783. The pool's own size factor is the pseudobulk-against-pseudobulk median log2 over the reference genes (variant B constant, in CPM)."""
import json, sys
from pathlib import Path
import numpy as np
FILES, F013, V783, OUT = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4])
src = (Path(__file__).parent.parent / "adv782_mol_per_nucleus_he/mol_per_nucleus.py").read_text().split('res = {"class_sizes"')[0]
sys.argv = ["x", FILES, str(OUT)]; ns = {"__file__": str(Path(__file__).parent.parent / "adv782_mol_per_nucleus_he/mol_per_nucleus.py")}; exec(src, ns)
ARMS, LAB, NAMES = ns["ARMS"], ns["LAB"], ns["NAMES"]
syms = sorted(set(ARMS["ctrl"][0])); sid = {g: i for i, g in enumerate(syms)}; G = len(syms)
def tables(a, w=None):
    names, gi, ci, v, lib, n = ARMS[a]; cls = LAB[a]; remap = np.array([sid[x] for x in names])
    w = np.ones(n) if w is None else w
    m = cls[ci] >= 0; key = remap[gi[m]] * 9 + cls[ci[m]]; S = np.bincount(key, weights=v[m] * w[ci[m]], minlength=G * 9).reshape(G, 9)
    ok = cls >= 0; N = np.bincount(cls[ok], weights=w[ok], minlength=9); L = np.bincount(cls[ok], weights=(lib * w)[ok], minlength=9)
    return N, S, L
def expect(ct, kt, v):
    (Nc, Sc, Lc), (Nk, Sk, Lk) = ct, kt; fc, fk = Nc / Nc.sum(), Nk / Nk.sum()
    Ev, Lv = Sc / np.maximum(Nc, 1), Lc / np.maximum(Nc, 1)
    for c in {"A": [], "B": range(9), "C": [8], "D": [4, 5, 6, 7, 8]}[v]: Ev[:, c] = Sk[:, c] / max(Nk[c], 1); Lv[c] = Lk[c] / max(Nk[c], 1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.log2(((Ev @ fk) / (Lv @ fk)) / (((Sc / np.maximum(Nc, 1)) @ fc) / ((Lc / np.maximum(Nc, 1)) @ fc)))
ct, kt = tables("ctrl"), tables("ko"); ctrlUMI = ct[1].sum(1)
R = json.load(open(F013)); by = {}
for r in R: by.setdefault(r["symbol"], r)
obs = np.full(G, np.nan); bm = np.zeros(G)
for g, r in by.items():
    if g in sid: obs[sid[g]] = r["syn"]; bm[sid[g]] = r["baseMean"]
rows = [l.rstrip("\n").split("\t") for l in open(V783)]; h = rows[0]; sc = h.index("set"); sy = h.index("symbol")
SETS = {s: [r[sy] for r in rows[1:] if r[sc] == s] for s in ("OL45", "report", "neg")}
assert [len(v) for v in SETS.values()] == [45, 19, 9], [len(v) for v in SETS.values()]
OL = [sid[g] for g in SETS["OL45"]]
def refset(kind, E=None):
    base = np.isfinite(obs) & (bm >= 10) & (ctrlUMI >= 30)
    if kind == "primary": return base
    if kind == "ge100": return base & (ctrlUMI >= 100)
    if kind == "ge300": return base & (ctrlUMI >= 300)
    if kind == "excl_OL45": m = base.copy(); m[OL] = False; return m
    if kind == "middle50_obs": q = np.percentile(obs[base], [25, 75]); return base & (obs >= q[0]) & (obs <= q[1])
V = "ABCD"; EXP = {v: expect(ct, kt, v) for v in V}
res = {"n_reference_genes": {k: int(refset(k).sum()) for k in ("primary", "ge100", "ge300", "excl_OL45", "middle50_obs")}}
raw = {}
for v in V:
    r = obs[OL] - EXP[v][OL]; raw[v] = float(np.nanmedian(r))
chk = dict(zip(V, (-0.7823, -0.3293, -0.6453, -0.5116)))
for v in V: assert abs(raw[v] - chk[v]) < 0.005, (v, raw[v], chk[v])
res["N1_reproduction_residual_median_45"] = {v: round(raw[v], 4) for v in V}
def centred(mask, E=EXP, o=obs):
    out = {}; co = float(np.nanmedian(o[mask]))
    for v in V:
        cv = float(np.nanmedian(E[v][mask])); r0 = o[OL] - E[v][OL]; r1 = (o[OL] - co) - (E[v][OL] - cv)
        out[v] = {"c_expected_median": round(cv, 3), "obs_median": round(co, 3), "res_median_before": round(float(np.nanmedian(r0)), 3),
                  "res_median_after": round(float(np.nanmedian(r1)), 3), "res_IQR_after": [round(float(np.nanpercentile(r1, 25)), 3), round(float(np.nanpercentile(r1, 75)), 3)],
                  "n_obs_below_exp_before": int(np.sum(r0 < 0)), "n_obs_below_exp_after": int(np.sum(r1 < 0)), "n_valid": int(np.isfinite(r1).sum()),
                  "corr_obs_exp": round(float(np.corrcoef(o[OL][np.isfinite(r1)], E[v][OL][np.isfinite(r1)])[0, 1]), 3)}
    return out
res["N2_N3_by_reference_set"] = {k: centred(refset(k)) for k in res["n_reference_genes"]}
# spread of the expected shift across the reference genes: is a median centring defensible when one class changes 3.5-fold?
m = refset("primary")
res["spread_expected_log2_over_reference_genes"] = {v: {"IQR": [round(float(np.nanpercentile(EXP[v][m], 25)), 3), round(float(np.nanpercentile(EXP[v][m], 75)), 3)],
    "share_within_0.25_of_median": round(float(np.nanmean(np.abs(EXP[v][m] - np.nanmedian(EXP[v][m])) < .25)), 3)} for v in V}
res["spread_observed_over_reference_genes"] = {"IQR": [round(float(np.nanpercentile(obs[m], 25)), 3), round(float(np.nanpercentile(obs[m], 75)), 3)],
    "share_within_0.25_of_median": round(float(np.nanmean(np.abs(obs[m] - np.nanmedian(obs[m])) < .25)), 3)}
# per-gene table for report and neg sets, primary centring
c = {v: float(np.nanmedian(EXP[v][m])) for v in V}; co = float(np.nanmedian(obs[m])); perg = {}
for s in ("report", "neg"):
    for g in SETS[s]:
        i = sid[g]; perg[g] = {"set": s, "obs": round(float(obs[i] - co), 2), **{"res_" + v + "_before": round(float(obs[i] - EXP[v][i]), 2) for v in V}, **{"res_" + v + "_after": round(float((obs[i] - co) - (EXP[v][i] - c[v])), 2) for v in V}}
res["N5_report_and_neg_genes"] = perg
# nuclear pool size factor (variant B constant is the pool's pseudobulk shift) and the fractions
res["nuclear_pool_size_factor_log2_KO_over_ctrl_median_over_reference_genes"] = round(c["B"], 3)
# bootstrap
rng = np.random.default_rng(20261221); bs = {v: [] for v in V}; bc = {v: [] for v in V}
nc, nk = ARMS["ctrl"][5], ARMS["ko"][5]
for b in range(200):
    wc = np.bincount(rng.integers(0, nc, nc), minlength=nc).astype(float); wk = np.bincount(rng.integers(0, nk, nk), minlength=nk).astype(float)
    ctb, ktb = tables("ctrl", wc), tables("ko", wk)
    mk = np.isfinite(obs) & (bm >= 10) & (ctb[1].sum(1) >= 30); co_b = np.nanmedian(obs[mk])
    for v in V:
        E = expect(ctb, ktb, v); cv = np.nanmedian(E[mk]); r = (obs[OL] - co_b) - (E[OL] - cv); r = r[np.isfinite(r)]
        if len(r) >= 40: bs[v].append(np.median(r)); bc[v].append(cv)
res["N4_bootstrap"] = {v: {"res_median_after_95": [round(float(np.percentile(bs[v], 2.5)), 3), round(float(np.percentile(bs[v], 97.5)), 3)],
                           "c_95": [round(float(np.percentile(bc[v], 2.5)), 3), round(float(np.percentile(bc[v], 97.5)), 3)], "n": len(bs[v])} for v in V}
(OUT / "matched_results.json").write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps({k: res[k] for k in res if k != "N5_report_and_neg_genes"}, indent=1))
