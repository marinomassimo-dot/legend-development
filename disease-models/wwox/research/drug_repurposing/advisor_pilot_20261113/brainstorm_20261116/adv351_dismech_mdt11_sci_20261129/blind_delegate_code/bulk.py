"""Bulk analyses Q1, Q2, Q6 (bulk part), Q7. Run with python3 -I."""
import gzip, itertools, json, re, sys
import numpy as np

GEO = "/home/desktop/.claude/jobs/b9ec2871/tmp/geo"
OUT = "/home/desktop/.claude/jobs/b9ec2871/tmp/blind"
FASTA = "/home/desktop/legend-development/files/reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz"

STEROL = ("Hmgcr Hmgcs1 Mvd Mvk Pmvk Idi1 Fdft1 Sqle Lss Cyp51 Tm7sf2 Msmo1 Nsdhl "
          "Hsd17b7 Ebp Sc5d Dhcr7 Dhcr24 Acat2").split()
HSTEROL = ["CYP51A1" if g == "Cyp51" else g.upper() for g in STEROL]
Q6 = "Nrg1 Nrg3 Nfasc Ncam1 Bdnf Lingo1 Apoe Abca1 Ldlr Srebf2".split()


def rankdata(a):
    a = np.asarray(a, float)
    order = np.argsort(a, kind="mergesort")
    s = a[order]
    n = len(a)
    start = np.r_[True, s[1:] != s[:-1]]
    idx = np.flatnonzero(start)
    cnt = np.diff(np.r_[idx, n])
    avg = idx + (cnt + 1) / 2.0
    r = np.empty(n)
    r[order] = np.repeat(avg, cnt)
    return r


def rb_set(values, mask):
    """rank-biserial of values[mask] against values[~mask]; negative = set lower."""
    r = rankdata(values)
    n1 = mask.sum(); n2 = len(values) - n1
    U = r[mask].sum() - n1 * (n1 + 1) / 2
    return 2 * U / (n1 * n2) - 1


def pearson(a, b):
    return float(np.corrcoef(a, b)[0, 1])


# ---------------- loading ----------------
def tx2gene():
    m, missing_symbol = {}, 0
    with gzip.open(FASTA, "rt") as fh:
        for line in fh:
            if line.startswith(">"):
                tid = line[1:].split()[0]
                gs = re.search(r" gene_symbol:(\S+)", line)
                gid = re.search(r" gene:(\S+)", line).group(1)
                if not gs:
                    missing_symbol += 1
                m[tid] = gs.group(1) if gs else gid.split(".")[0]
    return m


def load_tpm(path, mp):
    with gzip.open(path, "rt") as fh:
        hdr = fh.readline().rstrip("\n").split("\t")
        samples = hdr[3:]
        genes, rows, unmapped, total = {}, [], 0, 0
        unm_tpm = np.zeros(len(samples))
        for line in fh:
            p = line.rstrip("\n").split("\t")
            total += 1
            vals = np.array(p[3:], float)
            g = mp.get(p[0])
            if g is None:
                unmapped += 1; unm_tpm += vals
                continue
            i = genes.get(g)
            if i is None:
                genes[g] = len(rows); rows.append(vals)
            else:
                rows[i] = rows[i] + vals
    X = np.vstack(rows)
    info = dict(transcripts=total, unmapped=unmapped, unmapped_tpm=unm_tpm.round(1).tolist(),
                genes=len(genes), colsum=X.sum(0).round(0).tolist())
    return np.array(list(genes)), samples, X, info


def load_counts(path):
    with gzip.open(path, "rt") as fh:
        samples = fh.readline().rstrip("\n").split("\t")[1:]
        genes, rows, dup = {}, [], 0
        for line in fh:
            p = line.rstrip("\n").split("\t")
            vals = np.array(p[1:], float)
            g = p[0]
            if g in genes:
                rows[genes[g]] = rows[genes[g]] + vals; dup += 1
            else:
                genes[g] = len(rows); rows.append(vals)
    C = np.vstack(rows)
    lib = C.sum(0)
    return np.array(list(genes)), samples, C / lib * 1e6, dict(genes=len(genes), dup=dup, lib=lib.round(0).tolist())


mp = tx2gene()
cg, cs, cX, ci = load_tpm(f"{GEO}/GSE158682/GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz", mp)
hg, hs, hX, hi = load_tpm(f"{GEO}/GSE158681/GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz", mp)
og, os_, oX, oi = load_counts(f"{GEO}/GSE156243/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz")
print("cortex", cs, ci)
print("hippo", hs, hi)
print("organoid", os_, oi)


