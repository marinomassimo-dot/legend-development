"""Nuclei: Q3 counts, Q4, Q5, Q6 (nuclei), Q8. python3 -I"""
import json
import numpy as np

OUT = "/home/desktop/.claude/jobs/b9ec2871/tmp/blind"
STEROL = ("Hmgcr Hmgcs1 Mvd Mvk Pmvk Idi1 Fdft1 Sqle Lss Cyp51 Tm7sf2 Msmo1 Nsdhl "
          "Hsd17b7 Ebp Sc5d Dhcr7 Dhcr24 Acat2").split()
Q6 = "Nrg1 Nrg3 Nfasc Ncam1 Bdnf Lingo1 Apoe Abca1 Ldlr Srebf2".split()

z = np.load(f"{OUT}/nuc_sparse.npz", allow_pickle=False)
rows, cols, vals, geno, genes = z["rows"], z["cols"], z["vals"], z["geno"], z["genes"]
lab = np.load(f"{OUT}/nuc_labels.npz")
final, pernuc, cluster = lab["pernuc"], lab["pernuc"], lab["cluster"]
N = len(geno); G = len(genes)
tot = np.bincount(cols, weights=vals, minlength=N)
rng = np.random.default_rng(7)

# gene symbol lookup (first occurrence for duplicated symbols; list duplicates among interest)
gi = {}
for i, g in enumerate(genes):
    gi.setdefault(g, i)
dups = [g for g in STEROL + Q6 + ["Cntn1"] if (genes == g).sum() != 1]
print("duplicated or missing among genes of interest:", dups)
sidx = np.array([gi[g] for g in STEROL])

# ------------- Q3 -------------
def table(labels, title, order):
    print(f"\n{title}")
    print("class | ctrl n (%) | ko n (%) | ko/ctrl % ratio")
    nc, nk = (geno == 0).sum(), (geno == 1).sum()
    out = {}
    for c in order:
        a = int(((labels == c) & (geno == 0)).sum()); b = int(((labels == c) & (geno == 1)).sum())
        out[c] = (a, b)
        print(f"{c:12s} {a:5d} ({100*a/nc:5.1f}%)  {b:5d} ({100*b/nk:5.1f}%)  {((b/nk)/(a/nc)) if a else float('nan'):.2f}")
    print("total", nc, nk)
    return out

order = ["ExN", "InN", "Astro", "OPC", "COP_NFOL", "MOL", "Micro", "Vasc", "unassigned"]
q3 = table(final, "Q3 primary (cluster-based) rule", order)
order2 = ["ExN", "InN", "Astro", "OPC", "COP_NFOL", "MOL", "OL_unspecified", "Micro", "Vasc", "unassigned"]
q3b = table(pernuc, "Q3 secondary (per-nucleus) rule", order2)
# agreement
agree = (np.where(np.isin(final, ["OPC", "COP_NFOL", "MOL"]), final, final) == pernuc).mean()
print("agreement of the two rules over all nuclei: %.3f" % agree)
for c in ["ExN", "Astro", "OPC", "COP_NFOL", "MOL"]:
    m = final == c
    print(c, "primary n", int(m.sum()), "agree with per-nucleus", round(float((pernuc[m] == c).mean()), 3))
print("UMI per nucleus (median) ctrl/ko overall:", np.median(tot[geno == 0]), np.median(tot[geno == 1]))
for c in order:
    m = final == c
    if m.sum():
        print(f"  {c:11s} median UMI ctrl {np.median(tot[m & (geno==0)]) if (m&(geno==0)).any() else np.nan:.0f} ko {np.median(tot[m & (geno==1)]) if (m&(geno==1)).any() else np.nan:.0f}")
print("cluster x genotype counts for the cluster-level view:")
print(" ".join(f"{j}:{int(((cluster==j)&(geno==0)).sum())}/{int(((cluster==j)&(geno==1)).sum())}" for j in range(cluster.max() + 1)))


# ------------- per-class gene tools -------------
def rankdata(a):
    order = np.argsort(a, kind="mergesort"); s = a[order]; n = len(a)
    start = np.r_[True, s[1:] != s[:-1]]; idx = np.flatnonzero(start); cnt = np.diff(np.r_[idx, n])
    avg = idx + (cnt + 1) / 2.0
    r = np.empty(n); r[order] = np.repeat(avg, cnt); return r


