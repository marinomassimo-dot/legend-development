"""ADV-609: forebrain arm of question A (stage sets per animal, HPC CTX PFC of GSE215425). Implements
PREREG_ADV609_SCI_20261209.md sections 1 to 3 on held data. Stdlib + numpy.

Usage: python3 -I forebrain_stage_adv609.py <GSE215425_processed_data.csv.gz> <mh_msigdb_2023.2.Mm.gmt>
           <p47t_reanalysis_it12.py> <marker_sets_adv608.tsv> <outdir>

tmm_factors / logcpm are exec'd verbatim from lines 42 to 125 of IT12's p47t_reanalysis_it12.py (as ADV-608).
Duplicate gene symbols are summed (the convention of ADV-303); the ADV-303 statistic (median per-gene group log2FC,
gene kept if CPM >= 1 in >= 3 libraries, no TMM recomputation on removal) is reproduced as a check.
"""
import sys

if len(sys.argv) != 6:
    print(__doc__)
    raise SystemExit(0)
import csv
import gzip
import itertools
import os

import numpy as np

counts_p, gmt_p, it12_p, markers_p, out = sys.argv[1:6]
os.makedirs(out, exist_ok=True)
src = open(it12_p).read().split("\n")
assert src[41].startswith("# ---------- statistics helpers"), src[41]
assert src[124].lstrip().startswith("return np.log2"), src[124]
exec("\n".join(src[41:125]))  # tmm_factors, logcpm (+ helpers)

LOG = open(os.path.join(out, "run_log_adv609.txt"), "w")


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


def rank(v):
    v = np.asarray(v, float)
    o = np.argsort(v, kind="mergesort")
    r = np.empty(len(v))
    r[o] = np.arange(len(v), dtype=float)
    for u in np.unique(v):
        m = v == u
        if m.sum() > 1:
            r[m] = r[m].mean()
    return r


def rho(a, b):
    ra, rb = rank(a), rank(b)
    if ra.std() == 0 or rb.std() == 0:
        return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


def centred(x, geno):
    x = np.asarray(x, float).copy()
    for g in (0, 1):
        x[geno == g] -= x[geno == g].mean()
    return x


with gzip.open(counts_p, "rt") as fh:
    rd = csv.reader(fh, delimiter="\t")
    head = next(rd)
    rows = list(rd)
cols = head[2:]
hallmark = {}
for line in open(gmt_p):
    p = line.rstrip("\n").split("\t")
    hallmark[p[0]] = [g for g in p[2:] if g]
STAGE = {
    "OPC": ["Pdgfra", "Cspg4", "Ptprz1", "Cspg5", "Vcan"],
    "COMMITTED": ["Gpr17", "Neu4", "Bcas1", "Enpp6", "Itpr2", "Tcf7l2", "Tmem2"],
    "MATURE": ["Mbp", "Plp1", "Mobp", "Mog", "Mag", "Mal", "Opalin", "Aspa", "Ermn", "Klk6", "Cnp"],
}
STAGE_GENES = {g for v in STAGE.values() for g in v}
SETS = dict(STAGE)
SETS["OXPHOS"] = hallmark["HALLMARK_OXIDATIVE_PHOSPHORYLATION"]
SETS["ACTIVITY"] = ["Fos", "Fosb", "Junb", "Jun", "Egr1", "Egr2", "Egr4", "Arc", "Npas4", "Nr4a1", "Nptx2", "Bdnf", "Dusp1"]
SETS["ACT_NPTX2_BDNF"] = ["Nptx2", "Bdnf"]
CLASSES = ["NEURON", "ASTRO", "OLIGO", "MICRO"]
MARK = {}
with open(markers_p) as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        d = r["definition"]
        if d.startswith("acute-P8"):
            d = "acute-P8"
        MARK.setdefault((d, r["class"]), []).append(r["gene"])
DEFS = ["M-cult", "M-CGN", "acute-P8"]
OXG = set(SETS["OXPHOS"])

# ADV-303 reproduction targets
T303 = {"HPC": -0.194, "CTX": -0.460, "PFC": -0.621}
FULL = {}  # (reg, set) -> adv303 median lfc, full data
RES_REM, RES_SCORE, RES_ACT, RES_AXIS, RES_PO, RES_RND, RES_CLS = [], [], [], [], [], [], []

