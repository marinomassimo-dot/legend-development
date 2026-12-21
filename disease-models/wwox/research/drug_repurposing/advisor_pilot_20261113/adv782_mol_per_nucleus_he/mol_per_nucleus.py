"""ADV-782 (HE): is the held MOL class mature per nucleus, or only by label? Plp1, Mbp, Mobp in KO MOL (94) vs control MOL (119).
Same two GSE158684 pools and the same assignment as ADV-780 (LEGEND A2 markers, >=500 UMI, normalised argmax with max >= .2); the script
asserts the class sizes. Read-only. Run: python3 -I mol_per_nucleus.py <input files dir> <output dir>

RULES FIXED BEFORE THE FIRST RUN
 genes (fixed by the question): Plp1, Mbp, Mobp. None is a classifier marker, so the MOL label does not use them (checked in code).
 added by me: Cnp (a fourth maturity gene, also outside the classifier); ambient controls = the same four genes in EXCITATORY nuclei of the
   same arm (an oligodendrocyte transcript seen in neurons is ambient RNA); converse immaturity markers Bcas1 and Enpp6 (NFOL classifier genes)
   and Mal, Mog (MFOL classifier genes) in MOL nuclei, descriptive only because they enter other classes' argmax.
 primary statistic: pooled CPM = 1e6 * sum UMI / sum depth over the MOL nuclei of an arm (robust to zeros), reported as log2 KO/control with a
   95% percentile bootstrap over nuclei (10,000 resamples within arm, seed 20261221). The bootstrap resamples NUCLEI of ONE pool per genotype, so it is
   a lower bound on uncertainty, not an animal-level interval.
 secondary: per-nucleus UMI and CPM, number and fraction of nuclei with zero UMI, median and IQR, probability of superiority P(KO>ctrl) with ties
   counted half (bootstrap CI), depth-stratified pooled ratio (strata = floor(log2(depth/500)), strata present in both arms, weights = smaller arm count).
 smallest effect of interest E = 1.5-fold (|log2| = 0.585).
 READING RULE: 'graded maturation defect favoured' if for at least 2 of the 3 genes the upper CI bound of the log2 ratio is < 0;
   'mature pool held (mature per cell) favoured' if for all 3 genes the whole CI lies inside +-0.585; otherwise 'neither', with the CI widths stated.
 Nothing here is a significance test across animals, and no flux, function or treatment is inferred."""
import gzip, json, sys
from pathlib import Path
import numpy as np

FILES, OUT = Path(sys.argv[1]), Path(sys.argv[2])
RNG = np.random.default_rng(20261221)
CLASS_MARKERS = ["Slc17a7 Camk2a Satb2", "Gad1 Gad2 Slc32a1", "Aqp4 Aldh1l1 Slc1a2", "Cx3cr1 P2ry12 Csf1r",
                 "Pdgfra Cspg4 Cspg5 Pcdh15", "Gpr17 Neu4 Bmp4 Vcan", "Tcf7l2 Itpr2 Enpp6 Bcas1 Tmem2 Fyn Casr",
                 "Mal Mog Opalin Serinc5 Mag", "Klk6 Apod Pmp22 Slc5a11 Ermn Hapln2"]
NAMES = ["exc", "inh", "astro", "microglia", "OPC", "COP", "NFOL", "MFOL", "MOL"]
GENES = ["Plp1", "Mbp", "Mobp"]; EXTRA = ["Cnp"]; CONVERSE = ["Bcas1", "Enpp6", "Mal", "Mog"]
assert not set(GENES + EXTRA) & set(" ".join(CLASS_MARKERS).split())

def load(arm):
    pre = FILES / f"geo/GSE158684/GSE158684_{arm}_filtered_"
    with gzip.open(str(pre) + "features.tsv.gz", "rt") as f:
        names = [r.split("\t")[1] for r in f]
    with gzip.open(str(pre) + "matrix.mtx.gz", "rt") as f:
        n = int(next(r for r in f if not r.startswith("%")).split()[1])
        m = np.fromstring(f.read(), dtype=np.int64, sep=" ").reshape(-1, 3)
    return names, m[:, 0] - 1, m[:, 1] - 1, m[:, 2], np.bincount(m[:, 1] - 1, weights=m[:, 2], minlength=n), n
ARMS = {a: load(a) for a in ("ctrl", "ko")}
def counts(arm, gene):
    names, gi, ci, v, lib, n = ARMS[arm]; c = np.zeros(n)
    for i in [k for k, g in enumerate(names) if g == gene]:
        s = gi == i; c += np.bincount(ci[s], weights=v[s], minlength=n)
    return c
SC = {}
for a in ARMS:
    lib = ARMS[a][4]
    SC[a] = np.column_stack([np.mean([np.log2(1 + counts(a, g) * 1e6 / np.maximum(lib, 1)) for g in grp.split()], 0) for grp in CLASS_MARKERS])
scale = np.percentile(np.concatenate([SC[a][ARMS[a][4] >= 500] for a in ARMS]), 99, axis=0)
def assign(a):
    norm = SC[a] / scale
    return np.where((ARMS[a][4] >= 500) & (norm.max(1) >= .2), norm.argmax(1), -1)
LAB = {a: assign(a) for a in ARMS}
SIZES = {a: {c: int((LAB[a] == i).sum()) for i, c in enumerate(NAMES)} for a in ARMS}
assert SIZES["ctrl"]["MOL"] == 119 and SIZES["ko"]["MOL"] == 94 and SIZES["ctrl"]["exc"] == 1596 and SIZES["ko"]["exc"] == 1262, SIZES

