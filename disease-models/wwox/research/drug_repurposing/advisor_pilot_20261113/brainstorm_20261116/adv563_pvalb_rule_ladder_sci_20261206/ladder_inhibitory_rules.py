"""ADV-563: ladder of inhibitory-identity rules on GSE158684 (read-only; one pool per arm; no test).

usage: python3 -I ladder_inhibitory_rules.py <dir with GSE158684_*_filtered_* files> <out_dir>
Rules fixed in PREREGISTRATION_20261206.md (committed before this script ran).
Pvalb and Sst never enter an identity rule.
"""
import gzip
import itertools
import json
import sys
from pathlib import Path

import numpy as np

src = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

GAD1, GAD2, VGAT = "Gad1", "Gad2", "Slc32a1"
E_GENES = ["Slc17a7", "Camk2a", "Satb2"]
EP_EXTRA = ["Slc17a6", "Neurod6", "Neurod2"]
LIN = ["Dlx1", "Dlx2", "Dlx5", "Dlx6", "Arx", "Erbb4"]
CONTRAST = ["Pvalb", "Sst"]
wanted = {GAD1, GAD2, VGAT, *E_GENES, *EP_EXTRA, *LIN, *CONTRAST}

arms = {}
missing = set()
for arm in ("ctrl", "ko"):
    prefix = str(src / f"GSE158684_{arm}_filtered_")
    with gzip.open(prefix + "features.tsv.gz", "rt") as f:
        names = [r.rstrip("\n").split("\t")[1] for r in f]
    idx = {}
    for i, g in enumerate(names, 1):
        if g in wanted and g not in idx.values():  # first occurrence of a symbol
            idx[i] = g
    missing |= wanted - set(idx.values())
    with gzip.open(prefix + "matrix.mtx.gz", "rt") as f:
        dims = next(r for r in f if not r.startswith("%"))
        n = int(dims.split()[1])
        m = np.fromstring(f.read(), dtype=np.int64, sep=" ").reshape(-1, 3)
    lib = np.bincount(m[:, 1] - 1, weights=m[:, 2], minlength=n)
    genes = {}
    for i, g in idx.items():
        it = m[m[:, 0] == i]
        genes[g] = np.bincount(it[:, 1] - 1, weights=it[:, 2], minlength=n)
    arms[arm] = (n, lib, genes)

lin_used = [g for g in LIN if g not in missing]
ep_used = E_GENES + [g for g in EP_EXTRA if g not in missing]


def s(genes, names):
    return sum(genes[g] for g in names)


def evidence(genes, name):
    gsum = s(genes, [GAD1, GAD2, VGAT])
    ndet = (genes[GAD1] > 0).astype(int) + (genes[GAD2] > 0) + (genes[VGAT] > 0)
    return {
        "G1": genes[GAD1] >= 1, "G1b": genes[GAD1] >= 2,
        "G2": genes[GAD2] >= 1, "G2b": genes[GAD2] >= 2,
        "V1": genes[VGAT] >= 1,
        "S1": gsum >= 1, "S2": gsum >= 2, "S3": gsum >= 3, "S5": gsum >= 5,
        "T2": ndet >= 2,
        "L1": s(genes, lin_used) >= 1, "L2": s(genes, lin_used) >= 2,
    }[name]


def exclusion(genes, name):
    e = s(genes, E_GENES)
    ep = s(genes, ep_used)
    gsum = s(genes, [GAD1, GAD2, VGAT])
    n = len(e)
    return {
        "X0": np.ones(n, bool), "X1": gsum > e, "X2": e <= 1, "X3": e == 0, "X4": ep == 0,
    }[name]


EV = ["G1", "G1b", "G2", "G2b", "V1", "S1", "S2", "S3", "S5", "T2", "L1", "L2"]
XS = ["X0", "X1", "X2", "X3", "X4"]
rows = []
sets = {}
for ev, x in itertools.product(EV, XS):
    rec = {"rule": f"{ev}x{x}", "evidence": ev, "exclusion": x}
    for arm, (n, lib, genes) in arms.items():
        mask = evidence(genes, ev) & exclusion(genes, x)
        sets[(ev, x, arm)] = mask
        k = int(mask.sum())
        pv, sst = genes["Pvalb"][mask], genes["Sst"][mask]
        rec[f"{arm}_inh"] = k
        rec[f"{arm}_pv_pos"] = int((pv > 0).sum())
        rec[f"{arm}_pv_umi"] = int(pv.sum())
        rec[f"{arm}_pv_frac"] = round((pv > 0).sum() / k, 4) if k else ""
        rec[f"{arm}_sst_pos"] = int((sst > 0).sum())
        rec[f"{arm}_sst_umi"] = int(sst.sum())
        rec[f"{arm}_sst_frac"] = round((sst > 0).sum() / k, 4) if k else ""
        rec[f"{arm}_median_total_umi"] = float(np.median(lib[mask])) if k else ""
    def sign(a, b):
        if a == "" or b == "":
            return "undefined"
        return "KO-higher" if b > a else ("KO-lower" if b < a else "tie")
    rec["pv_evaluable"] = (rec["ctrl_pv_pos"] + rec["ko_pv_pos"]) >= 5
    rec["pv_sign"] = sign(rec["ctrl_pv_frac"], rec["ko_pv_frac"]) if rec["pv_evaluable"] else "thin"
    rec["pv_ratio_ko_over_ctrl"] = (round(rec["ko_pv_frac"] / rec["ctrl_pv_frac"], 3)
                                    if rec["pv_evaluable"] and rec["ctrl_pv_frac"] not in ("", 0) and rec["ko_pv_frac"] != "" else "")
    rec["sst_evaluable"] = (rec["ctrl_sst_pos"] + rec["ko_sst_pos"]) >= 5
    rec["sst_sign"] = sign(rec["ctrl_sst_frac"], rec["ko_sst_frac"]) if rec["sst_evaluable"] else "thin"
    rec["sst_ratio_ko_over_ctrl"] = (round(rec["ko_sst_frac"] / rec["ctrl_sst_frac"], 3)
                                     if rec["sst_evaluable"] and rec["ctrl_sst_frac"] not in ("", 0) and rec["ko_sst_frac"] != "" else "")
    rows.append(rec)