for reg in ("HPC", "CTX", "PFC"):
    idx = [j for j, c in enumerate(cols) if c.startswith(reg + "_")]
    animals = [cols[j].split("_", 2)[2] for j in idx]
    geno = np.array([1 if "P47T" in cols[j] else 0 for j in idx])
    sym = {}
    for r in rows:
        v = np.array([float(r[2 + j]) for j in idx])
        sym[r[1]] = sym.get(r[1], 0) + v
    genes = list(sym)
    C = np.array([sym[g] for g in genes])
    f, ref = tmm_factors(C[C.sum(1) > 0])
    lib_eff = C.sum(0) * f
    lc = logcpm(C, lib_eff)
    cpm = C / lib_eff * 1e6
    cpm_mean = cpm.mean(1)
    cen = lc - lc.mean(1, keepdims=True)
    gi = {g: i for i, g in enumerate(genes)}
    keep3 = (cpm >= 1).sum(1) >= 3
    L(reg, "animals", animals, "genotype", geno.tolist(), "genes", len(genes))
    mut = [k for k in range(len(animals)) if geno[k] == 1]
    wt = [k for k in range(len(animals)) if geno[k] == 0]
    ix = {a: k for k, a in enumerate(animals)}
    m6, f8 = ix["M6"], ix["F8"]

    def expressed(gl):
        return [gi[g] for g in gl if g in gi and cpm_mean[gi[g]] >= 1]

    def pscore(gl):
        ii = expressed(gl)
        return cen[ii].mean(0), len(ii)

    def lfc(wsel, msel):
        return lc[:, msel].mean(1) - lc[:, wsel].mean(1)

    def adv303(gl, wsel, msel):
        ii = [gi[g] for g in gl if g in gi and keep3[gi[g]]]
        return float(np.median(lfc(wsel, msel)[ii])), len(ii)

    def gdiff(sc, sel):
        m = [k for k in sel if geno[k] == 1]
        w = [k for k in sel if geno[k] == 0]
        return float(sc[m].mean() - sc[w].mean())

    def perm_p(sc, sel):
        m = [k for k in sel if geno[k] == 1]
        obs = gdiff(sc, sel)
        cnt = tot = 0
        for comb in itertools.combinations(sel, len(m)):
            w = [k for k in sel if k not in comb]
            d = float(sc[list(comb)].mean() - sc[w].mean())
            tot += 1
            cnt += abs(d) >= abs(obs) - 1e-12
        return cnt / tot

    # protein class scores
    allsets = dict(SETS)
    for d in DEFS:
        for c in CLASSES:
            gl = [g for g in MARK.get((d, c), []) if g not in STAGE_GENES and g not in OXG]
            allsets["%s|%s" % (d, c)] = gl
    scores, nn = {}, {}
    for name, gl in allsets.items():
        scores[name], nn[name] = pscore(gl)
    for d in DEFS:
        for c in CLASSES:
            k = "%s|%s" % (d, c)
            RES_CLS.append([reg, d, c, str(len(MARK.get((d, c), []))), str(len(allsets[k])), str(nn[k]), "thin" if nn[k] < 15 else "ok"])
        scores[d + "|GLIA3"] = (scores[d + "|ASTRO"] + scores[d + "|OLIGO"] + scores[d + "|MICRO"]) / 3
        scores[d + "|GLIA2"] = (scores[d + "|ASTRO"] + scores[d + "|MICRO"]) / 2
        nn[d + "|GLIA3"] = nn[d + "|GLIA2"] = 0
    for name, sc in scores.items():
        for k, a in enumerate(animals):
            RES_SCORE.append([reg, name, a, "P47T" if geno[k] else "WT", "%.4f" % sc[k], str(nn[name])])

    # removals
    full_sel = list(range(len(animals)))
    conds = {"full": full_sel, "minus_M6": [k for k in full_sel if k != m6], "minus_F8": [k for k in full_sel if k != f8],
             "minus_M6_F8": [k for k in full_sel if k not in (m6, f8)]}
    L(reg, "mutants left after M6+F8 removal:", [animals[k] for k in conds["minus_M6_F8"] if geno[k] == 1])
    for name in list(SETS) + [d + "|" + c for d in DEFS[:2] for c in CLASSES + ["GLIA3", "GLIA2"]]:
        sc = scores[name]
        for cn, sel in conds.items():
            gd = gdiff(sc, sel)
            pp = perm_p(sc, sel)
            if name in SETS:
                wsel = [k for k in sel if geno[k] == 0]
                msel = [k for k in sel if geno[k] == 1]
                med, ng = adv303(SETS[name], wsel, msel)
                if cn == "full":
                    FULL[(reg, name)] = med
                ratio = med / FULL[(reg, name)] if FULL[(reg, name)] != 0 else float("nan")
                RES_REM.append([reg, name, cn, str(len([k for k in sel if geno[k]])), str(len([k for k in sel if not geno[k]])), "%.3f" % gd, "%.4f" % pp, "%.3f" % med, "%.2f" % ratio, str(ng)])
            else:
                RES_REM.append([reg, name, cn, str(len([k for k in sel if geno[k]])), str(len([k for k in sel if not geno[k]])), "%.3f" % gd, "%.4f" % pp, "", "", str(nn[name])])
    L(reg, "MATURE adv303 full %.3f (ADV-303 target %.3f)" % (FULL[(reg, "MATURE")], T303[reg]))
    assert abs(FULL[(reg, "MATURE")] - T303[reg]) < 0.0015, "ADV-303 reproduction failed"

    # per-animal rank of mutants and count below WT mean
    for name in ("MATURE", "COMMITTED", "OPC", "OXPHOS"):
        sc = scores[name]
        wm = sc[wt].mean()
        order = [animals[k] for k in np.argsort(sc)]
        below = int(sum(sc[k] < wm for k in mut))
        L(reg, name, "ascending order", order, "mutants below WT mean:", below, "of", len(mut), "group diff %.3f" % gdiff(sc, full_sel))

    # activity correlation among mutants
    for an_ in ("ACTIVITY", "ACT_NPTX2_BDNF"):
        for tgt in ("MATURE", "COMMITTED", "OPC", "OXPHOS"):
            RES_ACT.append([reg, tgt, an_, "%.2f" % rho(scores[tgt][mut], scores[an_][mut]), "%.2f" % rho(scores[tgt][wt], scores[an_][wt]), "%.2f" % rho(scores[tgt], scores[an_])])
    for a_ in ("ACTIVITY",):
        L(reg, "activity per animal", {animals[k]: round(float(scores[a_][k]), 3) for k in range(len(animals))}, "group diff %.3f" % gdiff(scores[a_], full_sel))

    # axis tracking and partial-out
    for d in DEFS:
        for gv in ("GLIA3", "GLIA2", "NEURON", "ASTRO", "OLIGO", "MICRO"):
            S = scores["%s|%s" % (d, gv)]
            for tgt in ("MATURE", "COMMITTED", "OPC", "OXPHOS"):
                y = scores[tgt]
                X = np.column_stack([np.ones(len(y)), S])
                b, *_ = np.linalg.lstsq(X, y, rcond=None)
                res = y - X @ b
                un = y[mut] - y[wt].mean()
                rd_ = res[mut] - res[wt].mean()
                surv = ["S" if (np.sign(rd_[i]) == np.sign(un[i]) and abs(rd_[i]) >= 0.25 * abs(un[i])) else "A" for i in range(len(mut))]
                RES_AXIS.append([reg, d, gv, tgt, "%.2f" % rho(y, S), "%.2f" % rho(centred(y, geno), centred(S, geno)), "%.3f" % gdiff(y, full_sel), "%.3f" % gdiff(S, full_sel)])
                RES_PO.append([reg, d, gv, tgt, "|".join(animals[k] for k in mut), "|".join("%.3f" % u for u in un), "|".join("%.3f" % r for r in rd_), "|".join(surv), str(surv.count("A"))])
        if d != "acute-P8":
            gg = np.array([[scores["%s|%s" % (d, c)][k] for k in range(len(animals))] for c in ("ASTRO", "OLIGO", "MICRO")])
            L(reg, d, "glial class collinearity rho (A-O, A-M, O-M):", "%.2f %.2f %.2f" % (rho(gg[0], gg[1]), rho(gg[0], gg[2]), rho(gg[1], gg[2])))

    # matched random sets
    rng = np.random.default_rng(20261209)
    exp = np.array(sorted(i for i in range(len(genes)) if cpm_mean[i] >= 1))
    q = np.quantile(lc[exp].mean(1), [0.2, 0.4, 0.6, 0.8])
    qb = np.digitize(lc[exp].mean(1), q)
    posn = {g: k for k, g in enumerate(exp)}
    pool = [exp[qb == b] for b in range(5)]
    Lg = lfc(wt, mut)
    for name in ("MATURE", "OXPHOS", "COMMITTED", "OPC"):
        ii = expressed(SETS[name])
        need = np.bincount([qb[posn[i]] for i in ii], minlength=5)
        sc = scores[name]
        real_d = gdiff(sc, full_sel)
        real_med = float(np.median(Lg[[gi[g] for g in SETS[name] if g in gi and keep3[gi[g]]]]))
        sgn = 1 if real_d >= 0 else -1
        dd, mm, ext = [], [], 0
        for _ in range(1000):
            pick = np.concatenate([rng.choice(pool[b], size=need[b], replace=False) for b in range(5) if need[b]])
            s = cen[pick].mean(0)
            dd.append(gdiff(s, full_sel))
            mm.append(float(np.median(Lg[pick])))
            ext += set(np.argsort(sgn * -s)[:2]) == {m6, f8}
        dd, mm = np.array(dd), np.array(mm)
        tail_d = (np.sum(sgn * dd >= sgn * real_d) + 1) / 1001
        tail_m = (np.sum(sgn * mm >= sgn * real_med) + 1) / 1001
        real_ext = set(np.argsort(sgn * -sc)[:2]) == {m6, f8}
        lo, hi = np.percentile(dd, [2.5, 97.5])
        RES_RND.append([reg, name, str(len(ii)), "%.3f" % real_d, "%.3f" % dd.mean(), "%.3f" % dd.std(), "%.3f" % lo, "%.3f" % hi, "%.3f" % tail_d, "%.3f" % real_med, "%.3f" % mm.mean(), "%.3f" % tail_m, "%.3f" % (ext / 1000), str(real_ext)])
        L(reg, name, "random: real diff %.3f, random mean %.3f sd %.3f, 95%% [%.3f, %.3f], tail %.3f; median-lfc real %.3f random mean %.3f tail %.3f; M6,F8 the two most extreme: real %s random %.3f" % (real_d, dd.mean(), dd.std(), lo, hi, tail_d, real_med, mm.mean(), tail_m, real_ext, ext / 1000))

