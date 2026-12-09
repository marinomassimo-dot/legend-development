"""ADV-608: is the cerebellar OXPHOS programme of the P47T hypomorph neuron-intrinsic or composition? Implements
PREREG_ADV608_SCI_20261209.md sections 3 and 4 (T1 to T5) on held data. Stdlib + numpy.

Usage: python3 -I oxphos_composition_adv608.py <GSE215425_processed_data.csv.gz> <mh_msigdb_2023.2.Mm.gmt>
           <p47t_reanalysis_it12.py> <class_ibaq_adv608.tsv> <outdir>

The statistics helpers (betacf .. logcpm) are read verbatim from lines 42 to 125 of IT12's p47t_reanalysis_it12.py and
exec'd, so TMM, logCPM, Welch, BH and the GSEA ranking statistic are IT12's own code. The GSEA loop is IT12's, with the
leading edge kept. class_ibaq_adv608.tsv is produced by extract_class_ibaq_adv608.py (third-party derived, not committed).
"""
import sys

if len(sys.argv) != 6:
    print(__doc__)
    raise SystemExit(0)
import collections
import csv
import gzip
import itertools
import math
import os

import numpy as np

counts_p, gmt_p, it12_p, ibaq_p, out = sys.argv[1:6]
os.makedirs(out, exist_ok=True)
src = open(it12_p).read().split("\n")
assert src[41].startswith("# ---------- statistics helpers"), src[41]
assert src[124].lstrip().startswith("return np.log2"), src[124]
exec("\n".join(src[41:125]))  # betacf ibeta t_two_sided_p welch bh exact_perm_p spearman tmm_factors logcpm

LOG = open(os.path.join(out, "run_log_adv608.txt"), "w")