def class_matrix(cells):
    """gene-major dense lognorm matrix for the given cells (G x n) + raw counts"""
    pos = -np.ones(N, int); pos[cells] = np.arange(len(cells))
    m = pos[cols] >= 0
    R = np.zeros((G, len(cells)), np.float32); R[rows[m], pos[cols[m]]] = vals[m]
    L = np.zeros_like(R)
    L[rows[m], pos[cols[m]]] = np.log1p(vals[m] / tot[cols[m]] * 1e4)
    return R, L


def rb_all(L, g):
    """per-gene rank-biserial KO vs ctrl (positive: KO higher). g: 0/1 per column"""
    n = L.shape[1]; n0 = int((g == 0).sum()); n1 = n - n0
    out = np.full(L.shape[0], np.nan)
    for i in range(L.shape[0]):
        row = L[i]; nz = np.flatnonzero(row)
        if len(nz) == 0:
            out[i] = 0.0; continue
        zc = n - len(nz)
        r = np.empty(n); r[row == 0] = (zc + 1) / 2.0
        r[nz] = zc + rankdata(row[nz])
        U = r[g == 1].sum() - n1 * (n1 + 1) / 2
        out[i] = 2 * U / (n0 * n1) - 1
    return out


def summarize_class(cname):
    cells = np.flatnonzero(final == cname)
    g = geno[cells]
    R, L = class_matrix(cells)
    det = (R > 0).mean(1)
    rb = rb_all(L, g)
    return dict(cells=cells, g=g, R=R, L=L, det=det, rb=rb)


