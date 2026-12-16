"""Separate partial designs, four-arm RNA data and z-score assays."""

import csv
import gzip
import re
import sys
from pathlib import Path
from collections import defaultdict

import numpy as np

from project import (
    write,
    gc,
    normalized,
    assess,
    disease,
    checks,
    compare,
    matched,
    mc,
    summarize_matrix,
)
from transfer import symbols
from inputs import metadata, aggregate

NA = "NA"


def cortex(files, src):
    sym = symbols(files)
    for acc in [319615, 319616, 319618, 319620]:
        series = f"GSE{acc}"
        rows = metadata(src / f"{series}_series_matrix.txt.gz")
        key = {r["description"].split(": ")[-1]: r for r in rows}
        with gzip.open(next(src.glob(series + "_processed*gz")), "rt") as f:
            rd = csv.reader(f, delimiter="\t")
            names = next(rd)[1:]
            assert set(names) == set(key) and len(rows) == len(names) == len(key)
            rows = [key[n] for n in names]
            data = defaultdict(float)
            for row in rd:
                g = sym.get(row[0].split(".")[0])
                if g:
                    data[g] += np.array(row[1:], float)
        for n, r in zip(names, rows):
            _, _, exposure, state, sex, _ = map(str.strip, r["title"].split(","))
            r.update(drug=exposure, gt=state, sex=sex)
            code = n.split("_")[1]
            assert (
                code
                == state[0]
                + dict(Fluoxetine="f", Lithium="L", Vehicle="v")[exposure]
                + sex[0].upper()
            )
        gene = rows[0]["title"].split(",")[0]
        for drug in ["Fluoxetine", "Lithium"]:
            arms = [
                [i for i, r in enumerate(rows) if (r["gt"], r["drug"]) == (g, d)]
                for g, d in [("WT", "Vehicle"), ("HT", "Vehicle"), ("HT", drug)]
            ]
            assert all(arms) and not any(r["drug"] == drug and r["gt"] == "WT" for r in rows)
            scen = [("raw", arms), ("equal_sex", arms)]
            if acc == 319616 and drug == "Fluoxetine":
                scen.append(
                    ("L1", [[i for i in ii if rows[i]["batch"] == "P40_L1"] for ii in arms])
                )
            for method, group in scen:
                yield series, gene, drug, rows, group, data, method