def sub(genes, samples, X, ctrl, ko, sterol):
    ci_ = [samples.index(s) for s in ctrl]; ki = [samples.index(s) for s in ko]
    M = X[:, ci_ + ki]
    return dict(genes=genes, X=M, nctrl=len(ci_), nko=len(ki), names=ctrl + ko, sterol=sterol)


contrasts = {
    "cortex_S": sub(cg, cs, cX, [f"CRTX_S_Ctrl_{i}" for i in range(1, 5)], [f"CRTX_S_KO_{i}" for i in range(1, 4)], STEROL),
    "hippo_S": sub(hg, hs, hX, ["S_Ctrl_1", "S_Ctrl_2"], ["S_KO_1", "S_KO_2", "S_KO_3"], STEROL),
    "hippo_N": sub(hg, hs, hX, ["N_Ctrl_1", "N_Ctrl_2"], ["N_KO_1", "N_KO_2"], STEROL),
    "hippo_null": sub(hg, hs, hX, ["WT_1", "WT_2", "WT_3"], ["KO_1", "KO_2"], STEROL),
    "organoid": sub(og, os_, oX, ["cwt1", "cwt2"], ["cko1", "cko2", "cko3", "cko4"], HSTEROL),
}


def prepare(c, thr=1.0):
    keep = c["X"].mean(1) >= thr
    c["g"] = c["genes"][keep]
    c["L"] = np.log2(c["X"][keep] + 1)
    c["meanlin"] = c["X"][keep].mean(1)
    c["smask"] = np.isin(c["g"], c["sterol"])


def diff_for(L, kocols):
    n = L.shape[1]
    ko = list(kocols); ct = [i for i in range(n) if i not in ko]
    return L[:, ko].mean(1) - L[:, ct].mean(1)


def stats(d, m):
    return dict(n=int(m.sum()), down=int((d[m] < 0).sum()), median=float(np.median(d[m])),
                mean=float(d[m].mean()), rb=float(rb_set(d, m)), bg_median=float(np.median(d[~m])),
                bg_frac_down=float((d[~m] < 0).mean()), ngenes=int(len(d)))


res = {}
for thr in (1.0,):
    for name, c in contrasts.items():
        prepare(c, thr)
        n = c["nctrl"] + c["nko"]
        obs_cols = tuple(range(c["nctrl"], n))
        d = diff_for(c["L"], obs_cols)
        c["d"] = d
        st = stats(d, c["smask"])
        perms = []
        for combo in itertools.combinations(range(n), c["nko"]):
            dd = diff_for(c["L"], combo)
            perms.append((combo, rb_set(dd, c["smask"]), np.median(dd[c["smask"]]),
                          np.median(dd[c["smask"]]) - np.median(dd[~c["smask"]]), int((dd[c["smask"]] < 0).sum())))
        eps = 1e-12
        rbs = np.array([p[1] for p in perms]); meds = np.array([p[2] for p in perms])
        rel = np.array([p[3] for p in perms]); nd = np.array([p[4] for p in perms])
        io = [p[0] for p in perms].index(obs_cols)
        st["n_assign"] = len(perms)
        st["rank_rb_low"] = int((rbs <= rbs[io] + eps).sum())
        st["rank_median_low"] = int((meds <= meds[io] + eps).sum())
        st["rank_relmedian_low"] = int((rel <= rel[io] + eps).sum())
        st["rank_ndown_high"] = int((nd >= nd[io]).sum())
        st["rank_abs_rb"] = int((np.abs(rbs) >= abs(rbs[io]) - eps).sum())
        st["rank_abs_median"] = int((np.abs(meds) >= abs(meds[io]) - eps).sum())
        st["perm_rb_range"] = [float(rbs.min()), float(rbs.max())]
        st["perm_med_range"] = [float(meds.min()), float(meds.max())]
        st["missing_sterol"] = [g for g in c["sterol"] if g not in set(c["g"])]
        st["per_gene"] = {g: round(float(d[c["g"] == g][0]), 3) for g in c["sterol"] if g in set(c["g"])}
        res[name] = st
        print("\nQ1", name, json.dumps({k: v for k, v in st.items()}, default=float))