tsv("per_animal_scores_adv609.tsv", ["region", "set", "animal", "genotype", "score_centred_log2cpm", "n_genes"], RES_SCORE)
tsv("removal_adv609.tsv", ["region", "set", "condition", "n_mutants", "n_wt", "group_diff_score", "perm_p_exact", "adv303_median_lfc", "ratio_to_full", "n_genes"], RES_REM)
tsv("activity_corr_adv609.tsv", ["region", "target", "activity_score", "rho_among_5_mutants", "rho_among_5_wt", "rho_all_10"], RES_ACT)
tsv("axis_tracking_adv609.tsv", ["region", "definition", "class_or_composite", "target", "rho_pooled", "rho_centred", "target_group_diff", "class_group_diff"], RES_AXIS)
tsv("partial_out_adv609.tsv", ["region", "definition", "class_or_composite", "target", "mutants", "unadjusted_diff", "residual_diff", "survives_S_absent_A", "n_absent"], RES_PO)
tsv("random_sets_adv609.tsv", ["region", "set", "n_genes", "real_group_diff", "random_mean", "random_sd", "random_p2.5", "random_p97.5", "tail_fraction_group_diff", "real_adv303_median", "random_mean_median", "tail_fraction_median", "random_fraction_M6_F8_most_extreme", "real_M6_F8_most_extreme"], RES_RND)
tsv("class_sizes_adv609.tsv", ["region", "definition", "class", "n_frozen_list", "n_after_stage_oxphos_removal", "n_expressed_in_region", "status"], RES_CLS)
L("done")