def pooled_log2(c_ko, d_ko, c_ct, d_ct):
    return np.log2((c_ko.sum() / d_ko.sum()) / (c_ct.sum() / d_ct.sum()))
def boot(ck, dk, cc, dc, stat, B=10000):
    out = np.empty(B)
    for b in range(B):
        i = RNG.integers(0, len(ck), len(ck)); j = RNG.integers(0, len(cc), len(cc))
        out[b] = stat(ck[i], dk[i], cc[j], dc[j])
    return out
def psup(ck, dk, cc, dc):
    x, y = 1e6 * ck / dk, 1e6 * cc / dc
    gt = (x[:, None] > y[None, :]).mean(); eq = (x[:, None] == y[None, :]).mean()
    return gt + .5 * eq
def q(x): return [float(np.percentile(x, 2.5)), float(np.percentile(x, 97.5))]
def summ(c, d):
    cpm = 1e6 * c / d
    return {"n": int(len(c)), "UMI_total": int(c.sum()), "nuclei_zero_UMI": int((c == 0).sum()), "fraction_nonzero": round(float((c > 0).mean()), 4),
            "UMI_median": float(np.median(c)), "UMI_IQR": [float(np.percentile(c, 25)), float(np.percentile(c, 75))], "UMI_max": int(c.max()),
            "CPM_median": round(float(np.median(cpm)), 1), "CPM_IQR": [round(float(np.percentile(cpm, 25)), 1), round(float(np.percentile(cpm, 75)), 1)],
            "pooled_CPM": round(float(1e6 * c.sum() / d.sum()), 1)}
def strat(ck, dk, cc, dc):
    sk, sc = np.floor(np.log2(dk / 500)).astype(int), np.floor(np.log2(dc / 500)).astype(int)
    common = sorted(set(sk) & set(sc)); w = [min((sk == s).sum(), (sc == s).sum()) for s in common]
    pk = np.average([ck[sk == s].sum() / dk[sk == s].sum() for s in common], weights=w)
    pc = np.average([cc[sc == s].sum() / dc[sc == s].sum() for s in common], weights=w)
    return float(np.log2(pk / pc)), {int(s): [int((sk == s).sum()), int((sc == s).sum())] for s in common}

res = {"class_sizes": SIZES}
mol = {a: LAB[a] == NAMES.index("MOL") for a in ARMS}; exc = {a: LAB[a] == NAMES.index("exc") for a in ARMS}
dep = {a: ARMS[a][4][mol[a]] for a in ARMS}
res["MOL_depth"] = {a: {"median": float(np.median(dep[a])), "IQR": [float(np.percentile(dep[a], 25)), float(np.percentile(dep[a], 75))], "min": int(dep[a].min()), "max": int(dep[a].max())} for a in ARMS}
res["genes"] = {}
for g in GENES + EXTRA + CONVERSE:
    ck, cc = counts("ko", g)[mol["ko"]], counts("ctrl", g)[mol["ctrl"]]; dk, dc = dep["ko"], dep["ctrl"]
    entry = {"ko": summ(ck, dk), "ctrl": summ(cc, dc)}
    pl = pooled_log2(ck, dk, cc, dc); b = boot(ck, dk, cc, dc, pooled_log2)
    entry["pooled_log2_KO_over_ctrl"] = {"point": round(pl, 3), "CI95": [round(x, 3) for x in q(b)]}
    ps = psup(ck, dk, cc, dc); bp = boot(ck, dk, cc, dc, psup, 2000)
    entry["P_KO_greater_than_ctrl"] = {"point": round(float(ps), 3), "CI95": [round(x, 3) for x in q(bp)]}
    s, strata = strat(ck, dk, cc, dc); entry["depth_stratified_log2"] = {"point": round(s, 3), "strata_nuclei_ko_ctrl": strata}
    # ambient reference: same gene in excitatory nuclei of the same arm
    ek, ec = counts("ko", g)[exc["ko"]], counts("ctrl", g)[exc["ctrl"]]; edk, edc = ARMS["ko"][4][exc["ko"]], ARMS["ctrl"][4][exc["ctrl"]]
    entry["ambient_in_excitatory_nuclei"] = {"ko_CPM": round(float(1e6 * ek.sum() / edk.sum()), 1), "ctrl_CPM": round(float(1e6 * ec.sum() / edc.sum()), 1),
        "log2_KO_over_ctrl": round(float(pooled_log2(ek, edk, ec, edc)), 3)}
    entry["MOL_over_ambient_log2_ratio_of_ratios"] = round(float(pl - pooled_log2(ek, edk, ec, edc)), 3)
    res["genes"][g] = entry
E = np.log2(1.5)
cis = {g: res["genes"][g]["pooled_log2_KO_over_ctrl"]["CI95"] for g in GENES}
low = sum(c[1] < 0 for c in cis.values()); inside = all(c[0] > -E and c[1] < E for c in cis.values())
res["reading"] = {"genes_with_CI_upper_below_zero": low, "all_CI_inside_pm_log2_1.5": bool(inside),
                  "verdict": "graded maturation defect favoured" if low >= 2 else ("mature pool held favoured" if inside else "neither"),
                  "CI_widths": {g: round(c[1] - c[0], 3) for g, c in cis.items()}}
(OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps(res["reading"]))