cols = list(rows[0].keys())
(out / "ladder_results.tsv").write_text("\n".join(["\t".join(cols)] + ["\t".join(str(r[c]) for c in cols) for r in rows]) + "\n")


def summarise(key):
    ev_rows = [r for r in rows if r[f"{key}_evaluable"]]
    signs = [r[f"{key}_sign"] for r in ev_rows]
    tot = len(signs)
    cnt = {k: signs.count(k) for k in ("KO-higher", "KO-lower", "tie")}
    frac = {k: (v / tot if tot else 0) for k, v in cnt.items()}
    nontie = {k: cnt[k] for k in ("KO-higher", "KO-lower")}
    top = max(frac.values()) if tot else 0
    both = (frac["KO-higher"] >= 0.25 and frac["KO-lower"] >= 0.25)
    reading = "S (stable)" if top >= 0.9 else ("C (classification-driven)" if both else "intermediate")
    by_x = {}
    for x in XS:
        sub = [r for r in rows if r["exclusion"] == x]
        by_x[x] = {"cells": len(sub), "evaluable": sum(r[f"{key}_evaluable"] for r in sub),
                   **{k: sum(1 for r in sub if r[f"{key}_sign"] == k) for k in ("KO-higher", "KO-lower", "tie", "thin")}}
    by_e = {}
    for ev in EV:
        sub = [r for r in rows if r["evidence"] == ev]
        by_e[ev] = {k: sum(1 for r in sub if r[f"{key}_sign"] == k) for k in ("KO-higher", "KO-lower", "tie", "thin")}
    return {"cells": len(rows), "evaluable": tot, "counts": cnt, "reading": reading, "by_exclusion": by_x, "by_evidence": by_e}


summary = {"features_missing": sorted(missing), "lineage_panel_used": lin_used, "E_plus_genes": ep_used,
           "Pvalb": summarise("pv"), "Sst": summarise("sst")}

# overlap of the lineage-panel sets with S2xX3 (STRICT) and with S1xX0
def overlap(a, b):
    out_ = {}
    for arm in arms:
        A, B = sets[(*a, arm)], sets[(*b, arm)]
        inter = int((A & B).sum())
        out_[arm] = {"a": int(A.sum()), "b": int(B.sum()), "inter": inter,
                     "jaccard": round(inter / max(1, int((A | B).sum())), 3)}
    return out_


summary["overlap"] = {
    "L2xX3_vs_S2xX3": overlap(("L2", "X3"), ("S2", "X3")),
    "L1xX0_vs_S1xX0": overlap(("L1", "X0"), ("S1", "X0")),
    "G1xX0_vs_G2xX0": overlap(("G1", "X0"), ("G2", "X0")),
    "G1xX3_vs_G2xX3": overlap(("G1", "X3"), ("G2", "X3")),
    "G1xX0_vs_S2xX3": overlap(("G1", "X0"), ("S2", "X3")),
    "G2xX0_vs_S2xX3": overlap(("G2", "X0"), ("S2", "X3")),
}

# Pvalb-positive nuclei in the most permissive rule (S1xX0 union with G1/G2/V1 any), carrying E UMI
perm = {}
for arm, (n, lib, genes) in arms.items():
    any_inh = evidence(genes, "G1") | evidence(genes, "G2") | evidence(genes, "V1")
    pvpos = genes["Pvalb"] > 0
    e = s(genes, E_GENES)
    perm[arm] = {"pv_pos_all_nuclei": int(pvpos.sum()), "pv_pos_with_any_gaba_UMI": int((pvpos & any_inh).sum()),
                 "of_those_with_E_UMI": int((pvpos & any_inh & (e > 0)).sum()),
                 "pv_pos_without_any_gaba_UMI": int((pvpos & ~any_inh).sum()),
                 "pv_umi_all_nuclei": int(genes["Pvalb"].sum()),
                 "pv_umi_in_nuclei_with_E_UMI": int(genes["Pvalb"][e > 0].sum()),
                 "nuclei": int(n)}
summary["pvalb_nuclei_and_excitatory_umi"] = perm
(out / "ladder_summary.json").write_text(json.dumps(summary, indent=1))
print(json.dumps(summary, indent=1))
