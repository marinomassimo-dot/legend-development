#!/usr/bin/env python3
"""ADV-351 independent reproduction on the original GEO deposits (numpy only).

Usage: python3 -I adv351_reproduce.py --geo DIR --ref CDNA_FASTA_GZ --hallmark GMT --out DIR
Rules and gene lists: PREDICTIONS_ADV351_FIXED_BEFORE_ANY_OWN_VALUE.md. Hypothesis level; not medical advice.
"""
import argparse
import csv
import gzip
import itertools
import math
import os
import re

import numpy as np

REPORT19 = "Hmgcr Hmgcs1 Mvd Mvk Pmvk Idi1 Fdft1 Sqle Lss Cyp51 Tm7sf2 Msmo1 Nsdhl Hsd17b7 Ebp Sc5d Dhcr7 Dhcr24 Acat2".split()
CANON22 = REPORT19 + ["Fdps", "Lbr", "Srebf2"]
PRE = "Acat2 Hmgcs1 Hmgcr Mvk Pmvk Mvd Idi1 Fdps Fdft1".split()
POST = "Sqle Lss Cyp51 Tm7sf2 Msmo1 Nsdhl Hsd17b7 Ebp Sc5d Dhcr7 Dhcr24 Lbr".split()
UPTAKE = "Ldlr Vldlr Lrp1 Insig1 Srebf2".split()
EXPORT = "Apoe Abca1 Abcg1 Nr1h2 Nr1h3 Cyp46a1".split()
MYELIN = "Mbp Plp1 Mog Mag Mobp Cnp Ugt8a Cldn11 Mal Opalin Myrf".split()
MARKERS = {
    "excitatory": "Slc17a7 Slc17a6 Camk2a Neurod6 Satb2".split(),
    "dentate_granule": "Prox1 C1ql2 Dsp".split(),
    "inhibitory": "Gad1 Gad2 Slc32a1".split(),
    "astrocyte": "Aqp4 Aldh1l1 Gja1 Slc1a2 Agt".split(),
    "OPC": "Pdgfra Cspg4 C1ql1".split(),
    "COP_NFOL": "Bcas1 Enpp6 Tcf7l2 Bmp4".split(),
    "oligodendrocyte": "Mog Mobp Plp1 Mag Opalin".split(),
    "microglia": "C1qa Cx3cr1 P2ry12 Hexb".split(),
    "endothelial": "Cldn5 Flt1 Pecam1".split(),
    "mural": "Pdgfrb Vtn Acta2".split(),
}
NAMED = ("Wwox Cntn1 Cntn6 Cntnap1 Ptprz1 Notch1 Notch2 Dtx1 Jag1 Dll1 Hes1 Hes5 Myrf Enpp6 Tcf7l2 Pdgfra Cspg4 Sox10 Olig1 Olig2 "
         "Mbp Plp1 Mobp Nrg1 Nrg3 Erbb3 Erbb4 Nfasc Ncam1 Bdnf Ntrk2 Lingo1 Pdgfa Wnt7a Apoe Abca1 Ldlr Srebf2 Hmgcr Hmgcs1 Ebp "
         "Cyp51 Tm7sf2 Msmo1 Hsd17b7 Cyp46a1 Ch25h Cyp27a1 Arc Fos Egr1 Snap25 Rbfox3 Gfap Aqp4").split()
PAIRS = [p.split(">") for p in ("Cntn1>Notch1 Cntn1>Notch2 Cntn1>Ptprz1 Cntn6>Notch1 Jag1>Notch1 Dll1>Notch1 Nrg1>Erbb4 Nrg1>Erbb3 "
                                "Nrg3>Erbb4 Bdnf>Ntrk2 Pdgfa>Pdgfra Nfasc>Cntn1 Ncam1>Fgfr1 Apoe>Lrp1 Apoe>Ldlr Psap>Gpr37l1 Wnt7a>Fzd3").split()]
SEED = 351


def H(g):
    u = g.upper()
    return "CYP51A1" if u == "CYP51" else u