# threshold sensitivity
print("\nSensitivity of Q1 to filter threshold")
for name, c in contrasts.items():
    for thr in (0.0, 0.5, 2.0, 5.0):
        keep = c["X"].mean(1) >= thr if thr > 0 else c["X"].sum(1) > 0
        L = np.log2(c["X"][keep] + 1); g = c["genes"][keep]; m = np.isin(g, c["sterol"])
        d = diff_for(L, range(c["nctrl"], c["nctrl"] + c["nko"]))
        print(name, thr, int(m.sum()), int((d[m] < 0).sum()), round(float(np.median(d[m])), 3), round(float(rb_set(d, m)), 3), int(keep.sum()))

# ---------------- Q2 ----------------
print("\nQ2")
cx, org = contrasts["cortex_S"], contrasts["organoid"]
def human(g):
    return "CYP51A1" if g == "Cyp51" else g.upper()
hmap = {}
collide = 0
for i, g in enumerate(cx["g"]):
    h = human(g)
    if h in hmap:
        collide += 1
    else:
        hmap[h] = i
omap = {g: i for i, g in enumerate(org["g"])}
shared = [h for h in hmap if h in omap]
ci_ = np.array([hmap[h] for h in shared]); oi_ = np.array([omap[h] for h in shared])
sm = np.isin(shared, HSTEROL)
dc = cx["d"][ci_]; do = org["d"][oi_]
both = (dc < 0) & (do < 0)
print("shared genes", len(shared), "collisions", collide, "sterol shared", int(sm.sum()))
print("all shared: frac down in cortex %.4f organoid %.4f both %.4f" % ((dc < 0).mean(), (do < 0).mean(), both.mean()))
print("non-sterol frac both %.4f" % both[~sm].mean())
print("sterol: down both", int(both[sm].sum()), "of", int(sm.sum()), "down cortex", int((dc[sm] < 0).sum()), "down org", int((do[sm] < 0).sum()))
print("sterol not down in both:", [(g, round(float(a), 3), round(float(b), 3)) for g, a, b, s, bt in zip(shared, dc, do, sm, both) if s and not bt])
rng = np.random.default_rng(20261129)

def matched_p(keys, nbins, draws=200000):
    """keys: list of arrays used to define strata (quantile bins)."""
    code = np.zeros(len(shared), int)
    for k in keys:
        q = np.quantile(k, np.linspace(0, 1, nbins + 1)[1:-1])
        code = code * nbins + np.searchsorted(q, k, side="right")
    counts = np.zeros(draws, int)
    sidx = np.flatnonzero(sm)
    for c_ in np.unique(code[sidx]):
        need = int((code[sidx] == c_).sum())
        pool = np.flatnonzero((code == c_) & ~sm)
        b = both[pool].astype(int)
        # number of 'down in both' among `need` draws without replacement = hypergeometric
        counts += rng.hypergeometric(b.sum(), len(b) - b.sum(), need, size=draws)
    obs = both[sm].sum()
    return float(counts.mean()), float((1 + (counts >= obs).sum()) / (draws + 1))

mc = np.log2(cx["meanlin"][ci_] + 1); mo = np.log2(org["meanlin"][oi_] + 1)
for nb in (5, 10, 20):
    e, p = matched_p([mc, mo], nb)
    print(f"expression-matched (2D {nb}x{nb} bins): expected {e:.2f} p {p:.5g}")
for nb in (5, 10):
    e, p = matched_p([np.abs(dc), np.abs(do)], nb)
    print(f"|change|-magnitude-matched (2D {nb}x{nb} bins): expected {e:.2f} p {p:.5g}")
for nb in (4, 5):
    e, p = matched_p([mc, mo, np.abs(dc), np.abs(do)], nb)
    print(f"expression+magnitude matched (4D {nb}): expected {e:.2f} p {p:.5g}")

# joint permutation
Lc = cx["L"][ci_]; Lo = org["L"][oi_]
nc = cx["nctrl"] + cx["nko"]; no = org["nctrl"] + org["nko"]
cc = list(itertools.combinations(range(nc), cx["nko"])); co = list(itertools.combinations(range(no), org["nko"]))
Dc = [diff_for(Lc, a) for a in cc]; Do = [diff_for(Lo, a) for a in co]
RBc = [rb_set(d, sm) for d in Dc]; RBo = [rb_set(d, sm) for d in Do]
T = {"excess_fraction_down_both": [], "n_sterol_down_both": [], "mean_rankbiserial": [], "max_rankbiserial(weaker arm)": []}
for i, a in enumerate(Dc):
    for j, b in enumerate(Do):
        bt = (a < 0) & (b < 0)
        T["excess_fraction_down_both"].append(bt[sm].mean() - bt[~sm].mean())
        T["n_sterol_down_both"].append(bt[sm].sum())
        T["mean_rankbiserial"].append((RBc[i] + RBo[j]) / 2)
        T["max_rankbiserial(weaker arm)"].append(max(RBc[i], RBo[j]))
