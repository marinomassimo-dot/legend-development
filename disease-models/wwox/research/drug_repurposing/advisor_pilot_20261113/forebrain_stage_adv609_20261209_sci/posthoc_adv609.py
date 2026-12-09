"""ADV-609 post hoc (NOT in the PREREG; labelled so): matched random-set control for the protein-class scores
(NEURON, OLIGO, ASTRO, MICRO of M-cult and M-CGN) in HPC, CTX and PFC, with all 10 animals and with M6 and F8 removed,
plus the neuron-minus-oligodendrocyte composite. Usage: as forebrain_stage_adv609.py (same five arguments)."""
import sys

if len(sys.argv) != 6:
    print(__doc__)
    raise SystemExit(0)
import csv
import gzip
import os

import numpy as np

counts_p, gmt_p, it12_p, markers_p, out = sys.argv[1:6]
src = open(it12_p).read().split("\n")
exec("\n".join(src[41:125]))
STAGE = {"Pdgfra", "Cspg4", "Ptprz1", "Cspg5", "Vcan", "Gpr17", "Neu4", "Bcas1", "Enpp6", "Itpr2", "Tcf7l2", "Tmem2",
         "Mbp", "Plp1", "Mobp", "Mog", "Mag", "Mal", "Opalin", "Aspa", "Ermn", "Klk6", "Cnp"}
OX = set()
for line in open(gmt_p):
    p = line.rstrip("\n").split("\t")
    if p[0] == "HALLMARK_OXIDATIVE_PHOSPHORYLATION":
        OX = set(p[2:])
MARK = {}
for r in csv.DictReader(open(markers_p), delimiter="\t"):
    d = r["definition"]
    if d.startswith("acute"):
        continue
    MARK.setdefault((d, r["class"]), []).append(r["gene"])
with gzip.open(counts_p, "rt") as fh:
    rd = csv.reader(fh, delimiter="\t")
    head = next(rd)
    rows = list(rd)
cols = head[2:]
rowsout = []
for reg in ("HPC", "CTX", "PFC"):
    idx = [j for j, c in enumerate(cols) if c.startswith(reg + "_")]
    an = [cols[j].split("_", 2)[2] for j in idx]
    geno = np.array([1 if "P47T" in cols[j] else 0 for j in idx])
    sym = {}
    for r in rows:
        v = np.array([float(r[2 + j]) for j in idx])
        sym[r[1]] = sym.get(r[1], 0) + v
    genes = list(sym)
    C = np.array([sym[g] for g in genes])
    f, _ = tmm_factors(C[C.sum(1) > 0])
    le = C.sum(0) * f
    lc = logcpm(C, le)
    cpm_mean = (C / le * 1e6).mean(1)
    cen = lc - lc.mean(1, keepdims=True)
    gi = {g: i for i, g in enumerate(genes)}
    exp = np.array(sorted(i for i in range(len(genes)) if cpm_mean[i] >= 1))
    q = np.quantile(lc[exp].mean(1), [0.2, 0.4, 0.6, 0.8])
    qb = np.digitize(lc[exp].mean(1), q)
    posn = {g: k for k, g in enumerate(exp)}
    pool = [exp[qb == b] for b in range(5)]
    sel_all = np.arange(len(an))
    sel_rm = np.array([k for k in sel_all if an[k] not in ("M6", "F8")])

    def gd(sc, sel):
        return float(sc[sel][geno[sel] == 1].mean() - sc[sel][geno[sel] == 0].mean())

    def draw(rng, need):
        return np.concatenate([rng.choice(pool[b], size=need[b], replace=False) for b in range(5) if need[b]])

    for d in ("M-cult", "M-CGN"):
        S = {}
        for c in ("NEURON", "OLIGO", "ASTRO", "MICRO"):
            gl = [g for g in MARK[(d, c)] if g not in STAGE and g not in OX]
            S[c] = [gi[g] for g in gl if g in gi and cpm_mean[gi[g]] >= 1]
        needs = {c: np.bincount([qb[posn[i]] for i in ii], minlength=5) for c, ii in S.items()}
        rng = np.random.default_rng(20261209)
        for c in ("NEURON", "OLIGO", "ASTRO", "MICRO", "NEURON_minus_OLIGO"):
            if c == "NEURON_minus_OLIGO":
                real_sc = cen[S["NEURON"]].mean(0) - cen[S["OLIGO"]].mean(0)
            else:
                real_sc = cen[S[c]].mean(0)
            real = {"all10": gd(real_sc, sel_all), "minus_M6_F8": gd(real_sc, sel_rm)}
            rnd = {"all10": [], "minus_M6_F8": []}
            for _ in range(1000):
                if c == "NEURON_minus_OLIGO":
                    s = cen[draw(rng, needs["NEURON"])].mean(0) - cen[draw(rng, needs["OLIGO"])].mean(0)
                else:
                    s = cen[draw(rng, needs[c])].mean(0)
                rnd["all10"].append(gd(s, sel_all))
                rnd["minus_M6_F8"].append(gd(s, sel_rm))
            for k in ("all10", "minus_M6_F8"):
                a = np.array(rnd[k])
                sg = 1 if real[k] >= 0 else -1
                rowsout.append([reg, d, c, k, "%.3f" % real[k], "%.3f" % a.mean(), "%.3f" % a.std(),
                                "%.4f" % ((np.sum(sg * a >= sg * real[k]) + 1) / 1001)])
with open(os.path.join(out, "posthoc_class_random_adv609.tsv"), "w") as fh:
    fh.write("region\tdefinition\tclass\tcondition\treal_group_diff\trandom_mean\trandom_sd\ttail_fraction_toward_observed_sign\n")
    for r in rowsout:
        fh.write("\t".join(r) + "\n")
print("done", len(rowsout))
