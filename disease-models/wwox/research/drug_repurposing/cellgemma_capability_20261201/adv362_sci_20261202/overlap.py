#!/usr/bin/env python3
"""ADV-362 / RP-056 P2: overlap of held WWOX-deficiency signatures with the CellGemma mean-shift axes (zero inference).
Declared in PRE_REGISTRATION.md (committed before any overlap value). numpy only, deterministic (seed 20261202).
Usage: python3 -I overlap.py <shift_dir> <query_sets.json> <organoid_counts.gz> <marker_sets_declared.tsv> <hippo_tpm.gz> <cortex_tpm.gz> <ensembl92_cdna.fa.gz> <out_dir>
<shift_dir>/<decoder>/mean_delta_global.json  (vendor files, read only)."""
import sys, gzip, json, os, re, hashlib, itertools
import numpy as np

shift_dir, qsets, counts_f, markers_f, hippo_f, cortex_f, fasta_f, out = sys.argv[1:9]
os.makedirs(out, exist_ok=True)
SEED, N = 20261202, 10000
DECODERS = ["l1000", "tahoe", "k562", "hepg2", "jurkat", "rpe1", "vcc", "norman", "sciplex", "emeraldbay", "parse", "dong", "tisch"]
PRIMARY = ["hepg2", "k562", "tahoe", "l1000"]
rng = np.random.default_rng(SEED)

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

# ---------- organoid counts (GSE156243) ----------
f = gzip.open(counts_f, "rt"); head = f.readline().rstrip("\n").split("\t")
og, rows = [], []
for l in f:
    p = l.rstrip("\n").split("\t"); og.append(p[0]); rows.append([float(x) for x in p[1:]])
