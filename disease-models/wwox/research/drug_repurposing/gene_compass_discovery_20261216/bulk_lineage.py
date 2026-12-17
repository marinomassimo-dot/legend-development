"""Bulk composition and maturation rivals. No deconvolution or cell count claims."""

from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

import numpy as np

from project import normalized, summarize_matrix, write, ROUTES
from stages import experiments
from transfer import hdac, symbols, wwox

AXES = dict(lineage="SOX10 OLIG1 OLIG2", late="KLK6 ERMN OPALIN MAL FA2H")
CORE = ROUTES["axonal"][0]


def perm(y, a, b):
    """Mean differences for all reallocations with fixed group sizes."""
    ids = a + b
    chosen = np.array(list(combinations(ids, len(b))))
    sb = y[chosen].sum(1)
    return sb / len(b) - (y[ids].sum() - sb) / len(a)


def stress(label, time, idx, x, arms, mode, records):
    omit = [(k, j) for k, ii in enumerate(arms) for j in range(len(ii))]
    if min(map(len, arms)) < 2:
        raise ValueError(label)
    four = len(arms) == 4

    def series(panel):
        use = [g for g in panel.split() if g in idx]
        if len(use) * 2 < len(panel.split()):
            return None
        return np.median(x[[idx[g] for g in use]], axis=0)

    key = dict(model=label, time=time, mode=mode, n="/".join(str(len(a)) for a in arms))
    axes = {k: series(panel) for k, panel in AXES.items()}
    for k, panel in (AXES | {"core": CORE}).items():
        used = [g for g in panel.split() if g in idx]
        z = series(panel)
        records["axes"].append(
            key
            | dict(
                panel=k,
                used=" ".join(used) or "-",
                shift=(z[arms[-1]].mean() - z[arms[-2]].mean()) if z is not None else "NA",
            )
        )
    for name, panel in [("core", CORE)] + [(g, g) for g in (CORE + " MOG CMTM5 MOBP").split()]:
        base = series(panel)
        if base is None or name == "core" and not set(CORE.split()) <= set(idx):
            continue
        for anchor, axis in dict(raw=0, **axes).items():
            if axis is None:
                continue
            y = base - axis
            vals = summarize_matrix([y[a][None, :] for a in arms])
            d = vals["shift"][0]
            assert d.size == 1 + len(omit)
            result = key | dict(
                target=name, anchor=anchor, shift=d[0], lo=d[1:].min(), hi=d[1:].max()
            )
            for k in ["gap", "drift", "gain", "interaction"]:
                result[k] = vals[k][0, 0] if four else "NA"
                if k in ["gain", "interaction"]:
                    result[k + "_min"] = vals[k][0, 1:].min() if four else "NA"
            if mode == "wwox":
                result.update(ge_abs="NA", allocations="NA")
            else:
                null = perm(y, *arms[-2:])
                observed = d[0]
                if four:
                    null = np.subtract.outer(null, perm(y, *arms[:2]))
                    observed = result["interaction"]
                result.update(
                    ge_abs=int(np.sum(np.abs(null) >= abs(observed) - 1e-10)), allocations=null.size
                )
            records["lineage"].append(result)


def run(files, src, out):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    for n, drug, cell, time, control, context, scale, samples, arms, data in experiments(
        src, symbols(files)
    ):
        if n not in (134460, 134467):
            break
        idx, x = normalized(data, scale, arms)
        stress(drug, time, idx, x, arms, "reference", records)
    samples, arms, data = hdac(files, src)
    idx, x = normalized(data, "counts", arms)
    stress("E6R", "10d", idx, x, arms, "transfer", records)
    for name, check, data, arms, sex in wwox(files, src):
        if check != "original":
            continue
        # Both untreated arms must meet the abundance floor in WWOX.
        idx, x = normalized(data, "normalized", [arms[0], [], arms[1], []])
        stress(name, "untreated", idx, x, arms, "wwox", records)
    for name, values in records.items():
        write(out, name, values)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
