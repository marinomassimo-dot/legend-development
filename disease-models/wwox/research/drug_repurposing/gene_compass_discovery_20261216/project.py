"""Recompute the bounded cross-preparation study. Python 3.10+ and NumPy."""

import argparse
import gzip
import re
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import median
from types import SimpleNamespace

import numpy as np

from inputs import experiments, verify

HERE = Path(__file__).resolve().parent
DRUG = HERE.parent
sys.path[:0] = [str(DRUG / x) for x in ["gene_compass_20261215", "gene_compass_screen_20261215"]]
from replay import checked, STRATA, write
from inverse import BACK, screen, gc
from gene_compass import compare
import matched_controls as mc

OPTIONS = SimpleNamespace(
    selection=None, min_gap=0.25, level_window=0.5, gap_window=0.15, min_controls=20, neighbors=100
)
GUARDS = "NPTX2 NPY HSPB6 SLC2A4 GPNMB".split()
ROUTES = {
    "inhibition": ("KCNC1 GAD1 SLC32A1", "ARFGEF1 ATP1A2"),
    "axonal": ("MBP PLP1 MAG CNP MYRF", "CMTM5"),
    "plasticity": ("ARC EGR1", "SLC16A7 GAMT"),
}
MODULES = screen.PANELS | BACK
NA = "NA"
MONITOR = set(
    " ".join(a + " " + b for a, b in ROUTES.values()).split()
    + GUARDS
    + "KCNC2 PVALB MOG MOBP KCNJ10 SLC16A1".split()
)


def disease(files, k):
    symbols = {}
    with gzip.open(checked(1, files / "reference_ensembl_r92"), "rt") as f:
        for line in f:
            if line.startswith(">") and (m := re.search(r"gene_symbol:(\S+)", line)):
                symbols[line[1:].split(".")[0]] = m[1].upper()
    geo, wt, ko, sizes = STRATA[k]
    total = defaultdict(float)
    with gzip.open(checked(k + 2, files / "geo" / geo), "rt") as f:
        names = next(f).rstrip().split("\t")[3:]
        for row in f:
            cols = row.rstrip().split("\t")
            g = symbols.get(cols[0].split(".")[0])
            if g:
                total[g] += np.array(cols[3:], float)
    a, b = ([i for i, n in enumerate(names) if n.startswith(x)] for x in (wt, ko))
    assert (len(a), len(b)) == sizes
    selected = {}
    for g, x in total.items():
        if min(x[a].mean(), x[b].mean()) >= 1:
            y = np.log2(1 + x)
            selected[g] = mc.Baseline.from_means(y[a].mean(), y[b].mean())
    return selected


def contrasts(name, meta):
    if name == "OPC":
        for t, drug in product([2, 6, 12], ["Miconazole", "Clobetasol"]):
            arms = [
                [i for i, r in enumerate(meta) if f" {t}hrs {d} " in r["title"]]
                for d in ["DMSO", drug]
            ]
            assert list(map(len, arms)) == [2, 2]
            yield drug, "OPC", f"{t}h", "DMSO", arms
    elif name == "PFC":
        for d in sorted(set(r["treatment"] for r in meta) - {"saline"}):
            tr = [
                i
                for i, r in enumerate(meta)
                if r["title"].startswith("PFC_") and r["treatment"] == d
            ]
            for control in ["SALI", "SALII"]:
                ref = [
                    i for i, r in enumerate(meta) if r["title"].startswith("PFC_" + control + "p")
                ]
                assert len(tr) == len(ref) == 4
                yield d, "PFC", "2h", control, [ref, tr]
    elif name in ["DOI", "Psilocybin"]:
        for cell, t in sorted({(r["cre line"], r["time"]) for r in meta}):
            arms = [
                [
                    i
                    for i, r in enumerate(meta)
                    if (r["cre line"], r["time"], r["treatment"]) == (cell, t, d)
                ]
                for d in ["Saline", name]
            ]
            assert len(arms[0]) == len(arms[1]) and len(arms[0]) in [4, 5]
            yield name, cell, t, "Saline", arms
    else:
        assert name == "Ts65Dn"
        for tissue, prefix in product(["Cortex", "Hippocampus"], ["", "20"]):
            arms = [
                [
                    i
                    for i, r in enumerate(meta)
                    if r["title"].startswith(prefix)
                    and (r["tissue"], r["genotype"], r["treatment"]) == (tissue, g, d)
                ]
                for g, d in product(["WT", "Ts65Dn"], ["Non treated", "Lamivudine"])
            ]
            assert min(map(len, arms)) >= 3
            yield "Lamivudine", tissue, "4mo", "water" + prefix, arms