def three(acc, gene, drug, rows, arms, data, method, records, block=False, context="ctx"):
    signs = gc.directions(context)
    groups = [{rows[i]["batch"] for i in ii} for ii in arms]
    batch = (
        "confounded"
        if not set.intersection(*groups)
        else ("partial" if len(set.union(*groups)) > 1 else "shared")
    )
    tags = dict(
        series=acc,
        model=gene,
        compound=drug,
        method=method,
        batch="unknown" if groups[0] == {"not_reported"} else batch,
    )
    labels = sorted(data)
    mat = np.stack([data[g] for g in labels])
    assert np.isfinite(mat).all() and (mat >= 0).all()
    use = (mat[:, arms[0]].mean(1) >= 1) & (mat[:, arms[1]].mean(1) >= 1)
    idx = {g: i for i, g in enumerate(np.array(labels)[use].tolist())}
    x = np.log2(1 + mat[use])

    # Deliberately compute only the three identifiable means and mutant shifts.
    def means(skip):
        result = []
        for indices in arms:
            keep = [i for i in indices if (rows[i]["batch"] if block else i) != skip]
            if method == "equal_sex":
                strata = [[i for i in keep if rows[i]["sex"] == s] for s in ["male", "female"]]
                if not all(strata):
                    raise ValueError("Insufficient units for sex-standardized omissions")
                result.append(np.mean([x[:, ii].mean(1) for ii in strata], axis=0))
            else:
                result.append(x[:, keep].mean(1))
        return result

    omit = sum(arms, [])
    if block:
        assert groups[0] == groups[1] == groups[2] and all(len(a) == len(groups[0]) for a in arms)
        tags["batch"] = "blocked"
        omit = sorted(groups[0])
    ref, base, treated = np.stack([means(i) for i in [None] + omit], axis=2)
    gap = base - ref
    shift = treated - base
    gain = np.abs(gap) - np.abs(treated - ref)
    starts = {g: mc.Baseline(ref[i, 0], gap[i, 0]) for g, i in idx.items()}
    controls = {
        g: {"drug_shift": shift[i, 0]}
        for g, i in idx.items()
        if g not in signs and abs(gap[i, 0]) >= 0.25 - 1e-12
    }
    guard = checks(shift[:, 0], idx)
    records["young_checks"].append(
        tags
        | dict(
            n_wt=len(arms[0]),
            n_mut=len(arms[1]),
            n_drug=len(arms[2]),
            n=len(idx),
            covered=len(set(idx) & set(signs)),
        )
        | guard
    )
    for g, sign in sorted(signs.items()):
        r = tags | dict(gene=g, sign=sign, drug_by_genotype=NA)
        stats = {
            k: NA
            for k in (
                "gap",
                "shift",
                "gain",
                "crosses",
                "min_gap",
                "min_oriented",
                "min_gain",
                "bounded_n",
                "peer_ge",
                "excess",
                "min_excess",
                "gain_excess",
            )
        }
        status = "unmeasured"
        if g in idx:
            i = idx[g]
            score, extra = matched(
                i,
                g,
                sign,
                dict(drug_shift=shift[i, 0]),
                starts,
                controls,
                {"shift": shift},
                idx,
                False,
            )
            status = score["match_status"]
            stats.update(
                gap=gap[i, 0],
                shift=shift[i, 0],
                gain=gain[i, 0],
                min_gain=min(gain[i, 1:]),
                crosses=int((treated[i, 0] - ref[i, 0]) * gap[i, 0] < 0),
                min_gap=min(sign * gap[i, 1:]) if sign else NA,
                min_oriented=min(-sign * shift[i, 1:]) if sign else NA,
                bounded_n=score["bounded_n"],
                peer_ge=score["bounded_oriented_ge"],
                excess=extra.get("excess", NA),
                min_excess=extra.get("min_excess", NA),
            )
            if extra:
                members = [
                    idx[p]
                    for p in controls
                    if sign * starts[p].gap >= 0.25 - 1e-12
                    and abs(starts[p].gap - starts[g].gap) <= 0.15 + 1e-12
                    and abs(starts[p].level - starts[g].level) <= 0.5 + 1e-12
                ]
                assert len(members) == score["bounded_n"]
                stats.update(gain_excess=gain[i, 0] - np.median(gain[members, 0]))
        ok = (
            status == "matched"
            and min(
                stats["gain"],
                stats["min_gain"],
                stats["min_oriented"],
                stats["min_excess"],
                stats["gain_excess"],
                stats["excess"],
            )
            > 0
            and stats["min_gap"] >= 0.25
            and (stats["peer_ge"] <= stats["bounded_n"] * 0.1)
        )
        records["young"].append(
            r | stats | dict(status=status, robust_shift=int(ok and batch == "shared"))
        )


def four(files, src):
    info = metadata(src / "GSE285032_series_matrix.txt.gz")
    sym = symbols(files)
    with gzip.open(next(src.glob("GSE285032*gene_counts*gz")), "rt") as f:
        names = next(f).split()
        assert {r["title"] for r in info} == set(names) and len(names) == len(info) == 20
        data = defaultdict(float)
        for ln in f:
            name, *cols = ln.split()
            g = sym.get(name.split(".")[0])
            if g:
                data[g] += np.array(cols, float)
    arms = [
        [i for i, n in enumerate(names) if n.startswith(x)]
        for x in ("WT_VEH", "WT_RIM", "FX_VEH", "FX_RIM")
    ]
    assert list(map(len, arms)) == [4, 5, 5, 6]
    yield "GSE285032", "rimonabant", "hippocampal_synaptoneurosomes", "vehicle", data, arms
    with gzip.open(next(src.glob("GSE264537_raw*gz")), "rt") as f:
        rd = csv.reader(f)
        names = next(rd)[1:-1]
        rows = list(rd)
    data = aggregate([r[-1] for r in rows], [r[1:-1] for r in rows])
    arms = [
        [i for i, n in enumerate(names) if n.endswith(x)]
        for x in (".WT.SD", ".WT.KD", ".KO.SD", ".KO.KD")
    ]
    assert list(map(len, arms)) == [4, 4, 4, 4]
    yield "GSE264537", "ketogenic_diet", "hippocampus", "standard_diet", data, arms