def L(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.write(s + "\n")


def tsv(name, header, rows):
    with open(os.path.join(out, name), "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for r in rows:
            assert len(r) == len(header), (name, r)
            w.writerow(r)


# ---------------- data ----------------
with gzip.open(counts_p, "rt") as fh:
    rd = csv.reader(fh, delimiter="\t")
    head = next(rd)
    rows = list(rd)
cols = head[2:]
sym = [r[1] for r in rows]
C = np.array([[float(v) for v in r[2:]] for r in rows])
by = {}
for i, s in enumerate(sym):
    if s not in by or C[i].sum() > C[by[s]].sum():
        by[s] = i
hallmark = {}
for line in open(gmt_p):
    p = line.rstrip("\n").split("\t")
    hallmark[p[0]] = [g for g in p[2:] if g]
OX = hallmark["HALLMARK_OXIDATIVE_PHOSPHORYLATION"]
RNA_SETS = {
    "ASTRO_IT12": ["Gfap", "Aqp4", "Aldh1l1", "Slc1a3", "Slc1a2", "Gja1", "Sox9", "Vim", "Cd44", "Serpina3n", "Lcn2"],
    "MICRO_IT12": ["Aif1", "Cx3cr1", "Tmem119", "P2ry12", "Csf1r", "Hexb", "Cd68", "Trem2"],
    "OLIGO_IT12": ["Mbp", "Plp1", "Mog", "Mobp", "Mag"],
    "NEURON_IT12": ["Snap25", "Syt1", "Rbfox3", "Slc17a7", "Gad1", "Gad2", "Stmn2", "Camk2a"],
    "MATURE_ADV303": ["Mbp", "Plp1", "Mobp", "Mog", "Mag", "Mal", "Opalin", "Aspa", "Ermn", "Klk6", "Cnp"],
    "ACTIVITY_IEG": ["Fos", "Fosb", "Junb", "Jun", "Egr1", "Egr2", "Egr4", "Arc", "Npas4", "Nr4a1", "Nptx2", "Bdnf", "Dusp1"],
}
PDK = ["Pdk2", "Pdha1", "Pdp1", "Pdk1", "Pdk3", "Pdk4", "Pdp2"]

# protein class table
P = {}
with open(ibaq_p) as fh:
    rd = csv.DictReader(fh, delimiter="\t")
    for r in rd:
        P[r["gene"]] = r
DEFS = {
    "M-cult": {"NEURON": "cultured|cortical neurons div15", "ASTRO": "cultured|Astrocytes",
               "OLIGO": "cultured|mature Oligodendrocytes", "MICRO": "cultured|adult microglia"},
    "M-CGN": {"NEURON": "single|CGNeurons", "ASTRO": "single|Astrocytes",
              "OLIGO": "single|Oligodendrocytes div04", "MICRO": "single|adult Microglia"},
    "acute-P8 (descriptive; neurons are PSA-NCAM+ progenitors)": {
        "NEURON": "single|Brain Neurons", "ASTRO": "single|Brain Astrocytes",
        "OLIGO": "single|Brain Oligodendrocytes", "MICRO": "single|Brain Microglia"},
}
CLASSES = ["NEURON", "ASTRO", "OLIGO", "MICRO"]


def shares(gene, d):
    r = P.get(gene)
    if r is None:
        return None
    try:
        med = [float(r[d[c] + "|median_ibaq"]) for c in CLASSES]
        npos = [int(r[d[c] + "|n_pos"]) for c in CLASSES]
    except ValueError:
        return None
    tot = sum(med)
    if tot <= 0:
        return None
    return [m / tot for m in med], med, npos


def prep(reg, drop=()):
    idx = [j for j, c in enumerate(cols) if c.startswith(reg + "_") and c.split("_", 2)[2] not in drop]
    animals = [cols[j].split("_", 2)[2] for j in idx]
    geno = np.array([1 if "P47T" in cols[j] else 0 for j in idx])
    cnt = C[:, idx]
    f, ref = tmm_factors(cnt[cnt.sum(1) > 0])
    lib_eff = cnt.sum(0) * f
    lc = logcpm(cnt, lib_eff)
    cpm = cnt / lib_eff * 1e6
    return dict(idx=idx, animals=animals, geno=geno, lc=lc, cpm=cpm, cpm_mean=cpm.mean(1))


def score(d, genes):
    ii = [by[g] for g in genes if g in by and d["cpm_mean"][by[g]] >= 1]
    cen = d["lc"] - d["lc"].mean(1, keepdims=True)
    return cen[ii].mean(0), [sym[i] for i in ii]


def gsea(d, seed=20261031, nperm=2000):
    """IT12's re-implementation (pre-ranked by Welch t, weight 1, gene-label permutation) with the leading edge kept."""
    geno, lc, cpm = d["geno"], d["lc"], d["cpm"]
    nmin = min(int(geno.sum()), int((1 - geno).sum()))
    keep = (cpm >= 1).sum(1) >= nmin
    x, y = lc[:, geno == 0], lc[:, geno == 1]
    nx, ny = x.shape[1], y.shape[1]
    vx, vy = x.var(1, ddof=1), y.var(1, ddof=1)
    se2 = vx / nx + vy / ny
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (y.mean(1) - x.mean(1)) / np.sqrt(se2)
    t[~keep] = np.nan
    gi = np.where(keep & np.isfinite(t))[0]
    seen = {}
    for i in gi:
        s = sym[i]
        if s not in seen or cpm[i].mean() > cpm[seen[s]].mean():
            seen[s] = i
    gi = np.array(sorted(seen.values(), key=lambda i: -t[i]))
    stat = t[gi]
    names = [sym[i] for i in gi]
    pos = {n: k for k, n in enumerate(names)}
    absstat = np.abs(stat)
    N = len(gi)
    rng = np.random.default_rng(seed)

    def es_of(pos_mask):
        k = pos_mask.sum()
        hit = np.where(pos_mask, absstat, 0.0)
        nr = hit.sum()
        run = np.cumsum(np.where(pos_mask, hit / nr, -1.0 / (N - k)))
        mx, mn = run.max(), run.min()
        return (mx if abs(mx) >= abs(mn) else mn), run

    res = []
    for hs, genes in hallmark.items():
        gg = [g for g in genes if g in pos]
        if len(gg) < 15:
            continue
        mask = np.zeros(N, bool)
        mask[[pos[g] for g in gg]] = True
        es, run = es_of(mask)
        perm = np.empty(nperm)
        for b in range(nperm):
            m = np.zeros(N, bool)
            m[rng.choice(N, size=len(gg), replace=False)] = True
            perm[b] = es_of(m)[0]
        pe = perm[perm >= 0] if es >= 0 else perm[perm < 0]
        nes = es / np.abs(pe).mean() if len(pe) else float("nan")
        pval = (np.sum(np.abs(pe) >= abs(es)) + 1) / (len(pe) + 1)
        if es >= 0:
            peak = int(np.argmax(run))
            le = [names[j] for j in np.where(mask[:peak + 1])[0]]
        else:
            peak = int(np.argmin(run))
            le = [names[j] for j in np.where(mask[peak:])[0] + peak]
        res.append(dict(hs=hs, n=len(gg), es=es, nes=nes, p=pval, le=le))
    q = bh([r["p"] for r in res])
    for r, qq in zip(res, q):
        r["q"] = qq
    return {r["hs"]: r for r in res}


def fisher_greater(a, b, c, dd):
    """one-sided Fisher exact P(X >= a): a = LE in class, b = LE not, c = comparator in class, dd = comparator not."""
    n1, n2, k = a + b, c + dd, a + c
    tot = n1 + n2
    return sum(math.comb(k, x) * math.comb(tot - k, n1 - x) for x in range(a, min(n1, k) + 1)) / math.comb(tot, n1)


def ols_resid(y, S):
    X = np.column_stack([np.ones(len(y)), S])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    return y - X @ b, b


# ---------------- cerebellum ----------------
HK = "HALLMARK_OXIDATIVE_PHOSPHORYLATION"
cb = prep("CB")
an, geno = cb["animals"], cb["geno"]
L("CB animals", an, "genotype", geno.tolist(), "TMM done; genes in table", len(sym))
mut = [k for k in range(len(an)) if geno[k] == 1]
wt = [k for k in range(len(an)) if geno[k] == 0]
g_full = gsea(cb)
r = g_full[HK]
LE = r["le"]
L("CB full GSEA OXPHOS: NES %.2f ES %.3f q %.4g LE %d n_genes %d (IT12: NES 2.85, q 0.00694, LE 130, n 194)" % (r["nes"], r["es"], r["q"], len(LE), r["n"]))
open(os.path.join(out, "leading_edge_genes_adv608.txt"), "w").write("\n".join(LE) + "\n")
call = {h: (v["nes"] > 0 and v["q"] < 0.05) for h, v in g_full.items()}
L("CB hallmarks called positive (NES>0, q<0.05):", sorted(h.replace("HALLMARK_", "") for h, c in call.items() if c))

# class marker sets from protein shares
marker_rows, MK = [], {}
for dn, d in DEFS.items():
    for cl in CLASSES:
        cand = []
        for g in P:
            s = shares(g, d)
            if s is None or g in OX or g not in by or cb["cpm_mean"][by[g]] < 1:
                continue
            sh, med, npos = s
            k = CLASSES.index(cl)
            if npos[k] >= 2 and sh[k] >= 0.6:
                cand.append((med[k], g, sh[k]))
        cand.sort(reverse=True)
        top = cand[:60]
        MK[(dn, cl)] = [g for _, g, _ in top]
        L(dn, cl, "candidates", len(cand), "used", len(top), "(thin if < 15)" if len(top) < 15 else "")
        for mval, g, sh in top:
            marker_rows.append([dn, cl, g, "%.3f" % sh, "%.0f" % mval])
tsv("marker_sets_adv608.tsv", ["definition", "class", "gene", "share_in_class", "median_ibaq_in_class"], marker_rows)

# per-animal scores (7 libraries)
SC = {}
SC["OXPHOS"], used = score(cb, OX)
L("OXPHOS expressed genes used:", len(used), "of", len(OX))
SC["OXPHOS_LE"], _ = score(cb, LE)
for dn in DEFS:
    for cl in CLASSES:
        if len(MK[(dn, cl)]) >= 15 or dn.startswith("acute"):
            SC[dn + "|" + cl], _ = score(cb, MK[(dn, cl)])
for n, gl in RNA_SETS.items():
    SC["RNA|" + n], _ = score(cb, gl)
arow = []
for n, v in SC.items():
    for k, a in enumerate(an):
        arow.append(["CB", n, a, "P47T" if geno[k] else "WT", "%.4f" % v[k]])
tsv("per_animal_scores_adv608.tsv", ["region", "set", "animal", "genotype", "score_centred_log2cpm"], arow)


def gdiff(v):
    return v[geno == 1].mean() - v[geno == 0].mean()


def centred(v):
    o = v.copy()
    for gv in (0, 1):
        o[geno == gv] -= v[geno == gv].mean()
    return o


ox = SC["OXPHOS"]
L("OXPHOS per animal:", {a: round(float(x), 3) for a, x in zip(an, ox)}, "group diff %.3f" % gdiff(ox))

# T1 tracking and T2 partial-out
t1, t2 = [], []
for target in ("OXPHOS", "OXPHOS_LE"):
    y = SC[target]
    for n, S in SC.items():
        if n.startswith("OXPHOS"):
            continue
        rho = spearman(y, S)
        rhoc = spearman(centred(y), centred(S))
        pp, nsplit = exact_perm_p(S, int(geno.sum()), np.array(mut))
        t1.append([target, n, "%.2f" % rho, "%.2f" % rhoc, "%.3f" % gdiff(S), "%.3f" % pp])
        if target != "OXPHOS":
            continue
        res, b = ols_resid(y, S)
        resW, bW = ols_resid(y[geno == 0], S[geno == 0])
        pred = bW[0] + bW[1] * S
        resWt = y - pred
        wtmean = y[geno == 0].mean()
        out_row = [n, "%.2f" % b[1]]
        for k in mut:
            un = y[k] - wtmean
            rd_ = res[k] - res[wt].mean()
            rdW = resWt[k] - resWt[wt].mean()
            surv = "n/a (no unadjusted rise)" if un <= 0 else ("survives" if rd_ > 0 and rd_ >= 0.25 * un else "absent")
            above = bool(res[k] > res[wt].max())
            out_row += ["%s:%.3f" % (an[k], un), "%.3f" % rd_, surv, "above_every_WT" if above else "not_above_every_WT", "%.3f" % rdW]
        t2.append(out_row)
tsv("tracking_adv608.tsv", ["target", "class_score", "spearman_pooled_n7", "spearman_genotype_centred_n7", "group_diff_of_class_score_P47T_minus_WT", "exact_perm_p_class_score"], t1)
t2h = ["class_score", "slope_oxphos_on_class_pooled"]
for k in mut:
    t2h += ["unadjusted_%s" % an[k], "residual_diff_%s" % an[k], "verdict_%s" % an[k], "vs_WT_max_%s" % an[k], "residual_diff_WT_only_fit_%s" % an[k]]
tsv("partial_out_adv608.tsv", t2h, t2)

# two-score model: neuron + oligodendrocyte per definition
two = []
for dn in list(DEFS)[:2]:
    n_, o_ = SC.get(dn + "|NEURON"), SC.get(dn + "|OLIGO")
    if n_ is None or o_ is None:
        continue
    X = np.column_stack([np.ones(7), n_, o_])
    b, *_ = np.linalg.lstsq(X, ox, rcond=None)
    res = ox - X @ b
    wtmean = ox[geno == 0].mean()
    two.append([dn] + ["%s:%.3f/%.3f" % (an[k], ox[k] - wtmean, res[k] - res[wt].mean()) for k in mut])
tsv("partial_out_two_scores_adv608.tsv", ["definition"] + ["%s_unadjusted/residual" % an[k] for k in mut], two)

# T3 class share of the leading edge
le_rows, cnt_rows, gene_rows = [], [], []
bg_cache = {}
for dn, d in DEFS.items():
    def argmax_of(g):
        s = shares(g, d)
        if s is None:
            return None
        return CLASSES[int(np.argmax(s[0]))], s[0]

    groups = {"LEADING_EDGE": [g for g in LE], "OXPHOS_NOT_LE": [g for g in OX if g not in set(LE) and g in by and cb["cpm_mean"][by[g]] >= 1]}
    bgenes = [g for g in P if g in by and cb["cpm_mean"][by[g]] >= 1 and g not in set(OX)]
    groups["BACKGROUND_expressed_non_OXPHOS"] = bgenes
    cnts, med = {}, {}
    for gn, gl in groups.items():
        c = collections.Counter()
        vecs = []
        for g in gl:
            a = argmax_of(g)
            if a is None:
                continue
            c[a[0]] += 1
            vecs.append(a[1])
        cnts[gn] = c
        med[gn] = np.median(np.array(vecs), axis=0) if vecs else np.full(4, np.nan)
    for gn in groups:
        n_ = sum(cnts[gn].values())
        cnt_rows.append([dn, gn, str(len(groups[gn])), str(n_)] + ["%d" % cnts[gn][c] for c in CLASSES] + ["%.3f" % (cnts[gn][c] / n_ if n_ else float("nan")) for c in CLASSES] + ["%.2f" % med[gn][k] for k in range(4)])
    n_le = sum(cnts["LEADING_EDGE"].values())
    for comp in ("OXPHOS_NOT_LE", "BACKGROUND_expressed_non_OXPHOS"):
        n_c = sum(cnts[comp].values())
        for cl in CLASSES:
            a, c_ = cnts["LEADING_EDGE"][cl], cnts[comp][cl]
            fr_le, fr_c = a / n_le, c_ / n_c
            pf = fisher_greater(a, n_le - a, c_, n_c - c_)
            le_rows.append([dn, comp, cl, "%d/%d" % (a, n_le), "%d/%d" % (c_, n_c), "%.3f" % fr_le, "%.3f" % fr_c, "%.2f" % (fr_le / fr_c if fr_c else float("nan")), "%.3g" % pf])
    for g in OX:
        a = argmax_of(g)
        gene_rows.append([dn, g, "LE" if g in set(LE) else "not_LE", "" if a is None else a[0]] + (["NA"] * 4 if a is None else ["%.2f" % x for x in a[1]]))
tsv("leading_edge_class_counts_adv608.tsv", ["definition", "group", "n_genes", "n_detected", "argmax_n_NEURON", "argmax_n_ASTRO", "argmax_n_OLIGO", "argmax_n_MICRO", "frac_NEURON", "frac_ASTRO", "frac_OLIGO", "frac_MICRO", "median_share_NEURON", "median_share_ASTRO", "median_share_OLIGO", "median_share_MICRO"], cnt_rows)
tsv("leading_edge_enrichment_adv608.tsv", ["definition", "comparator", "class", "LE_in_class", "comparator_in_class", "frac_LE", "frac_comparator", "ratio", "fisher_one_sided_p"], le_rows)
tsv("oxphos_gene_class_shares_adv608.tsv", ["definition", "gene", "leading_edge", "argmax_class", "share_NEURON", "share_ASTRO", "share_OLIGO", "share_MICRO"], gene_rows)

# T4 PDK / PDH per animal
pr = []
cen = cb["lc"] - cb["lc"].mean(1, keepdims=True)
for g in PDK:
    if g not in by:
        pr.append([g, "NOT_IN_TABLE"] + [""] * 10)
        continue
    i = by[g]
    v = cen[i]
    wsd = float(v[geno == 0].std(ddof=1))
    pr.append([g, "%.1f" % cb["cpm_mean"][i]] + ["%s:%.3f" % (a, x) for a, x in zip(an, v)] + ["%.3f" % gdiff(v)] + ["%s:%.3f" % (an[k], v[k] - v[geno == 0].mean()) for k in mut] + ["%.3f" % wsd])
tsv("pdk_per_animal_adv608.tsv", ["gene", "mean_cpm_7_libs"] + ["centred_log2cpm_lib%d" % (k + 1) for k in range(7)] + ["group_diff_P47T_minus_WT"] + ["mutant_minus_WT_mean_%d" % (k + 1) for k in range(3)] + ["WT_sd"], pr)

# T5 leave-one-out
loo, gl_rows = [], []
for k in range(len(an)):
    m = np.ones(len(an), bool)
    m[k] = False
    loo.append(["CB", "drop " + an[k] + ("(P47T)" if geno[k] else "(WT)"), "%.3f" % (ox[m & (geno == 1)].mean() - ox[m & (geno == 0)].mean())])
loo.insert(0, ["CB", "none", "%.3f" % gdiff(ox)])
tsv("loo_oxphos_score_adv608.tsv", ["region", "dropped", "OXPHOS_group_diff"], loo)
order = list(np.argsort(-ox))
L("CB OXPHOS order desc:", [an[k] for k in order], "top2 are M6,F8:", {an[order[0]], an[order[1]]} == {"M6", "F8"})
for drop in [()] + [(a,) for a in an]:
    d = cb if not drop else prep("CB", drop)
    g = g_full if not drop else gsea(d)
    r = g[HK]
    others = sorted(h.replace("HALLMARK_", "") for h, v in g.items() if v["nes"] > 0 and v["q"] < 0.05)
    gl_rows.append(["CB", "none" if not drop else "drop " + drop[0], "%d vs %d" % (int(d["geno"].sum()), int((1 - d["geno"]).sum())), "%.2f" % r["nes"], "%.4g" % r["q"], str(len(r["le"])), "CALL" if (r["nes"] > 0 and r["q"] < 0.05) else "no call", str(len(others))])
    L("GSEA CB", gl_rows[-1])

# random matched sets: library-wide shift control
rng = np.random.default_rng(20261209)
exprg = np.array(sorted(i for s, i in by.items() if cb["cpm_mean"][i] >= 1))
qb = np.digitize(cb["lc"][exprg].mean(1), np.quantile(cb["lc"][exprg].mean(1), [0.2, 0.4, 0.6, 0.8]))
pool = [exprg[qb == b] for b in range(5)]
posn = {g: k for k, g in enumerate(exprg)}
ii = [by[g] for g in used]
need = np.bincount([qb[posn[i]] for i in ii], minlength=5)
cen_all = cb["lc"] - cb["lc"].mean(1, keepdims=True)
m6, f8 = an.index("M6"), an.index("F8")
diffs, top2 = [], 0
for _ in range(1000):
    pick = np.concatenate([rng.choice(pool[b], size=need[b], replace=False) for b in range(5) if need[b]])
    s = cen_all[pick].mean(0)
    diffs.append(gdiff(s))
    top2 += set(np.argsort(-s)[:2]) == {m6, f8}
diffs = np.array(diffs)
rand_row = [["CB", "OXPHOS", str(len(ii)), "%.3f" % gdiff(ox), "%.3f" % diffs.mean(), "%.3f" % diffs.std(), "%.3f" % ((np.sum(diffs >= gdiff(ox)) + 1) / 1001), "%.3f" % (top2 / 1000), str({an[order[0]], an[order[1]]} == {"M6", "F8"})]]
tsv("random_sets_adv608.tsv", ["region", "set", "n_genes", "real_group_diff", "random_mean_diff", "random_sd_diff", "p_random_ge_real_one_sided", "random_fraction_M6_F8_top2", "real_M6_F8_top2"], rand_row)

# activity context
act = SC["RNA|ACTIVITY_IEG"]
L("ACTIVITY_IEG per animal", {a: round(float(x), 3) for a, x in zip(an, act)}, "rho with OXPHOS pooled %.2f centred %.2f" % (spearman(ox, act), spearman(centred(ox), centred(act))))

# ---------------- hippocampus (extra, no decision) ----------------
hp = prep("HPC")
han, hgeno = hp["animals"], hp["geno"]
hox, hused = score(hp, OX)
horder = list(np.argsort(-hox))
hrows = [["HPC", a, "P47T" if hgeno[k] else "WT", "%.4f" % hox[k], str(int(np.where(np.array(horder) == k)[0][0]) + 1)] for k, a in enumerate(han)]
tsv("hpc_oxphos_per_animal_adv608.tsv", ["region", "animal", "genotype", "OXPHOS_score", "rank_desc"], hrows)
hg = []
for drop in [(), ("M6",), ("F8",), ("M6", "F8")]:
    d = hp if not drop else prep("HPC", drop)
    g = gsea(d)
    r = g[HK]
    hg.append(["HPC", "none" if not drop else "drop " + "+".join(drop), "%d vs %d" % (int(d["geno"].sum()), int((1 - d["geno"]).sum())), "%.2f" % r["nes"], "%.4g" % r["q"], str(len(r["le"])), "CALL" if (r["nes"] > 0 and r["q"] < 0.05) else "no call", ""])
    L("GSEA HPC", hg[-1])
tsv("gsea_loo_adv608.tsv", ["region", "dropped", "n_P47T_vs_WT", "NES_OXPHOS", "BH_q", "leading_edge_size", "call", "n_hallmarks_called_positive_CB_only"], gl_rows + hg)
L("done")