def write(out, name, header, rows):
    with open(os.path.join(out, name), "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def fmt(x, d=3):
    return "NA" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"


def avg_ranks(x):
    order = np.argsort(x, kind="mergesort")
    s = x[order]
    start = np.r_[0, np.flatnonzero(s[1:] != s[:-1]) + 1]
    end = np.r_[start[1:], len(s)]
    r = np.empty(len(x))
    r[order] = np.repeat((start + end + 1) / 2.0, end - start)
    return r


def rb_from_ranks(ranks, idx):
    n1, n = len(idx), len(ranks)
    n2 = n - n1
    u = ranks[idx].sum() - n1 * (n1 + 1) / 2.0
    return 2 * u / (n1 * n2) - 1


def mw_p(values, idx):
    """Two-sided normal approximation, tie corrected. Gene-label (competitive) description only."""
    r = avg_ranks(values)
    n1, n = len(idx), len(values)
    n2 = n - n1
    u = r[idx].sum() - n1 * (n1 + 1) / 2.0
    _, c = np.unique(values, return_counts=True)
    var = n1 * n2 / 12.0 * ((n + 1) - (c ** 3 - c).sum() / (n * (n - 1)))
    return math.erfc(abs(u - n1 * n2 / 2.0) / math.sqrt(var) / math.sqrt(2))


# ---------------------------------------------------------------- bulk
def load_tx_map(path):
    m = {}
    with gzip.open(path, "rt") as fh:
        for line in fh:
            if line.startswith(">"):
                tx = line[1:].split()[0]
                g = re.search(r"gene_symbol:(\S+)", line)
                if g:
                    m[tx] = g.group(1)
                    m.setdefault(tx.split(".")[0], g.group(1))
    return m


def load_tpm(path, txmap):
    acc, unmapped, total = {}, 0.0, 0.0
    with gzip.open(path, "rt") as fh:
        head = fh.readline().rstrip("\n").split("\t")[3:]
        for line in fh:
            p = line.rstrip("\n").split("\t")
            v = np.array(p[3:], float)
            total += v.sum()
            g = txmap.get(p[0]) or txmap.get(p[0].split(".")[0])
            if g is None:
                unmapped += v.sum()
                continue
            acc[g] = acc.get(g, 0) + v
    genes = list(acc)
    return head, genes, np.array([acc[g] for g in genes]), unmapped / total


def load_counts(path):
    with gzip.open(path, "rt") as fh:
        head = fh.readline().rstrip("\n").split("\t")[1:]
        genes, rows = [], []
        for line in fh:
            p = line.rstrip("\n").split("\t")
            genes.append(p[0])
            rows.append([float(x) for x in p[1:]])
    m = np.array(rows)
    return head, genes, m / m.sum(0) * 1e6


class Contrast:
    def __init__(self, name, species, unit, genes, mat, samples, ctrl, ko):
        cols_c = [samples.index(s) for s in ctrl]
        cols_k = [samples.index(s) for s in ko]
        cols = cols_c + cols_k
        sub = mat[:, cols]
        keep = sub.mean(1) >= 1
        self.name, self.species, self.unit = name, species, unit
        self.samples = ctrl + ko
        self.nc, self.nk = len(ctrl), len(ko)
        self.genes = [g for g, k in zip(genes, keep) if k]
        self.X = np.log2(sub[keep] + 1)
        self.mean_expr = self.X.mean(1)
        self.ix = {g: i for i, g in enumerate(self.genes)}
        self.eff = self.effects(range(self.nc, self.nc + self.nk))
        self.ranks = avg_ranks(self.eff)
        self.labelings = list(itertools.combinations(range(self.nc + self.nk), self.nk))
        self.obs_label = self.labelings.index(tuple(range(self.nc, self.nc + self.nk)))
        self._lab = None

    def effects(self, ko_cols):
        ko = list(ko_cols)
        ct = [i for i in range(self.X.shape[1]) if i not in ko]
        return self.X[:, ko].mean(1) - self.X[:, ct].mean(1)

    def idx(self, genes):
        return np.array([self.ix[g] for g in genes if g in self.ix], int)

    def lab_ranks(self):
        if self._lab is None:
            self._lab = [(e, avg_ranks(e)) for e in (self.effects(l) for l in self.labelings)]
        return self._lab

    def perm(self, idx):
        rbs = np.array([rb_from_ranks(r, idx) for _, r in self.lab_ranks()])
        meds = np.array([np.median(e[idx]) for e, _ in self.lab_ranks()])
        return rbs, meds


# ---------------------------------------------------------------- nuclei
def load_mtx(geo, arm):
    base = os.path.join(geo, "GSE158684", f"GSE158684_{arm}_filtered_")
    genes = [l.rstrip("\n").split("\t")[1] for l in gzip.open(base + "features.tsv.gz", "rt")]
    with gzip.open(base + "matrix.mtx.gz", "rt") as fh:
        line = fh.readline()
        while line.startswith("%"):
            line = fh.readline()
        ng, nc, nnz = (int(x) for x in line.split())
        data = np.fromstring(fh.read(), sep=" ", dtype=np.int64).reshape(nnz, 3)
    return genes, data[:, 0] - 1, data[:, 1] - 1, data[:, 2].astype(float), nc


class Nuclei:
    def __init__(self, geo):
        gi, rows, cols, vals, arms = None, [], [], [], []
        offset = 0
        for a, arm in enumerate(("ctrl", "ko")):
            genes, r, c, v, nc = load_mtx(geo, arm)
            assert gi is None or genes == gi
            gi = genes
            rows.append(r)
            cols.append(c + offset)
            vals.append(v)
            arms += [a] * nc
            offset += nc
        r, c, v = np.concatenate(rows), np.concatenate(cols), np.concatenate(vals)
        # merge duplicated symbols
        uniq, inv = np.unique(np.array(gi), return_inverse=True)
        self.genes = list(uniq)
        r = inv[r]
        self.ncell, self.arm = offset, np.array(arms)
        self.total = np.bincount(c, weights=v, minlength=offset)
        key = r.astype(np.int64) * offset + c
        k2, inv2 = np.unique(key, return_inverse=True)
        v2 = np.bincount(inv2, weights=v)
        self.r = (k2 // offset).astype(int)
        self.c = (k2 % offset).astype(int)
        self.umi = v2
        self.ln = np.log1p(v2 * 1e4 / self.total[self.c])
        self.ptr = np.searchsorted(self.r, np.arange(len(self.genes) + 1))
        self.ix = {g: i for i, g in enumerate(self.genes)}

    def row(self, g, what="ln"):
        out = np.zeros(self.ncell)
        i = self.ix.get(g)
        if i is not None:
            s = slice(self.ptr[i], self.ptr[i + 1])
            out[self.c[s]] = getattr(self, what)[s]
        return out

    def assign_r1(self):
        names = list(MARKERS)
        score = np.zeros((len(names), self.ncell))
        for k, n in enumerate(names):
            zs = []
            for g in MARKERS[n]:
                x = self.row(g)
                if x.std() > 0:
                    zs.append((x - x.mean()) / x.std())
            score[k] = np.mean(zs, 0)
        order = np.argsort(-score, axis=0)
        best = score[order[0], np.arange(self.ncell)]
        second = score[order[1], np.arange(self.ncell)]
        return np.array([names[o] if b >= 0.25 and b - s >= 0.05 else "unassigned"
                         for o, b, s in zip(order[0], best, second)])

    def assign_r2(self):
        names = list(MARKERS)
        cnt = np.array([sum((self.row(g) > 0).astype(int) for g in MARKERS[n]) for n in names])
        mx = cnt.max(0)
        uniq = (cnt == mx).sum(0) == 1
        am = cnt.argmax(0)
        return np.array([names[a] if m >= 2 and u else "unassigned" for a, m, u in zip(am, mx, uniq)])

    def per_gene_class(self, mask):
        """For every gene: rank-biserial (KO vs control nuclei), means, detection, within one class."""
        cells = np.flatnonzero(mask)
        pos = -np.ones(self.ncell, int)
        pos[cells] = np.arange(len(cells))
        arm = self.arm[cells]
        n1, n0 = int((arm == 1).sum()), int((arm == 0).sum())
        ng = len(self.genes)
        sel = pos[self.c] >= 0
        r, c, ln = self.r[sel], pos[self.c[sel]], self.ln[sel]
        ptr = np.searchsorted(r, np.arange(ng + 1))
        rb = np.full(ng, np.nan)
        det = np.zeros((2, ng))
        mean = np.zeros((2, ng))
        n = n1 + n0
        for g in range(ng):
            a, b = ptr[g], ptr[g + 1]
            if a == b:
                continue
            x = ln[a:b]
            k = arm[c[a:b]] == 1
            nz = len(x)
            z = n - nz
            z1 = n1 - k.sum()
            rk = avg_ranks(x) + z
            u = rk[k].sum() + z1 * (z + 1) / 2.0 - n1 * (n1 + 1) / 2.0
            rb[g] = 2 * u / (n1 * n0) - 1
            det[1, g], det[0, g] = k.sum() / n1, (nz - k.sum()) / n0
            mean[1, g], mean[0, g] = x[k].sum() / n1, x[~k].sum() / n0
        return {"rb": rb, "det": det, "mean": mean, "n": (n0, n1)}

    def pooled(self, mask):
        sel = mask[self.c]
        s = np.bincount(self.r[sel], weights=self.umi[sel], minlength=len(self.genes))
        return s


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - h) / d, (c + h) / d


def matched_draws(rng, bins, target_idx, n_draw):
    pools = {b: np.flatnonzero(bins == b) for b in np.unique(bins)}
    need = {}
    for i in target_idx:
        need[bins[i]] = need.get(bins[i], 0) + 1
    out = np.empty((n_draw, len(target_idx)), int)
    for d in range(n_draw):
        out[d] = np.concatenate([rng.choice(pools[b], k, replace=False) for b, k in need.items()])
    return out


def quantile_bins(x, n=20):
    r = avg_ranks(np.asarray(x, float))
    return np.minimum((r - 1) * n // len(x), n - 1).astype(int)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--geo", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--hallmark", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = np.random.default_rng(SEED)
    facts = []

    txmap = load_tx_map(a.ref)
    s2, g2, m2, un2 = load_tpm(os.path.join(a.geo, "GSE158682", "GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz"), txmap)
    s1, g1, m1, un1 = load_tpm(os.path.join(a.geo, "GSE158681", "GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz"), txmap)
    so, go, mo = load_counts(os.path.join(a.geo, "GSE156243", "GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz"))
    facts += [("unmapped_TPM_fraction_GSE158682", fmt(un2, 5)), ("unmapped_TPM_fraction_GSE158681", fmt(un1, 5))]
    cortex = Contrast("cortex_S_GSE158682", "mouse", "animal", g2, m2, s2,
                      [f"CRTX_S_Ctrl_{i}" for i in (1, 2, 3, 4)], [f"CRTX_S_KO_{i}" for i in (1, 2, 3)])
    organoid = Contrast("organoid_GSE156243", "human", "library", go, mo, so, ["cwt1", "cwt2"], ["cko1", "cko2", "cko3", "cko4"])
    hip_s = Contrast("hippo_S_GSE158681", "mouse", "animal", g1, m1, s1, ["S_Ctrl_1", "S_Ctrl_2"], ["S_KO_1", "S_KO_2", "S_KO_3"])
    hip_n = Contrast("hippo_Nestin_GSE158681", "mouse", "animal", g1, m1, s1, ["N_Ctrl_1", "N_Ctrl_2"], ["N_KO_1", "N_KO_2"])
    hip_0 = Contrast("hippo_null_GSE158681", "mouse", "animal", g1, m1, s1, ["WT_1", "WT_2", "WT_3"], ["KO_1", "KO_2"])
    bulks = [cortex, organoid, hip_s, hip_n, hip_0]

    def sym(c, g):
        return H(g) if c.species == "human" else g

    # gene sets
    sets = {"STEROL_REPORT19": REPORT19, "STEROL_CANON22": CANON22, "PRE_SQUALENE": PRE, "POST_SQUALENE": POST,
            "UPTAKE": UPTAKE, "EXPORT": EXPORT, "MYELIN": MYELIN}
    upper_to_mouse = {g.upper(): g for g in g2 + g1}
    hall = {}
    for line in open(a.hallmark, encoding="utf8"):
        p = line.rstrip("\n").split("\t")
        genes = [x for x in p[1:] if x]
        hall["H:" + p[0]] = [upper_to_mouse.get(x.upper(), x.capitalize()) for x in genes]
    facts.append(("hallmark_sets", len(hall)))

    # A4/A1: per contrast set statistics with exact sample-label permutation
    rows, loo = [], []
    for c in bulks:
        for name, genes in {**sets, **{"H:Cholesterol Homeostasis": hall.get("H:Cholesterol Homeostasis", [])}}.items():
            idx = c.idx([sym(c, g) for g in genes])
            if len(idx) < 3:
                continue
            e = c.eff[idx]
            rbs, meds = c.perm(idx)
            o = c.obs_label
            rows.append((c.name, c.species, c.unit, f"{c.nk} KO vs {c.nc} control", name, len(idx), int((e < 0).sum()),
                         fmt(float(np.median(e))), fmt(rb_from_ranks(c.ranks, idx)), f"{mw_p(c.eff, idx):.2g}",
                         int((rbs <= rbs[o] + 1e-12).sum()), int((meds <= meds[o] + 1e-12).sum()), len(rbs)))
            if name in ("STEROL_REPORT19", "MYELIN"):
                n = c.nc + c.nk
                for drop in range(n):
                    ko = [i for i in range(c.nc, n) if i != drop]
                    ct = [i for i in range(c.nc) if i != drop]
                    ee = c.X[:, ko].mean(1) - c.X[:, ct].mean(1)
                    loo.append((c.name, name, "sample", c.samples[drop], fmt(float(np.median(ee[idx]))), fmt(rb_from_ranks(avg_ranks(ee), idx))))
    write(a.out, "set_statistics_bulk.tsv", ["contrast", "species", "replicate_unit", "design", "set", "n_genes", "n_down", "median_log2_diff",
          "rank_biserial_vs_all_genes", "gene_label_p_descriptive_only", "labelings_rb_le_observed", "labelings_median_le_observed", "labelings_total"], rows)

    # per-gene table of sterol, export, uptake, named genes
    wanted = list(dict.fromkeys(CANON22 + UPTAKE + EXPORT + MYELIN + NAMED + [x for p in PAIRS for x in p]
                                + [g for v in MARKERS.values() for g in v]))
    gene_rows = []
    for g in wanted:
        for c in bulks:
            i = c.ix.get(sym(c, g))
            if i is None:
                gene_rows.append((g, c.name, "not_detected_or_filtered", "", "", "", ""))
                continue
            vals = [c.effects(l)[i] for l in c.labelings]
            obs = c.eff[i]
            same = np.flatnonzero(quantile_bins(c.mean_expr) == quantile_bins(c.mean_expr)[i])
            gene_rows.append((g, c.name, "ok", fmt(float(obs)), fmt(float((c.eff[same] < obs).mean())),
                              f"{int(sum(abs(v) >= abs(obs) - 1e-12 for v in vals))}/{len(vals)}", fmt(float(2 ** c.mean_expr[i] - 1), 1)))
    write(a.out, "gene_effects_bulk.tsv", ["gene_mouse_symbol", "contrast", "status", "log2_diff", "fraction_of_expression_matched_genes_below",
          "labelings_abs_effect_ge_observed", "geometric_mean_TPM_or_CPM"], gene_rows)

    # concordance cortex x organoid
    shared = [g for g in cortex.genes if H(g) in organoid.ix]
    em = np.array([cortex.eff[cortex.ix[g]] for g in shared])
    eh = np.array([organoid.eff[organoid.ix[H(g)]] for g in shared])
    both = (em < 0) & (eh < 0)
    facts += [("genes_shared_cortex_organoid", len(shared)), ("fraction_down_mouse", fmt(float((em < 0).mean()))),
              ("fraction_down_human", fmt(float((eh < 0).mean()))), ("fraction_down_both", fmt(float(both.mean())))]
    pos = {g: i for i, g in enumerate(shared)}
    bm = quantile_bins(np.abs(em) + np.abs(eh))
    bx = quantile_bins(np.array([cortex.mean_expr[cortex.ix[g]] for g in shared]) +
                       np.array([organoid.mean_expr[organoid.ix[H(g)]] for g in shared]))
    mshare_ix = np.array([cortex.ix[g] for g in shared])
    hshare_ix = np.array([organoid.ix[H(g)] for g in shared])
    allsets = {**sets, **hall}
    scan_names, scan_idx = [], []
    conc = []
    for name, genes in allsets.items():
        idx = np.array([pos[g] for g in genes if g in pos], int)
        if len(idx) < 10 and name not in ("EXPORT", "UPTAKE", "PRE_SQUALENE"):
            continue
        obs = int(both[idx].sum())
        ps = []
        for bins in (bm, bx):
            d = matched_draws(rng, bins, idx, 10000)
            sim = both[d].sum(1)
            ps.append((float(sim.mean()), (1 + int((sim >= obs).sum())) / 10001))
        rm = rb_from_ranks(cortex.ranks, mshare_ix[idx])
        rh = rb_from_ranks(organoid.ranks, hshare_ix[idx])
        conc.append((name, len(idx), obs, fmt(obs / len(idx)), fmt(ps[0][0], 2), f"{ps[0][1]:.4f}", fmt(ps[1][0], 2), f"{ps[1][1]:.4f}",
                     fmt(rm), fmt(rh), fmt(max(rm, rh))))
        scan_names.append(name)
        scan_idx.append(idx)
    # joint exact sample-label test over both systems, and family-wise over all scanned sets
    Rm = np.array([[rb_from_ranks(r, mshare_ix[i]) for i in scan_idx] for _, r in cortex.lab_ranks()])
    Rh = np.array([[rb_from_ranks(r, hshare_ix[i]) for i in scan_idx] for _, r in organoid.lab_ranks()])
    J = np.maximum(Rm[:, None, :], Rh[None, :, :])
    obs = J[cortex.obs_label, organoid.obs_label]
    hallmask = np.array([n.startswith("H:") for n in scan_names])
    rankm = []
    for k, name in enumerate(scan_names):
        fam = hallmask.copy()
        fam[k] = True
        mins = J[:, :, fam].min(2)
        rankm.append((int((J[:, :, k] <= obs[k] + 1e-12).sum()), int((mins <= obs[k] + 1e-12).sum()), J[:, :, k].size))
    hall_obs = np.sort(obs[hallmask])
    conc = [row + (rankm[k][0], rankm[k][1], rankm[k][2], 1 + int((hall_obs < obs[k] - 1e-12).sum())) for k, row in enumerate(conc)]
    conc.sort(key=lambda r: float(r[10]))
    write(a.out, "concordance_cortex_organoid.tsv", ["set", "n_genes_in_both", "n_down_in_both", "fraction_down_both", "magnitude_matched_expected",
          "magnitude_matched_p", "expression_matched_expected", "expression_matched_p", "rb_mouse", "rb_human", "joint_max_rb",
          "joint_labelings_le_observed", "family_labelings_any_hallmark_or_self_le_observed", "joint_labelings_total",
          "rank_among_hallmark_sets_plus_self"], conc)
    # leave one gene out
    for name in ("STEROL_REPORT19", "STEROL_CANON22"):
        genes = [g for g in sets[name] if g in pos]
        for drop in genes:
            idx = np.array([pos[g] for g in genes if g != drop], int)
            loo.append(("cortex_x_organoid", name, "gene", drop, f"down_both {int(both[idx].sum())}/{len(idx)}",
                        f"rb_m {rb_from_ranks(cortex.ranks, mshare_ix[idx]):.3f}; rb_h {rb_from_ranks(organoid.ranks, hshare_ix[idx]):.3f}"))
    write(a.out, "leave_one_out.tsv", ["contrast", "set", "left_out_kind", "left_out", "value1", "value2"], loo)

    # pre/post squalene
    pp = []
    for c in bulks:
        pre, post = c.eff[c.idx([sym(c, g) for g in PRE])], c.eff[c.idx([sym(c, g) for g in POST])]
        boots = [np.median(rng.choice(pre, len(pre))) - np.median(rng.choice(post, len(post))) for _ in range(10000)]
        lo, hi = np.percentile(boots, [2.5, 97.5])
        pp.append((c.name, len(pre), len(post), fmt(float(np.median(pre))), fmt(float(np.median(post))),
                   fmt(float(np.median(pre) - np.median(post))), fmt(float(lo)), fmt(float(hi))))
    write(a.out, "pre_post_squalene.tsv", ["contrast", "n_pre", "n_post", "median_pre", "median_post", "pre_minus_post",
          "gene_resampling_95_low", "gene_resampling_95_high"], pp)

    # bulk composition proxies per sample
    prox = []
    pset = {**{k: v for k, v in MARKERS.items()}, "neuron_general": ["Snap25", "Syt1", "Rbfox3"],
            "proliferation": ["Mki67", "Top2a", "Cdk1"], "STEROL_REPORT19": REPORT19, "MYELIN": MYELIN}
    for c in (cortex, organoid):
        Z = (c.X - c.X.mean(1, keepdims=True)) / np.where(c.X.std(1, keepdims=True) > 0, c.X.std(1, keepdims=True), 1)
        L = c.X - c.X.mean(1, keepdims=True)
        for name, genes in pset.items():
            idx = c.idx([sym(c, g) for g in genes])
            if len(idx) == 0:
                prox.append((c.name, name, 0) + ("NA",) * 7)
                continue
            v = L[idx].mean(0)
            prox.append((c.name, name, len(idx)) + tuple(fmt(float(x)) for x in v) + ("",) * (7 - len(v)))
        facts.append((f"samples_{c.name}", " ".join(c.samples)))
    write(a.out, "bulk_proxy_scores.tsv", ["contrast", "marker_or_gene_set", "n_genes", "s1", "s2", "s3", "s4", "s5", "s6", "s7"], prox)

    # ------------------------------------------------------------ nuclei
    nu = Nuclei(a.geo)
    assign = {"R1": nu.assign_r1(), "R2": nu.assign_r2()}
    comp = []
    n_arm = [int((nu.arm == 0).sum()), int((nu.arm == 1).sum())]
    facts += [("nuclei_control", n_arm[0]), ("nuclei_ko", n_arm[1]),
              ("median_UMI_control", fmt(float(np.median(nu.total[nu.arm == 0])), 0)),
              ("median_UMI_ko", fmt(float(np.median(nu.total[nu.arm == 1])), 0))]
    for rule, lab in assign.items():
        for cls in list(MARKERS) + ["unassigned"]:
            k = [int(((lab == cls) & (nu.arm == x)).sum()) for x in (0, 1)]
            ci = [wilson(k[x], n_arm[x]) for x in (0, 1)]
            comp.append((rule, cls, k[0], n_arm[0], fmt(100 * k[0] / n_arm[0], 2), f"{100*ci[0][0]:.2f}-{100*ci[0][1]:.2f}",
                         k[1], n_arm[1], fmt(100 * k[1] / n_arm[1], 2), f"{100*ci[1][0]:.2f}-{100*ci[1][1]:.2f}",
                         fmt(float(np.median(nu.total[(lab == cls) & (nu.arm == 0)])), 0) if k[0] else "NA",
                         fmt(float(np.median(nu.total[(lab == cls) & (nu.arm == 1)])), 0) if k[1] else "NA"))
    write(a.out, "nuclei_composition.tsv", ["rule", "class", "ctrl_n", "ctrl_total", "ctrl_pct", "ctrl_95_nucleus_level",
          "ko_n", "ko_total", "ko_pct", "ko_95_nucleus_level", "ctrl_median_UMI", "ko_median_UMI"], comp)

    # composition-only prediction of a pooled (bulk-like) change
    arith = []
    for rule, lab in assign.items():
        classes = list(MARKERS) + ["unassigned"]
        prof, mass, frac_c, frac_k = [], [], [], []
        for cls in classes:
            mc = (lab == cls) & (nu.arm == 0)
            if mc.sum() == 0:
                continue
            s = nu.pooled(mc)
            prof.append(s / s.sum())
            mass.append(nu.total[mc].mean())
            frac_c.append(mc.sum() / n_arm[0])
            frac_k.append(((lab == cls) & (nu.arm == 1)).sum() / n_arm[1])
        prof = np.array(prof)
        wc = np.array(frac_c) * mass
        wk = np.array(frac_k) * mass
        ec = (wc / wc.sum()) @ prof * 1e6
        ek = (wk / wk.sum()) @ prof * 1e6
        pred = np.log2(ek + 1) - np.log2(ec + 1)
        obs_all = [np.log2(nu.pooled(nu.arm == x) / nu.pooled(nu.arm == x).sum() * 1e6 + 1) for x in (0, 1)]
        for name in ("STEROL_REPORT19", "STEROL_CANON22", "MYELIN"):
            genes = [g for g in sets[name] if g in nu.ix and g in cortex.ix]
            ii = [nu.ix[g] for g in genes]
            arith.append((rule, name, len(genes), fmt(float(np.median(pred[ii]))), fmt(float(np.median((obs_all[1] - obs_all[0])[ii]))),
                          fmt(float(np.median(cortex.eff[cortex.idx(genes)]))), fmt(float(np.median(hip_s.eff[hip_s.idx(genes)])))))
        genes = [g for g in REPORT19 if g in nu.ix]
        share = prof[:, [nu.ix[g] for g in genes]].sum(1)
        w = wc / wc.sum()
        for cls, sh, ww in zip([c for c in classes if ((lab == c) & (nu.arm == 0)).sum()], share, w):
            arith.append((rule, "sterol19_share_in_class_" + cls, len(genes), fmt(float(sh * 1e6), 0) + " per 1e6 UMI", "", fmt(float(ww)) + " RNA fraction ctrl", ""))
    write(a.out, "composition_arithmetic.tsv", ["rule", "set", "n_genes", "composition_only_predicted_median_log2",
          "observed_pooled_nuclei_median_log2", "observed_cortex_bulk_median_log2", "observed_hippo_S_bulk_median_log2"], arith)

    # per class: competitive tests, named genes, ligand-receptor
    lab = assign["R1"]
    groups = {"excitatory": lab == "excitatory", "dentate_granule": lab == "dentate_granule", "inhibitory": lab == "inhibitory",
              "astrocyte": lab == "astrocyte", "OPC": lab == "OPC", "oligodendrocyte": lab == "oligodendrocyte",
              "microglia": lab == "microglia", "astrocyte_R2": assign["R2"] == "astrocyte",
              "excitatory_R2": assign["R2"] == "excitatory", "OPC_R2": assign["R2"] == "OPC"}
    stats = {k: nu.per_gene_class(v) for k, v in groups.items()}
    competitive, classrank, genes_cls, wholerank = [], [], [], []
    for cls, st in stats.items():
        rb, det, mean = st["rb"], st["det"], st["mean"]
        n0, n1 = st["n"]
        allfrac = (det[0] * n0 + det[1] * n1) / (n0 + n1)
        for thr in (0.05, 0.10):
            keep = np.flatnonzero(allfrac > thr)
            kix = {nu.genes[g]: j for j, g in enumerate(keep)}
            v = rb[keep]
            rk = avg_ranks(v)
            centre = float(np.median(v))
            bins_det = quantile_bins(det[0][keep])
            bins_two = quantile_bins(det[0][keep] + det[1][keep])
            for name in ("STEROL_REPORT19", "STEROL_CANON22", "UPTAKE", "EXPORT"):
                idx = np.array([kix[g] for g in sets[name] if g in kix], int)
                if len(idx) < 3:
                    continue
                comp_rb = rb_from_ranks(rk, idx)
                res = [cls, f"{thr:.2f}", name, len(idx), n0, n1, fmt(float(np.median(v[idx])), 4), fmt(centre, 4), fmt(comp_rb),
                       f"{mw_p(v, idx):.3g}", int((v < -0.0).sum()), int((v > 0).sum())]
                for bins in (bins_det, bins_two):
                    d = matched_draws(rng, bins, idx, 10000)
                    sim = v[d].mean(1)
                    low = (1 + int((sim <= v[idx].mean()).sum())) / 10001
                    res += [fmt(float(sim.mean()), 4), fmt(float(v[idx].mean()), 4), f"{min(1.0, 2*min(low, 1-low+1/10001)):.4f}"]
                competitive.append(res)
            if thr == 0.05:
                scores = []
                for name, genes in {**hall, "STEROL_REPORT19": REPORT19}.items():
                    idx = np.array([kix[g] for g in genes if g in kix], int)
                    if len(idx) >= 10:
                        scores.append((rb_from_ranks(rk, idx), name, len(idx)))
                scores.sort()
                for pos_, (s, name, k) in enumerate(scores, 1):
                    if name in ("STEROL_REPORT19", "H:Cholesterol Homeostasis") or pos_ <= 3:
                        classrank.append((cls, name, k, fmt(s), pos_, len(scores)))
                order = {nu.genes[keep[j]]: p for p, j in enumerate(np.argsort(v), 1)}
                for g in ("Wwox", "Cntn1", "Nfasc", "Ncam1", "Nrg1", "Nrg3", "Bdnf", "Lingo1", "Pdgfa", "Apoe"):
                    if g in kix:
                        j = kix[g]
                        same = np.flatnonzero(bins_det == bins_det[j])
                        wholerank.append((cls, g, order[g], len(keep), fmt(float(v[j])), fmt(float((v[same] < v[j]).mean())),
                                          int((v < 0).sum()), int((v > 0).sum())))
        for g in list(dict.fromkeys(NAMED + CANON22)):
            i = nu.ix.get(g)
            if i is None:
                continue
            genes_cls.append((g, cls, n0, n1, fmt(float(det[0, i])), fmt(float(det[1, i])), fmt(float(mean[0, i]), 4),
                              fmt(float(mean[1, i]), 4), fmt(float(rb[i]), 4)))
    write(a.out, "nuclei_competitive.tsv", ["class", "min_detection", "set", "n_genes", "ctrl_nuclei", "ko_nuclei", "median_gene_rb_set",
          "median_gene_rb_all", "competitive_rb", "gene_label_p_all_background_descriptive", "n_genes_rb_down", "n_genes_rb_up",
          "detmatched_ctrl_expected_mean_rb", "set_mean_rb", "detmatched_ctrl_p_two_sided", "detmatched_both_expected_mean_rb",
          "set_mean_rb_again", "detmatched_both_p_two_sided"], competitive)
    write(a.out, "nuclei_set_rank_among_hallmark.tsv", ["class", "set", "n_genes", "competitive_rb", "rank_from_most_down", "sets_ranked"], classrank)
    write(a.out, "nuclei_gene_rank.tsv", ["class", "gene", "rank_from_most_down", "genes_ranked", "gene_rb", "fraction_detection_matched_below",
          "genes_rb_negative", "genes_rb_positive"], wholerank)
    write(a.out, "nuclei_named_genes.tsv", ["gene", "class", "ctrl_nuclei", "ko_nuclei", "det_ctrl", "det_ko", "mean_log1p_cp10k_ctrl",
          "mean_log1p_cp10k_ko", "rank_biserial_nucleus_level_descriptive"], genes_cls)

    # inline ligand-receptor
    pooled = {}
    for cls in ("excitatory", "inhibitory", "astrocyte", "OPC"):
        for x in (0, 1):
            m = groups[cls] & (nu.arm == x)
            s = nu.pooled(m)
            pooled[(cls, x)] = (s / s.sum() * 1e4, m)
    lr = []
    for lig, rec in PAIRS:
        if lig not in nu.ix or rec not in nu.ix:
            continue
        for sender in ("excitatory", "inhibitory", "astrocyte"):
            vals = []
            for x in (0, 1):
                l = pooled[(sender, x)][0][nu.ix[lig]]
                r = pooled[("OPC", x)][0][nu.ix[rec]]
                dl = float((nu.row(lig)[pooled[(sender, x)][1]] > 0).mean())
                dr = float((nu.row(rec)[pooled[("OPC", x)][1]] > 0).mean())
                vals.append((l, r, dl, dr))
            score = [v[0] * v[1] for v in vals]
            lr.append((lig, rec, sender, fmt(vals[0][0], 4), fmt(vals[1][0], 4), fmt(vals[0][2]), fmt(vals[1][2]),
                       fmt(vals[0][1], 4), fmt(vals[1][1], 4), fmt(vals[0][3]), fmt(vals[1][3]),
                       fmt(math.log2((score[1] + 1e-4) / (score[0] + 1e-4)))))
    write(a.out, "ligand_receptor_inline.tsv", ["ligand", "receptor", "sender", "lig_per1e4_ctrl", "lig_per1e4_ko", "lig_det_ctrl",
          "lig_det_ko", "rec_OPC_per1e4_ctrl", "rec_OPC_per1e4_ko", "rec_det_ctrl", "rec_det_ko", "log2_product_ko_over_ctrl"], lr)
    write(a.out, "run_facts.tsv", ["fact", "value"], facts)
    print("done")


if __name__ == "__main__":
    main()