io = cc.index(tuple(range(cx["nctrl"], nc))) * len(co) + co.index(tuple(range(org["nctrl"], no)))
for k, v in T.items():
    v = np.array(v, float)
    high = k in ("excess_fraction_down_both", "n_sterol_down_both")
    r = int((v >= v[io] - 1e-12).sum()) if high else int((v <= v[io] + 1e-12).sum())
    print(f"joint {k}: observed {v[io]:.4f} rank {r}/{len(v)} (p={r/len(v):.4f}) range [{v.min():.3f},{v.max():.3f}]")

# ---------------- Q5/Q6 bulk ----------------
print("\nQ5/Q6 bulk: log2 diff (ctrl mean linear, ko mean linear, passes filter)")
for gene in ["Cntn1"] + Q6:
    for name, c in contrasts.items():
        sym = gene.upper() if name == "organoid" else gene
        idx = np.flatnonzero(c["genes"] == sym)
        if not len(idx):
            print(gene, name, "absent"); continue
        x = c["X"][idx[0]]
        L = np.log2(x + 1)
        d = L[c["nctrl"]:].mean() - L[:c["nctrl"]].mean()
        # separation of individual samples
        a, b = L[:c["nctrl"]], L[c["nctrl"]:]
        sep = "all KO below" if b.max() < a.min() else ("all KO above" if b.min() > a.max() else "overlap")
        pct = float((c["d"] < d).mean()) if x.mean() >= 1 else float("nan")
        print(f"{gene:8s} {name:11s} d={d:+.3f} ctrl={x[:c['nctrl']].mean():.2f} ko={x[c['nctrl']:].mean():.2f} pass={x.mean()>=1} {sep} frac_genes_lower={pct:.3f}")

# ---------------- Q7 ----------------
print("\nQ7")
panels = {
    "sterol": STEROL,
    "neuron": "Snap25 Syt1 Rbfox3".split(),
    "astro": "Aqp4 Aldh1l1 Gja1 Slc1a2 Agt".split(),
}
for name in ("organoid", "cortex_S"):
    c = contrasts[name]
    scores = {}
    for pn, genes in panels.items():
        syms = [human(g) if name == "organoid" else g for g in genes]
        for filt in (True,):
            idx = [np.flatnonzero(c["genes"] == s)[0] for s in syms if s in set(c["genes"])]
            used = [i for i in idx if c["X"][i].sum() > 0]
            L = np.log2(c["X"][used] + 1)
            scores[pn] = (L - L.mean(1, keepdims=True)).mean(0)
            below = [str(c["genes"][i]) for i in used if c["X"][i].mean() < 1]
            print(name, pn, "n genes", len(used), "of", len(genes), "mean<1:", below)
    g = np.array([0] * c["nctrl"] + [1] * c["nko"])
    def resid(v):
        out = v.copy()
        for k in (0, 1):
            out[g == k] -= v[g == k].mean()
        return out
    for i, s in enumerate(c["names"]):
        print(f"  {s:15s} sterol {scores['sterol'][i]:+.3f} neuron {scores['neuron'][i]:+.3f} astro {scores['astro'][i]:+.3f}")
    for other in ("neuron", "astro"):
        print(f"  {name} r(sterol,{other}) all={pearson(scores['sterol'], scores[other]):+.3f} within-genotype={pearson(resid(scores['sterol']), resid(scores[other])):+.3f}")
    print(f"  {name} r(neuron,astro) all={pearson(scores['neuron'], scores['astro']):+.3f} within={pearson(resid(scores['neuron']), resid(scores['astro'])):+.3f}")
    for pn in scores:
        v = scores[pn]
        print(f"  {name} {pn} KO-ctrl mean score diff {v[g==1].mean()-v[g==0].mean():+.3f}")

# save bulk sterol linear values for Q8
np.savez(f"{OUT}/hippo_S_sterol.npz",
         genes=np.array(STEROL),
         ctrl=np.array([hX[np.flatnonzero(hg == g)[0], [hs.index(s) for s in ("S_Ctrl_1", "S_Ctrl_2")]] for g in STEROL]),
         ko=np.array([hX[np.flatnonzero(hg == g)[0], [hs.index(s) for s in ("S_KO_1", "S_KO_2", "S_KO_3")]] for g in STEROL]))
json.dump(res, open(f"{OUT}/bulk_q1.json", "w"), indent=1, default=float)