C = np.array(rows); libs = head[1:]
assert libs == ["cko1", "cko2", "cko3", "cko4", "cwt1", "cwt2"], libs
cpm = C / C.sum(0) * 1e6
keep = C.sum(1) >= 10                     # held proxy universe (19,694)
og = np.array(og)[keep]; cpm = cpm[keep]
org_idx = {g: i for i, g in enumerate(og)}
mean_cpm = cpm.mean(1)
order = np.argsort(np.argsort(mean_cpm)); decile = np.minimum((order * 10) // len(og), 9)   # decile 0..9 among U_org
print("U_org", len(og))

QS = json.load(open(qsets))
MARK = {}
for l in open(markers_f).read().splitlines()[1:]:
    m, g = l.split("\t"); MARK[m] = g.split(",")
WNT4 = ["AXIN2", "LEF1", "NKD1", "APCDD1"]
ONEARM = {"Wnt4_readouts": WNT4, "Wnt9_module": MARK["wnt_pathway"], "cell_cycle_module(sanity)": MARK["cell_cycle_proliferation"],
          "neuronal_pan_module(descriptive)": MARK["neuronal_pan"]}

def midrank_pct(d):
    # d: 1-D array; returns midrank/len
    o = np.argsort(d, kind="mergesort"); r = np.empty(len(d)); r[o] = np.arange(1, len(d) + 1)
    s = d[o]; i = 0; n = len(d)
    while i < n:
        j = i
        while j + 1 < n and s[j + 1] == s[i]: j += 1
        if j > i: r[o[i:j + 1]] = (i + 1 + j + 1) / 2.0
        i = j + 1
    return r / n

def pval(obs, null):
    return (1 + np.sum(np.abs(null) >= abs(obs))) / (len(null) + 1)

def matched_idx(pool_by_dec, dec_counts, N, n_arms):
    """draw N matched sets without replacement within decile; returns list (per arm) of (N, k_arm) index arrays into U_D."""
    ks = [sum(c[a] for c in dec_counts.values()) for a in range(n_arms)]
    outs = [np.empty((N, k), dtype=np.int64) for k in ks]; pos = [0] * n_arms
    for dec, c in dec_counts.items():
        k = sum(c)
        if k == 0: continue
        pool = pool_by_dec[dec]
        if len(pool) < k:
            raise RuntimeError(f"pool {len(pool)} < {k} in decile {dec}")
        keys = rng.random((N, len(pool)))
        sel = np.argpartition(keys, k - 1, axis=1)[:, :k] if k < len(pool) else np.tile(np.arange(len(pool)), (N, 1))
        sel = rng.permuted(sel, axis=1)
        s = 0
        for a in range(n_arms):
            outs[a][:, pos[a]:pos[a] + c[a]] = pool[sel[:, s:s + c[a]]]; pos[a] += c[a]; s += c[a]
    return outs

def eval_two_arm(name, up, dn, p, UD_pos, dec_UD, Ulist):
    """T statistic with nulls A and B. p: percentile per U_D gene; UD_pos: gene->index in U_D."""
    ui = np.array([UD_pos[g] for g in up if g in UD_pos]); di = np.array([UD_pos[g] for g in dn if g in UD_pos])
    res = {"set": name, "n_up_in_UD": len(ui), "n_dn_in_UD": len(di), "n_up": len(up), "n_dn": len(dn)}
    if len(ui) < 50 or len(di) < 50:
        res["status"] = "not evaluable"; return res
    obs = p[ui].mean() - p[di].mean()
    allg = np.concatenate([ui, di]); k = len(ui)
    keys = rng.random((N, len(allg))); sel = np.argpartition(keys, k - 1, axis=1)[:, :k]
    mask = np.zeros((N, len(allg)), bool); np.put_along_axis(mask, sel, True, axis=1)
    pa = p[allg][None, :]
    A = (pa * mask).sum(1) / k - (pa * ~mask).sum(1) / (len(allg) - k)
    # null B matched on organoid expression decile, listed genes excluded
    listed = set(allg.tolist())
    pool_by_dec = {}
    for dcl in range(10):
        pool_by_dec[dcl] = np.array([i for i in np.where(dec_UD == dcl)[0] if i not in listed])
    dec_counts = {dcl: (int(np.sum(dec_UD[ui] == dcl)), int(np.sum(dec_UD[di] == dcl))) for dcl in range(10)}
    bu, bd = matched_idx(pool_by_dec, dec_counts, N, 2)
    B = p[bu].mean(1) - p[bd].mean(1)
    res.update(status="ok", T=obs, up_mean_pct=p[ui].mean(), dn_mean_pct=p[di].mean(),
               zA=(obs - A.mean()) / A.std(), pA=pval(obs, A), zB=(obs - B.mean()) / B.std(), pB=pval(obs, B),
               B_lo=float(np.percentile(B, 2.5)), B_hi=float(np.percentile(B, 97.5)), A_sd=float(A.std()), B_sd=float(B.std()),
               B_mean=float(B.mean()))
    res["call"] = ("LOADS" if abs(obs) >= 0.10 and res["pA"] < 0.01 and res["pB"] < 0.01 else "no loading")
    return res

def eval_one_arm(name, genes, p, UD_pos, dec_UD):
    gi = np.array([UD_pos[g] for g in genes if g in UD_pos])
    res = {"set": name, "n": len(genes), "n_in_UD": len(gi)}
    if len(gi) < 3: res["status"] = "not evaluable"; return res
    obs = p[gi].mean() - 0.5
    listed = set(gi.tolist())
    pool_by_dec = {dcl: np.array([i for i in np.where(dec_UD == dcl)[0] if i not in listed]) for dcl in range(10)}
    dec_counts = {dcl: (int(np.sum(dec_UD[gi] == dcl)),) for dcl in range(10)}
    (bs,) = matched_idx(pool_by_dec, dec_counts, N, 1)
    B = p[bs].mean(1) - 0.5
    lo, hi = np.percentile(B, [2.5, 97.5])
    res.update(status="ok", W=obs, B_lo=float(lo), B_hi=float(hi), zB=(obs - B.mean()) / B.std(), pB=pval(obs - B.mean(), B - B.mean()),
               inside_null=bool(lo <= obs <= hi))
    return res

def rank(v):
    return midrank_pct(np.asarray(v, float)) * len(v)

def spearman(a, b):
    ra, rb = rank(a), rank(b); ra -= ra.mean(); rb -= rb.mean()
    return float((ra * rb).sum() / np.sqrt((ra ** 2).sum() * (rb ** 2).sum()))

# ---------- decoders ----------
shift_sha = {}; D = {}
for n in DECODERS:
    pth = f"{shift_dir}/{n}/mean_delta_global.json"
    shift_sha[n] = sha(pth); D[n] = json.load(open(pth))

R_lists, R_one, R_tail, R_vec, R_cov = [], [], [], [], []
sets2 = {k: (QS[k]["up"], QS[k]["down"]) for k in ["S1", "S2", "S3", "S0"]}
for n in DECODERS:
    d = D[n]
    genes = [g for g in og if d.get(g, 0.0) != 0.0]
    UD_pos = {g: i for i, g in enumerate(genes)}
    dv = np.array([d[g] for g in genes]); p = midrank_pct(dv)
    dec_UD = np.array([decile[org_idx[g]] for g in genes])
    R_cov.append({"decoder": n, "n_genes_file": len(d), "n_nonzero": int(sum(1 for v in d.values() if v != 0.0)), "n_UD": len(genes),
                  "primary": n in PRIMARY})
    for k, (up, dn) in sets2.items():
        r = eval_two_arm(k, up, dn, p, UD_pos, dec_UD, None); r["decoder"] = n; R_lists.append(r)
    for k, g in ONEARM.items():
        r = eval_one_arm(k, g, p, UD_pos, dec_UD); r["decoder"] = n; R_one.append(r)
    # tail removal: drop top 2 percent by |d|
    thr = np.quantile(np.abs(dv), 0.98); keepm = np.abs(dv) < thr
    genes2 = [g for g, kk in zip(genes, keepm) if kk]
    UD2 = {g: i for i, g in enumerate(genes2)}; dv2 = dv[keepm]; p2 = midrank_pct(dv2); dec2 = dec_UD[keepm]
    for k in ["S1", "S3"]:
        up, dn = sets2[k]
        r = eval_two_arm(k, up, dn, p2, UD2, dec2, None); r["decoder"] = n; r["variant"] = "top2pct_removed"; R_tail.append(r)
    print(n, "done", flush=True)

# ---------- whole-vector measure: organoid ----------
ko, wt = [0, 1, 2, 3], [4, 5]
def lfc_org(ko_idx):
    w = [i for i in range(6) if i not in ko_idx]
    return np.log2((cpm[:, ko_idx].mean(1) + 0.5) / (cpm[:, w].mean(1) + 0.5))
splits = list(itertools.combinations(range(6), 4))
lfc_all = {s: lfc_org(list(s)) for s in splits}
obs_s = tuple(ko)
for n in DECODERS:
    d = D[n]; sel = [i for i, g in enumerate(og) if d.get(g, 0.0) != 0.0]
    dv = np.array([d[og[i]] for i in sel])
    rhos = {s: spearman(lfc_all[s][sel], dv) for s in splits}
    ro = rhos[obs_s]
    # splits that are the sign-flip complement are not distinct libraries sets here (4 v 2): rank of |obs| among all 15
    pperm = float(np.mean([abs(v) >= abs(ro) - 1e-12 for v in rhos.values()]))
    R_vec.append({"signature": "organoid_GSE156243_KO_v_WT", "decoder": n, "rho": ro, "n_genes": len(sel),
                  "n_splits": len(splits), "p_perm": pperm, "max_abs_rho_other_splits": max(abs(v) for s, v in rhos.items() if s != obs_s)})

# ---------- mouse ----------
tx2g, gsym, patch_tx = {}, {}, set()
for l in gzip.open(fasta_f, "rt"):
    if l[0] != ">": continue
    tid = l[1:].split(" ", 1)[0]; gid = re.search(r"gene:(\S+)", l).group(1); s = re.search(r"gene_symbol:(\S+)", l)
    if "_PATCH" in l.split(" ", 3)[2]: patch_tx.add(tid); continue
    tx2g[tid] = gid; gsym[gid] = s.group(1) if s else ""
sym_ids = {}
for gid, s in gsym.items():
    if s: sym_ids.setdefault(s.upper(), []).append(gid)
def load_mouse(path):
    f = gzip.open(path, "rt"); h = f.readline().rstrip("\n").split("\t"); an = h[3:]; ids, rows = [], []
    for l in f:
        p_ = l.rstrip("\n").split("\t"); ids.append(p_[0]); rows.append(p_[3:])
    M = np.array(rows, dtype=float); gl = sorted(set(tx2g[i] for i in ids if i in tx2g)); gi = {g: k for k, g in enumerate(gl)}
    G = np.zeros((len(gl), M.shape[1]))
    for k, i in enumerate(ids):
        if i in tx2g: G[gi[tx2g[i]]] += M[k]
    return an, gl, G
ha, hg, hG = load_mouse(hippo_f); ca, cg, cG = load_mouse(cortex_f)
CONTR = [("H_S", "h", ["S_KO_1", "S_KO_2", "S_KO_3"], ["S_Ctrl_1", "S_Ctrl_2"], True),
         ("H_N", "h", ["N_KO_1", "N_KO_2"], ["N_Ctrl_1", "N_Ctrl_2"], True),
         ("H_null", "h", ["KO_1", "KO_2"], ["WT_1", "WT_2", "WT_3"], True),
         ("C_S", "c", ["CRTX_S_KO_1", "CRTX_S_KO_2", "CRTX_S_KO_3"], ["CRTX_S_Ctrl_1", "CRTX_S_Ctrl_2", "CRTX_S_Ctrl_3", "CRTX_S_Ctrl_4"], True),
         ("CC_SW", "h", ["S_Ctrl_1", "S_Ctrl_2"], ["WT_1", "WT_2", "WT_3"], False),
         ("CC_NW", "h", ["N_Ctrl_1", "N_Ctrl_2"], ["WT_1", "WT_2", "WT_3"], False),
         ("CC_SN", "h", ["S_Ctrl_1", "S_Ctrl_2"], ["N_Ctrl_1", "N_Ctrl_2"], False)]
for cname, reg, kon, ctn, is_del in CONTR:
    an, gl, G = (ha, hg, hG) if reg == "h" else (ca, cg, cG)
    names = kon + ctn; cols = [an.index(x) for x in names]; X = G[:, cols]
    nk = len(kon)
    expr = X.mean(1) >= 1.0                        # P4 universe threshold (mean over the contrast's animals)
    unique = np.array([len(sym_ids.get(gsym[g].upper(), [])) == 1 if gsym[g] else False for g in gl])
    use = expr & unique
    syms = [gsym[g].upper() for g, u in zip(gl, use) if u]
    Xu = X[use]
    def lfc_of(kidx):
        w = [i for i in range(len(names)) if i not in kidx]
        return np.log2((Xu[:, list(kidx)].mean(1) + 0.5) / (Xu[:, w].mean(1) + 0.5))
    sp = list(itertools.combinations(range(len(names)), nk))
    lfcs = {s: lfc_of(s) for s in sp}
    obs_s = tuple(range(nk))
    for n in DECODERS:
        d = D[n]; sel = [i for i, s_ in enumerate(syms) if d.get(s_, 0.0) != 0.0]
        dv = np.array([d[syms[i]] for i in sel])
        rhos = {s: spearman(lfcs[s][sel], dv) for s in sp}
        ro = rhos[obs_s]
        R_vec.append({"signature": f"mouse_{cname}", "deletion_contrast": is_del, "decoder": n, "rho": ro, "n_genes": len(sel),
                      "n_splits": len(sp), "p_perm": float(np.mean([abs(v) >= abs(ro) - 1e-12 for v in rhos.values()])),
                      "max_abs_rho_other_splits": max(abs(v) for s, v in rhos.items() if s != obs_s)})
    print("mouse", cname, "done", flush=True)

json.dump({"seed": SEED, "N": N, "shift_sha256": shift_sha, "input_sha256": {"query_sets": sha(qsets), "counts": sha(counts_f), "markers": sha(markers_f),
           "hippo": sha(hippo_f), "cortex": sha(cortex_f), "ensembl92_cdna": sha(fasta_f)}, "coverage": R_cov, "lists": R_lists, "one_arm": R_one,
           "tail_removed": R_tail, "vector": R_vec}, open(f"{out}/results.json", "w"), indent=1, default=float)
def tsv(name, rows):
    keys = []
    for r in rows:
        for k in r:
            if k not in keys: keys.append(k)
    with open(f"{out}/{name}", "w") as fh:
        fh.write("\t".join(keys) + "\n")
        for r in rows: fh.write("\t".join("" if r.get(k) is None else (f"{r[k]:.4g}" if isinstance(r[k], float) else str(r[k])) for k in keys) + "\n")
tsv("coverage.tsv", R_cov); tsv("lists_T.tsv", R_lists); tsv("one_arm_W.tsv", R_one); tsv("tail_removed_T.tsv", R_tail); tsv("vector_rho.tsv", R_vec)
print("written", out)