res = {}
for cname in ["Astro", "ExN"]:
    S = summarize_class(cname)
    res[cname] = S
    det, rb, g = S["det"], S["rb"], S["g"]
    print(f"\n=== Q4 {cname}: n ctrl {(g==0).sum()} ko {(g==1).sum()}; genes detected in any nucleus {(det>0).sum()}, >5% {(det>0.05).sum()}")
    sm = np.zeros(G, bool); sm[sidx] = True
    bgmask = (det > 0.05) & ~sm
    sm5 = sm & (det > 0.05)
    print("sterol genes detected >5%:", int(sm5.sum()), "of 19; below:", [(STEROL[k], round(float(det[sidx[k]]), 3)) for k in range(19) if det[sidx[k]] <= 0.05])
    print("per-gene RB (KO vs ctrl) and detection:")
    print("  " + "  ".join(f"{STEROL[k]}:{rb[sidx[k]]:+.3f}({det[sidx[k]]*100:.0f}%)" for k in range(19)))

    def cmp(sel, bgsel, label):
        a = rb[sel]; b = rb[bgsel]
        both = np.r_[a, b]
        r = rankdata(both); U = r[:len(a)].sum() - len(a) * (len(a) + 1) / 2
        rbs = 2 * U / (len(a) * len(b)) - 1
        idx = np.flatnonzero(bgsel)
        draws = np.array([rb[rng.choice(idx, len(a), replace=False)].mean() for _ in range(20000)])
        drawsm = np.array([np.median(rb[rng.choice(idx, len(a), replace=False)]) for _ in range(20000)])
        p_mean = (1 + (draws <= a.mean()).sum()) / 20001; p_med = (1 + (drawsm <= np.median(a)).sum()) / 20001
        print(f"  {label}: n sterol {len(a)}, n bg {len(b)}; sterol median RB {np.median(a):+.3f} mean {a.mean():+.3f}, n negative {(a<0).sum()}; bg median {np.median(b):+.4f} mean {b.mean():+.4f}; "
              f"rank-biserial sterol vs bg {rbs:+.3f}; one-sided resampling p(mean<=obs) {p_mean:.4g}, p(median<=obs) {p_med:.4g}; bg frac RB<0 {(b<0).mean():.3f}")
    print(" (a) background = all non-sterol genes detected in >5% of class nuclei")
    cmp(sm5, bgmask, "sterol>5% only")
    # (a) with all 19 sterol genes
    cmp(sm & (det > 0), bgmask, "all 19 sterol (detected>0)")
    # (b) detection-matched
    pool = np.flatnonzero((det >= 0.01) & ~sm)
    nn = 40
    obs_set = np.flatnonzero(sm & (det > 0))
    draws = []; drawsm = []
    cands = []
    for k in obs_set:
        o = np.argsort(np.abs(det[pool] - det[k]))[:nn]
        cands.append(pool[o])
    for _ in range(20000):
        pick = np.array([c[rng.integers(nn)] for c in cands])
        v = rb[pick]; draws.append(v.mean()); drawsm.append(np.median(v))
    draws = np.array(draws); drawsm = np.array(drawsm)
    a = rb[obs_set]
    print(f" (b) detection-fraction-matched (each sterol gene -> random one of its {nn} nearest non-sterol genes by detection fraction, genes >=1% detected): "
          f"n sterol {len(a)}, observed mean RB {a.mean():+.3f} median {np.median(a):+.3f}; matched-null mean {draws.mean():+.4f} sd {draws.std():.4f}; "
          f"p(mean<=obs) {(1 + (draws <= a.mean()).sum())/20001:.4g}; p(median<=obs) {(1 + (drawsm <= np.median(a)).sum())/20001:.4g}")
    # same, restricted to sterol >5%
    obs5 = np.flatnonzero(sm5)
    cands5 = [pool[np.argsort(np.abs(det[pool] - det[k]))[:nn]] for k in obs5]
    d5 = np.array([rb[np.array([c[rng.integers(nn)] for c in cands5])].mean() for _ in range(20000)])
    print(f"     (b) restricted to sterol>5%: n {len(obs5)}, obs mean {rb[obs5].mean():+.3f}; null mean {d5.mean():+.4f}; p {(1 + (d5 <= rb[obs5].mean()).sum())/20001:.4g}")
    # depth / pseudobulk context
    R = S["R"]
    ctrl = g == 0
    cp = R / tot[S["cells"]] * 1e4
    lfc = np.log2((cp[:, ~ctrl].mean(1) + 1e-3) / (cp[:, ctrl].mean(1) + 1e-3))
    S["lfc"] = lfc
    print("  pseudobulk log2(CP10k KO/ctrl) sterol:", "  ".join(f"{STEROL[k]}:{lfc[sidx[k]]:+.2f}" for k in range(19)))
    print("  median pseudobulk log2FC sterol %.3f; all genes>5%% %.3f" % (np.median(lfc[sidx]), np.median(lfc[(det > 0.05)])))
    print("  median UMI/nucleus ctrl %.0f ko %.0f; genes detected per nucleus median ctrl %.0f ko %.0f" % (
        np.median(tot[S['cells']][ctrl]), np.median(tot[S['cells']][~ctrl]),
        np.median((R[:, ctrl] > 0).sum(0)), np.median((R[:, ~ctrl] > 0).sum(0))))
    # RB between depth and genotype in this class: rank-biserial of total UMI
    r_ = rankdata(tot[S['cells']]); n0 = ctrl.sum(); n1 = (~ctrl).sum()
    print("  rank-biserial of total UMI (KO vs ctrl): %+.3f" % (2 * (r_[~ctrl].sum() - n1 * (n1 + 1) / 2) / (n0 * n1) - 1))

# ------------- Q5 -------------
print("\n=== Q5 Cntn1")
S = res["ExN"]; rb, det = S["rb"], S["det"]; k = gi["Cntn1"]
for lab_, mask in [("detected >5% in ExN", det > 0.05), ("detected >=1%", det >= 0.01), ("detected in any ExN nucleus", det > 0)]:
    idx = np.flatnonzero(mask)
    order_ = idx[np.argsort(rb[idx], kind="mergesort")]
    rr = rankdata(rb[idx])
    pos = int(np.flatnonzero(idx == k)[0]) if k in idx else None
    print(f"  {lab_}: n genes {len(idx)}; Cntn1 RB {rb[k]:+.3f}, detection {det[k]*100:.1f}%; rank (avg ties, 1=most decreased) {rr[pos]:.1f}; competition rank {int((rb[idx] < rb[k]).sum()) + 1}")