def summarize_matrix(groups, paired=False):
    """rows = genes, columns within an arm are independent units or documented library proxies."""
    means = [x.mean(1) for x in groups]
    versions = [means]
    if isinstance(paired, list):
        assert len(paired) == len(groups)
        labels = [np.array(p) for p in paired]
        for unit in sorted(set(sum(paired, []))):
            assert all((units != unit).any() for units in labels)
            versions.append([g[:, units != unit].mean(1) for units, g in zip(labels, groups)])
    elif paired:
        assert len({g.shape[1] for g in groups}) == 1 and groups[0].shape[1] >= 2
        for j in range(groups[0].shape[1]):
            versions.append([np.delete(g, j, axis=1).mean(1) for g in groups])
    for i, group in enumerate([] if paired else groups):
        for j in range(group.shape[1]):
            versions.append(means[:i] + [np.delete(group, j, axis=1).mean(1)] + means[i + 1 :])
    arms = np.stack(versions, axis=2)
    result = dict(shift=arms[-1] - arms[-2])
    if len(arms) == 4:
        a, b, c, d = arms
        result.update(
            gap=c - a,
            drift=b - a,
            interaction=(d - c) - (b - a),
            gain=np.abs(c - a) - np.abs(d - a),
        )
    return result


def normalized(data, scale, arms):
    # CPM uses all annotated genes in this matrix. Membership uses vehicle samples only.
    ix = sorted(sum(arms, []))
    labels = sorted(data)
    mat = np.stack([data[g] for g in labels])
    if scale == "counts":
        assert np.isfinite(mat).all() and (mat >= 0).all()
        mat = mat * 1e6 / mat.sum(axis=0)
    good = np.isfinite(mat[:, ix]).all(1)
    for indices in arms[::2]:
        good &= mat[:, indices].mean(1) >= 1
    x = np.log2(1 + mat[good])
    idx = {g: i for i, g in enumerate(np.array(labels)[good].tolist())}
    return idx, x


def checks(shift, idx):
    use = lambda genes: [idx[g] for g in genes if g in idx]
    d = {g: shift[idx[g]] if g in idx else NA for g in GUARDS + ["ARC", "EGR1"]}
    coverage = []
    for k, genes in MODULES.items():
        ii = use(genes.split())
        coverage.append(f"{k}={len(ii)}/{len(genes.split())}")
        d[k] = shift[ii].mean() if len(ii) * 2 >= len(genes.split()) else NA
    fails, missing = [], []
    for k in GUARDS + list(screen.PANELS):
        lo, hi = (
            (-0.25, 0.5)
            if k == "other_IEG"
            else ((-np.inf, 0.25) if k in ["ISR", "heat"] else (-0.15, np.inf))
        )
        if d[k] == NA:
            missing.append(k)
        elif not lo <= d[k] <= hi:
            fails.append(k)
    if all(d[k] != NA and d[k] < -0.25 for k in ["ARC", "EGR1"]):
        fails.append("both_IEG_down")
    return d | dict(
        coverage=" ".join(coverage),
        warnings=" ".join(fails) or "-",
        uncovered=" ".join(missing) or "-",
    )


def matched(i, g, sign, score, baselines, controls, selected, idx, four):
    pairs = []
    if g not in baselines:
        return mc.empty("no_baseline"), {}
    result = mc.match(g, sign, score, baselines, controls, OPTIONS, pairs)
    extra = {}
    bounded = [idx[p["control"]] for p in pairs if p["within"]]
    if bounded:
        m = selected["interaction" if four else "shift"]
        difference = -sign * (m[i] - np.median(m[bounded], axis=0))
        extra = dict(
            excess=difference[0],
            min_excess=min(difference[1:]),
            omit_min=min(-sign * m[i, 1:]),
            omit_max=max(-sign * m[i, 1:]),
        )
        if four:
            extra.update(
                min_gain=min(selected["gain"][i, 1:]), min_gap=min(sign * selected["gap"][i, 1:])
            )
    return result, extra


