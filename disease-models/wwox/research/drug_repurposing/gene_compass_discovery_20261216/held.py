"""Exhaustive disjoint selection and evaluation on untreated units only.
Treatment arms recur. Partitions are correlated sensitivity checks.
"""

from itertools import combinations
import sys
from pathlib import Path

import numpy as np

from project import write, gc
from inputs import ts, aggregate
from transfer import hdac
from nuclei import tdi_rows


def inputs(files, src):
    meta, data = ts(src)
    for region in ["Cortex", "Hippocampus"]:
        arms = [
            [
                i
                for i, r in enumerate(meta)
                if r["tissue"] == region and r["genotype"] == g and r["treatment"] == t
            ]
            for g in ["WT", "Ts65Dn"]
            for t in ["Non treated", "Lamivudine"]
        ]
        genes = ["MBP", "MOBP", "NPTX2", "NPY"] if region == "Cortex" else ["KCNC1"]
        yield "lamivudine", region, arms, data, genes
    meta, arms, data = hdac(files, src)
    yield "E6R", "Cortex", arms, data, "MOG MOBP MBP MYRF PLP1 MAG CNP CMTM5 GAD1 EGR1".split()
    meta = tdi_rows(src)
    arms = [[i for i, r in enumerate(meta) if r["group"] == a] for a in ["W0", "W1", "M0", "M1"]]
    values = []
    for m in meta:
        with np.load(src / "pb" / (m["geo_accession"] + ".npz"), allow_pickle=False) as z:
            genes = z["symbols"].tolist()
            values.append(z["all"])
    yield (
        "TDI",
        "Hippocampus",
        arms,
        aggregate(genes, np.stack(values, axis=1)),
        "ARC GPNMB PVALB GFAP SATB2".split(),
    )


def half(values, abundance):
    n = values.shape[1]
    result = []
    for subset in combinations(range(n), n // 2):
        test = [i for i in range(n) if i not in subset]
        result.append(
            (values[:, subset].mean(1), values[:, test].mean(1), abundance[:, subset].mean(1) >= 1)
        )
    return result


def evaluate(drug, region, arms, data, genes):
    signs = gc.directions("hip" if region == "Hippocampus" else "ctx")
    names = sorted(data)
    mat = np.stack([data[g] for g in names])
    x = mat * 1e6 / mat.sum(axis=0)
    y = np.log2(1 + x)
    a, b, c, d = arms
    aa = half(y[:, a], x[:, a])
    cc = half(y[:, c], x[:, c])
    wt = y[:, b].mean(1)
    mt = y[:, d].mean(1)
    exclude = np.array([g in signs for g in names])
    indices = [names.index(g) for g in genes]
    report = {
        g: dict(
            drug=drug,
            region=region,
            gene=g,
            sign=signs[g],
            splits=len(aa) * len(cc),
            selected=0,
            confirmed=0,
            closer=0,
            positive=0,
            within=0,
            matched=0,
            valid_matched=0,
            upper_tenth=0,
            distinct=0,
            peer_n=0,
            peer_confirmed=0,
        )
        for g in genes
    }
    for ref, ev_ref, ok in aa:
        by_level = [
            np.flatnonzero(~exclude & ok & (np.abs(ref - ref[i]) <= 0.5 + 1e-12)) for i in indices
        ]
        for mut, ev_mut, allowed in cc:
            for g, i, peers in zip(genes, indices, by_level):
                r = report[g]
                sign = signs[g]
                if not (sign and ok[i] and allowed[i] and sign * (mut[i] - ref[i]) >= 0.25 - 1e-12):
                    continue
                r["selected"] += 1
                gap = ev_mut[i] - ev_ref[i]
                gain = abs(gap) - abs(mt[i] - ev_ref[i])
                interaction = -sign * ((mt[i] - ev_mut[i]) - (wt[i] - ev_ref[i]))
                confirmed = sign * gap >= 0.25 - 1e-12
                closer = gain > 1e-12
                valid = confirmed and closer and interaction > 1e-12
                r["confirmed"] += int(confirmed)
                r["closer"] += int(closer and confirmed)
                r["positive"] += int(valid)
                r["within"] += int(valid and (mt[i] - ev_ref[i]) * gap >= 0)
                gaps = mut[peers] - ref[peers]
                p = peers[
                    allowed[peers]
                    & (np.abs(gaps - (mut[i] - ref[i])) <= 0.15 + 1e-12)
                    & (sign * gaps >= 0.25 - 1e-12)
                ]
                if len(p) < 20:
                    continue
                r["matched"] += 1
                r["valid_matched"] += int(valid)
                h = ev_mut[p] - ev_ref[p]
                pgain = np.abs(h) - np.abs(mt[p] - ev_ref[p])
                pi = -sign * ((mt[p] - ev_mut[p]) - (wt[p] - ev_ref[p]))
                r["peer_n"] += len(p)
                n = int((sign * h >= 0.25 - 1e-12).sum())
                r["peer_confirmed"] += n
                joint = ((pgain >= gain - 1e-12) & (pi >= interaction - 1e-12)).mean()
                good = (
                    valid
                    and joint <= 0.1
                    and gain > np.median(pgain)
                    and interaction > np.median(pi)
                )
                r["upper_tenth"] += int(good)
                r["distinct"] += int(good and n * 2 >= len(p))
    return list(report.values())


if __name__ == "__main__":
    files, src, out = map(Path, sys.argv[1:])
    rows = []
    for args in inputs(files, src):
        print(args[:2], flush=True)
        rows.extend(evaluate(*args))
        write(out, "held", rows)