print("  Cntn1 mean expression per class, control pool (CP10k mean | lognorm mean | % nuclei detected | n):")
for c in order:
    m = (final == c) & (geno == 0)
    if not m.any():
        continue
    cells = np.flatnonzero(m)
    sel = np.isin(cols, cells) & (rows == k)
    cnt = np.zeros(N); np.add.at(cnt, cols[sel], vals[sel])
    cp = cnt[cells] / tot[cells] * 1e4
    print(f"   {c:11s} {cp.mean():7.3f} | {np.log1p(cp).mean():6.3f} | {100*(cnt[cells]>0).mean():5.1f}% | n={len(cells)}")
print("  Cntn1 in KO pool, same classes (CP10k mean):")
print("   " + "  ".join(f"{c}:{(lambda cells: (np.bincount(cols[np.isin(cols, cells) & (rows==k)], weights=vals[np.isin(cols, cells) & (rows==k)], minlength=N)[cells]/tot[cells]*1e4).mean())(np.flatnonzero((final==c)&(geno==1))):.3f}" for c in order if ((final == c) & (geno == 1)).any()))

# ------------- Q6 nuclei -------------
print("\n=== Q6 excitatory nuclei: RB (KO vs ctrl), pseudobulk log2FC (CP10k), detection %")
S = res["ExN"]
for gname in Q6 + ["Cntn1"]:
    i = gi[gname]
    print(f"  {gname:7s} RB {S['rb'][i]:+.3f}  log2FC {S['lfc'][i]:+.3f}  detection {S['det'][i]*100:5.1f}%")
print("  Astro nuclei for the same genes:")
S = res["Astro"]
for gname in Q6:
    i = gi[gname]
    print(f"  {gname:7s} RB {S['rb'][i]:+.3f}  log2FC {S['lfc'][i]:+.3f}  detection {S['det'][i]*100:5.1f}%")

# ------------- Q8 -------------
print("\n=== Q8 composition-only expectation for sterol genes")
classes = [c for c in order if (final == c).any()]
def class_mean_cp(c, g):
    cells = np.flatnonzero((final == c) & (geno == g))
    pos = -np.ones(N, int); pos[cells] = np.arange(len(cells))
    m = (pos[cols] >= 0) & np.isin(rows, sidx)
    A = np.zeros((19, len(cells)))
    smap = {s: i for i, s in enumerate(sidx)}
    ri = np.array([smap[r] for r in rows[m]])
    A[ri, pos[cols[m]]] = vals[m]
    return A, tot[cells]
# per-class mean raw counts and mean totals
ctrl_raw = {}; ctrl_tot = {}; ko_raw = {}; ko_tot = {}; nC = {}; nK = {}
for c in classes:
    A, t = class_mean_cp(c, 0); ctrl_raw[c] = A.mean(1); ctrl_tot[c] = t.mean(); ctrl_cp = None
    ctrl_cp = (A / t * 1e4).mean(1); ctrl_raw[c + "_cp"] = ctrl_cp
    nC[c] = len(t)
    A, t = class_mean_cp(c, 1); ko_raw[c] = A.mean(1); ko_tot[c] = t.mean() if len(t) else np.nan
    ko_raw[c + "_cp"] = (A / t * 1e4).mean(1) if len(t) else np.zeros(19); nK[c] = len(t)