def assess(idx, x, arms, context, selection, key, out, paired=False):
    four = len(arms) == 4
    anchor = gc.directions(context)
    matrices = [x[:, ii] for ii in arms]
    means = [m.mean(1) for m in matrices]
    data = summarize_matrix(matrices, paired)
    baselines = (
        {g: mc.Baseline.from_means(means[0][i], means[2][i]) for g, i in idx.items()}
        if four
        else {g: selection[g] for g in idx if g in selection}
    )

    def effects(g):
        i = idx[g]
        return (
            compare(anchor.get(g, 0), *(a[i] for a in means))
            if four
            else {"drug_shift": data["shift"][i, 0]}
        )

    controls = {
        g: effects(g)
        for g in sorted(baselines)
        if g not in anchor and abs(baselines[g].gap) >= 0.25 - 1e-12
    }
    guard = checks(data["shift"][:, 0], idx)
    import stage_metrics

    guard.update(stage_metrics.measure(idx, x, arms, paired))
    out["checks"].append(
        key
        | dict(
            covered=len(set(idx) & set(anchor)), genes=len(idx), matching_background=len(controls)
        )
        | guard
    )
    metrics = {}
    for g, sign in sorted(anchor.items()):
        r = key | dict(gene=g, wwox=sign, wwox_gap=selection[g].gap if g in selection else NA)
        seq = effects(g) if g in idx else {}
        score, extra = (
            matched(idx[g], g, sign, seq, baselines, controls, data, idx, four)
            if g in idx
            else (mc.empty("low_or_missing"), {})
        )
        fields = [
            "match_status",
            "bounded_n",
            "bounded_oriented_median",
            "bounded_oriented_ge",
            "nearest_n",
            "nearest_oriented_median",
            "nearest_oriented_ge",
            "bounded_gain_median",
            "bounded_joint_ge",
        ]
        if g in idx:
            s = data["shift"][idx[g]]
            extra.update(shift_min=min(s[1:]), shift_max=max(s[1:]))
        r.update(
            {
                k: seq.get(k, NA)
                for k in (
                    "baseline",
                    "drug_shift",
                    "reference_shift",
                    "interaction",
                    "distance_gain",
                    "crosses",
                )
            }
        )
        r.update({k: score[k] for k in fields})
        r.update(
            {
                k: extra.get(k, NA)
                for k in [
                    "shift_min",
                    "shift_max",
                    "excess",
                    "min_excess",
                    "omit_min",
                    "omit_max",
                    "min_gap",
                    "min_gain",
                ]
            }
        )
        exceptional = (
            score["match_status"] == "matched"
            and score["bounded_oriented_ge"] <= 0.1 * score["bounded_n"]
            and score["target_oriented"]
            > max(0, score["nearest_oriented_median"], score["bounded_oriented_median"])
        )
        r["exceptional"] = int(exceptional)
        r["durable_sign"] = int(
            exceptional
            and r["min_excess"] > 0
            and r["omit_min"] > 0
            and (not four or (r["min_gap"] >= 0.25 and r["min_gain"] > 0))
        )
        metrics[g] = r
        out["genes"].append(r)
    for route, (core, support) in ROUTES.items():

        def usable(g):
            r = metrics[g]
            return r["wwox"] == -1 and g in idx and (not four or r["baseline"] <= -0.25)

        c = [g for g in core.split() if usable(g)]
        sup = [g for g in support.split() if usable(g)]
        ready = len(c) == len(core.split()) and bool(sup)
        agg = min if route == "plasticity" else median
        center = agg(metrics[g]["drug_shift"] for g in c) if c else NA
        best = max((metrics[g]["drug_shift"] for g in sup), default=NA)
        raw = (
            ready
            and center >= 0.25
            and best >= 0.15
            and min(metrics[g]["drug_shift"] for g in c + sup) >= -0.15
            and (
                route != "plasticity"
                or (guard["other_IEG"] != NA and center - guard["other_IEG"] >= 0.15)
            )
        )
        guard_ok = guard["warnings"] == "-" and guard["uncovered"] == "-"

        def specific(g, threshold):
            r = metrics[g]
            return r["durable_sign"] and r["drug_shift"] >= threshold

        strong = (
            raw
            and sum(specific(g, 0.25) for g in c) > len(c) / 2
            and any(specific(g, 0.15) for g in sup)
        )
        out["routes"].append(
            key
            | dict(
                route=route,
                core=" ".join(c) or "-",
                support=" ".join(sup) or "-",
                assessable=int(ready),
                core_observed=center,
                best_observed=best,
                raw=int(raw),
                guard_clear=int(guard_ok),
                specific=int(strong),
                joint=int(guard_ok and strong),
            )
        )


def run(files, folder, out):
    verify(folder)
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    wwox = {c: disease(files, i) for i, c in enumerate(["ctx", "hip"], 1)}
    for study, scale, meta, data in experiments(folder):
        print(study, flush=True)
        for drug, cell, time, control, arms in contrasts(study, meta):
            context = "hip" if cell == "Hippocampus" else "ctx"
            key = dict(
                study=study, drug=drug, cell=cell, time=time, control=control, context=context
            )
            idx, x = normalized(data, scale, arms)
            for role, indices in zip(
                ["WT0", "WT1", "M0", "M1"] if len(arms) == 4 else ["ref", "drug"], arms
            ):
                records["units"].append(
                    key
                    | dict(
                        arm=role,
                        n=len(indices),
                        geo=" ".join(meta[i]["geo_accession"] for i in indices),
                        batches=" ".join(meta[i].get("batch", "-") for i in indices),
                    )
                )
            for norm, y in [(scale, x), ("center", x - np.median(x, axis=0))]:
                assess(idx, y, arms, context, wwox[context], key | dict(norm=norm), records)
    for name, rows in records.items():
        write(out, name, rows)
    assert len(records["genes"]) == 107 * 34 * 2


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    for arg in ("files", "folder", "output"):
        cli.add_argument(arg, type=Path)
    opt = cli.parse_args()
    run(opt.files, opt.folder, opt.output)
