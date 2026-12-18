"""Does a shared late-marker signal survive marker and unit deletion? Post-selection only."""

import sys
from pathlib import Path
from collections import defaultdict
import numpy as np
from project import normalized, write
from bulk_lineage import perm, AXES, CORE
from calibrate import jimpy, bryo
from transfer import wwox, hdac, symbols
from stages import experiments
from glia import pairs
import marker_axes as ma

SETS = ma.panels(CORE.split(), AXES["lineage"].split(), AXES["late"].split())


def donors(src):
    titles, groups, _ = pairs.read_pairs(src / "GSE247159_series_matrix.txt.gz")
    rows = pairs.worksheet_rows(src / "GSE247159_Metformin_Raw_Readcounts.xlsx")
    order = [s.split("_", 1)[1] for s in next(rows)[1:]]
    ii = [order.index(t) for t in titles]
    data = defaultdict(float)
    for _, symbol, *values in rows:
        data[symbol.upper()] += np.array([int(values[i]) for i in ii], float)
    names = [name.split("_")[0] for name in titles]
    both = {f: {names[i]: (i, j) for i, j in groups["Ped", f]} for f in ("Aneg", "Apos")}
    common = sorted(set.intersection(*map(set, both.values())))
    assert len(common) == 4
    for frac, d in both.items():
        a, b = map(list, zip(*(d[k] for k in common)))
        idx, x = normalized(data, "counts", [a, b])
        yield "metformin_" + frac, "reference", idx, x, [a, b], names


def samples(files, src):
    for model, check, data, arms, _ in wwox(files, src):
        if check == "original":
            idx, x = normalized(data, "input", [arms[0], [], arms[1], []])
            yield model, "baseline", idx, x, arms, None
    for n, drug, cell, time, control, ctx, scale, meta, arms, data in experiments(
        src, symbols(files)
    ):
        if n not in (134460, 134467):
            break
        idx, x = normalized(data, scale, arms)
        yield drug + "_" + time, "reference", idx, x, arms, None
    _, arms, data = hdac(files, src)
    idx, x = normalized(data, "counts", arms)
    yield "E6R", "four", idx, x, arms, None
    for _, drug, _, age, ctrl, _, data, arms in [*jimpy(src, files), *bryo(src)]:
        take = sum(arms, [])
        actual = [[take.index(i) for i in row] for row in arms]
        idx, x = normalized({g: v[take] for g, v in data.items()}, "counts", actual)
        yield (
            drug + "_" + age + "_" + ctrl,
            ("four" if len(arms) == 4 else "reference"),
            idx,
            x,
            actual,
            None,
        )
    yield from donors(src)


def evaluate(name, mode, idx, x, arms, donors, sets):
    columns = {str(j): j for j in range(x.shape[1])}
    selected = {g: x[idx[g]] for group in sets.values() for g in group if g in idx}
    units = [
        (str(j), str(j) if donors is None else donors[j], label)
        for row, label in zip(arms, ma.GROUPS[mode], strict=True)
        for j in row
    ]
    metrics = ["baseline", "drug_shift", "reference_shift", "distance_gain", "interaction"]
    schema = ["status", "missing", "valid_configurations", "invalid_configurations"] + [
        k + t for k in metrics for t in ("", "_lo", "_hi")
    ]
    results = []
    for r in ma.coordinated(selected, columns, units, mode, sets):
        result = dict(assay=name, mode=mode, n="/".join(str(len(v)) for v in arms), axis=r["axis"])
        result.update({k: r.get(k, "NA") for k in schema})
        result.update(joint_ge="NA", allocations="NA", robust="NA")
        if r["status"] == "observed":
            conditions = []
            if mode != "reference":
                conditions += [r["baseline"] <= -0.25, r["baseline_hi"] < 0]
            if mode != "baseline":
                conditions += [r["drug_shift"] >= 0.25, r["drug_shift_lo"] > 0]
            if mode == "four":
                conditions += [r["interaction_lo"] > 0, r["distance_gain_lo"] > 0]
            result["robust"] = int(all(conditions))
        results.append(result)
    if mode == "four" and all(r["status"] == "observed" for r in results):
        s, l = [np.mean([selected[g] for g in sets[k]], 0) for k in ["state", "lineage"]]
        checks = []
        for z, r in zip([s, s - l], results):
            null = np.subtract.outer(perm(z, *arms[2:]), perm(z, *arms[:2]))
            checks.append(null >= r["interaction"] - 1e-10)
        keep = checks[0] & checks[1]
        assert keep.any()
        for r in results:
            r.update(joint_ge=int(keep.sum()), allocations=int(keep.size))
    return results


def run(files, src, out):
    shared = ma.panels(CORE.split(), AXES["lineage"].split(), "ERMN OPALIN MAL FA2H".split())
    results, sensitivity = [], []
    for args in samples(files, src):
        results.extend(evaluate(*args, SETS))
        sensitivity.extend(evaluate(*args, shared))
    write(out, "coordinated", results)
    write(out, "shared", sensitivity)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