wC = np.array([nC[c] for c in classes], float); wC /= wC.sum()
wK = np.array([nK[c] for c in classes], float); wK /= wK.sum()
E_cp = np.array([ctrl_raw[c + "_cp"] for c in classes])   # classes x 19, control expression (CP10k)
E_raw = np.array([ctrl_raw[c] for c in classes]); T = np.array([ctrl_tot[c] for c in classes])
E_ko_cp = np.array([ko_raw[c + "_cp"] for c in classes])
E_ko_raw = np.array([ko_raw[c] for c in classes]); T_ko = np.array([ko_tot[c] for c in classes])
# method 1: equal weight per nucleus on CP10k
pool_ctrl1 = wC @ E_cp; pool_exp1 = wK @ E_cp; pool_obs1 = wK @ E_ko_cp
# method 2: UMI-weighted pseudobulk (sum counts / sum totals)
pool_ctrl2 = (wC @ E_raw) / (wC @ T); pool_exp2 = (wK @ E_raw) / (wK @ T)
pool_obs2 = (wK @ np.nan_to_num(E_ko_raw)) / (wK @ np.nan_to_num(T_ko))
l1 = np.log2(pool_exp1 / pool_ctrl1); lo1 = np.log2(pool_obs1 / pool_ctrl1)
l2 = np.log2(pool_exp2 / pool_ctrl2); lo2 = np.log2(pool_obs2 / pool_ctrl2)
print("class composition ctrl%/ko%:", {c: (round(100 * a, 1), round(100 * b, 1)) for c, a, b in zip(classes, wC, wK)})
print("gene: composition-only log2 (CP10k nucleus-weighted) | (UMI-weighted) | observed pooled log2 (CP10k) | (UMI-weighted)")
for k_, s in enumerate(STEROL):
    print(f"  {s:8s} {l1[k_]:+.3f} {l2[k_]:+.3f} | {lo1[k_]:+.3f} {lo2[k_]:+.3f}")
print("MEDIAN over 19 sterol genes: composition-only %.3f (nucleus-wt) %.3f (UMI-wt); observed pooled %.3f %.3f" % (
    np.median(l1), np.median(l2), np.median(lo1), np.median(lo2)))
print("number of sterol genes with composition-only log2<0: %d / %d (UMI-wt)" % ((l1 < 0).sum(), (l2 < 0).sum()))
# fraction of observed pooled change explained
print("ratio median composition-only / median observed pooled: %.3f (nucleus-wt) %.3f (UMI-wt)" % (np.median(l1) / np.median(lo1), np.median(l2) / np.median(lo2)))
# bootstrap over nuclei for composition-only median
def boot(nb=1000):
    meds1, meds2 = [], []
    cl_idx = {c: np.flatnonzero(final == c) for c in classes}
    nC_all = (geno == 0).sum(); nK_all = (geno == 1).sum()
    ko_cells = np.flatnonzero(geno == 1); lab_ko = final[ko_cells]
    ct_cells = np.flatnonzero(geno == 0); lab_ct = final[ct_cells]
    for _ in range(nb):
        a = rng.choice(lab_ct, len(lab_ct)); b = rng.choice(lab_ko, len(lab_ko))
        wc = np.array([(a == c).mean() for c in classes]); wk = np.array([(b == c).mean() for c in classes])
        meds1.append(np.median(np.log2((wk @ E_cp) / (wc @ E_cp))))
        meds2.append(np.median(np.log2(((wk @ E_raw) / (wk @ T)) / ((wc @ E_raw) / (wc @ T)))))
    return np.percentile(meds1, [2.5, 97.5]), np.percentile(meds2, [2.5, 97.5])
b1, b2 = boot()
print("bootstrap (nuclei resampled within pool; ignores animal-level variance) 95%% interval of composition-only median: nucleus-wt [%.3f, %.3f] UMI-wt [%.3f, %.3f]" % (*b1, *b2))
# translate to bulk scale using hippocampus S control TPM
bz = np.load(f"{OUT}/hippo_S_sterol.npz")
ctpm = bz["ctrl"].mean(1)
for nm, l in (("nucleus-wt", l1), ("UMI-wt", l2)):
    pred = np.log2(ctpm * 2 ** l + 1) - np.log2(ctpm + 1)
    obsb = np.log2(bz["ko"] + 1).mean(1) - np.log2(bz["ctrl"] + 1).mean(1)
    print(f"bulk scale ({nm}): predicted median log2(TPM+1) diff from composition alone {np.median(pred):+.3f}; observed hippo_S bulk median {np.median(obsb):+.3f}; fraction {np.median(pred)/np.median(obsb):.3f}")
# per-class contributions to the sterol pool (control)
print("share of pooled control sterol-gene signal (median over genes, nucleus-wt) by class:")
sh = (wC[:, None] * E_cp) / pool_ctrl1[None]
for c, s_ in zip(classes, np.median(sh, axis=1)):
    print(f"   {c:11s} {100*s_:5.1f}%")
# same exercise for a random gene reference? -> composition-only effect for ALL genes, to see where sterol sits