def arrays(src, acc, platform):
    with open(src / f"GPL{platform}.tsv", "rt", errors="replace") as f:
        probes = {
            r["ID"]: r["GENE_SYMBOL"].strip().upper()
            for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
            if r["CONTROL_TYPE"] == "FALSE"
            and r["GENE_SYMBOL"]
            and re.fullmatch(r"[\w.-]+", r["GENE_SYMBOL"])
        }
    matrix = src / f"GSE{acc}_series_matrix.txt.gz"
    labels = {r["geo_accession"]: r["title"].upper() for r in metadata(matrix)}
    all_probes = defaultdict(list)
    with gzip.open(matrix, "rt") as f:
        for line in f:
            if line.startswith("!series_matrix_table_begin"):
                break
        rd = csv.reader(f, delimiter="\t")
        samples = next(rd)[1:]
        names = [labels[k] for k in samples]
        assert len(names) == len(set(samples)) == len(labels)
        for row in rd:
            if row[0].startswith("!series_matrix_table_end"):
                break
            if row[0] in probes:
                try:
                    z = np.asarray(row[1:], float)
                except ValueError:
                    if any(t in ["null", "NA", ""] for t in row[1:]):
                        continue
                    raise
                if np.isfinite(z).all():
                    all_probes[probes[row[0]]].append(z)
    matrix = {g: np.median(v, axis=0) for g, v in all_probes.items()}
    for region in ["CORTEX", "HIPPOCAMPUS"]:
        for genotype in ["AD", "POLB", "ADP"] if acc == 109055 else ["AD"]:
            arms = [
                [
                    i
                    for i, n in enumerate(names)
                    if n.startswith(region + "_" + gt + "_") and ("_NR_" in n) == nr
                ]
                for gt in ["WT", genotype]
                for nr in [False, True]
            ]
            assert min(map(len, arms)) >= 4
            yield f"GSE{acc}", genotype, region, arms, matrix, all_probes


def nr(study, model, region, arms, matrix, all_probes, records):
    signs = gc.directions("ctx" if region == "CORTEX" else "hip")
    key = dict(series=study, model=model, region=region)
    idx = {g: i for i, g in enumerate(matrix)}
    x = np.stack(list(matrix.values()))
    y = summarize_matrix([x[:, a] for a in arms])
    starts = {g: mc.Baseline(x[i, arms[0]].mean(), y["gap"][i, 0]) for g, i in idx.items()}

    def score(g):
        return compare(signs.get(g, 0), *(matrix[g][ii].mean() for ii in arms))

    controls = {g: score(g) for g in idx if g not in signs and abs(starts[g].gap) >= 0.25 - 1e-12}
    for g, sign in sorted(signs.items()):
        r = key | dict(gene=g, sign=sign, units="array_z", n=",".join(map(str, map(len, arms))))
        m = mc.empty("not_mapped")
        e = {}
        s = {}
        lo = hi = NA
        if g in idx:
            s = score(g)
            m, e = matched(idx[g], g, sign, s, starts, controls, y, idx, True)
            diffs = [v[arms[3]].mean() - v[arms[2]].mean() for v in all_probes[g]]
            lo, hi = min(diffs), max(diffs)
        robust = (
            m["match_status"] == "matched"
            and e["min_gap"] >= 0.25
            and min(
                e["min_gain"],
                e["omit_min"],
                e["min_excess"],
                s["distance_gain"],
                e["excess"],
                -sign * lo,
                -sign * hi,
            )
            > 0
            and m["bounded_joint_ge"] <= 0.1 * m["bounded_n"]
        )
        records["nr"].append(
            r
            | dict(probes=len(all_probes[g]), probe_min=lo, probe_max=hi)
            | {
                k: s.get(k, NA)
                for k in (
                    "baseline",
                    "drug_shift",
                    "reference_shift",
                    "interaction",
                    "distance_gain",
                )
            }
            | {
                k: m[k]
                for k in (
                    "match_status",
                    "bounded_n",
                    "bounded_joint_ge",
                    "bounded_gain_median",
                    "bounded_oriented_median",
                    "nearest_n",
                    "nearest_joint_ge",
                )
            }
            | {k: e.get(k, NA) for k in ("min_gap", "min_gain", "omit_min", "min_excess")}
            | dict(strict=int(robust))
        )


def run(files, src, out):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    for args in cortex(files, src):
        print(*args[:3], args[-1], flush=True)
        three(*args, records)
    write(out, "young", records["young"])
    sel = disease(files, 2)
    for study, drug, cell, ctr, data, arms in four(files, src):
        print(study, drug, list(map(len, arms)), flush=True)
        idx, x = normalized(data, "counts", arms)
        for norm, y in [("counts", x), ("center", x - np.median(x, axis=0))]:
            key = dict(
                study=study,
                drug=drug,
                cell=cell,
                time="see_metadata",
                control=ctr,
                context="hip",
                norm=norm,
            )
            assess(idx, y, arms, "hip", sel, key, records)
    for acc, platform in [(109055, 13912), (135999, 21810)]:
        for args in arrays(src, acc, platform):
            print(*args[:3], len(args[4]), flush=True)
            nr(*args, records)
    for name, rows in records.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
