"""Descriptive joint RNA analysis. Usage: python3 -B replay.py /path/to/files"""
from pathlib import Path
import csv
import gzip
import hashlib
import math
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ganaxolone_20261123"))
from analyze import assigned_nuclei, tsv

ARMS = ("ctrl", "ko")
TARGETS = ["Slc1a2", "Slc7a11"]
MARKERS = "Aqp4 Aldh1l1 Glul Slc1a3 Sox10 Olig2".split()


def inputs(cache, extra=()):
    features = list(dict.fromkeys(TARGETS + MARKERS + list(extra)))
    folder = cache / "geo/GSE158684"
    with (HERE.parent / "continuous_compounds/creatine/inputs.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["filename"].startswith("GSE158684"):
                assert hashlib.sha256((folder / r["filename"]).read_bytes()).hexdigest() == r["sha256"]
    groups = {}
    pooled = {}
    for label, drop in [("exclude", ["Slc1a2"]), ("reference", [])]:
        for arm, kind, depth, g in assigned_nuclei(cache, [], [], features,
                                                 exclude_markers=drop):
            if kind == "astro":
                groups[label, arm] = (depth, g)
    for arm in ARMS:
        prefix = f"GSE158684_{arm}_filtered_"
        with gzip.open(folder / (prefix+"features.tsv.gz"), "rt") as f:
            names = [line.split("\t")[1] for line in f]
        with gzip.open(folder / (prefix+"matrix.mtx.gz"), "rt") as f:
            n = int(next(line for line in f if not line.startswith("%")).split()[1])
            matrix = np.fromstring(f.read(), dtype=np.int64, sep=" ").reshape(-1, 3)
        depth = np.bincount(matrix[:, 1]-1, weights=matrix[:, 2], minlength=n)
        g = {}
        for gene in features:
            assert names.count(gene) == 1
            m = matrix[matrix[:, 0] == names.index(gene)+1]
            g[gene] = np.bincount(m[:, 1]-1, weights=m[:, 2], minlength=n)
        pooled[arm] = (depth, g)
        for label, mask in [
            ("both", (g["Aqp4"] > 0) & (g["Aldh1l1"] > 0)),
            ("alt", (g["Glul"] > 0) & (g["Slc1a3"] > 0) &
             (g["Sox10"] == 0) & (g["Olig2"] == 0)),
        ]:
            mask &= depth >= 500
            groups[label, arm] = depth[mask], {k: v[mask] for k, v in g.items()}
    return groups, pooled


def metrics(depth, g, mode, target):
    bins = np.floor(np.log2(depth/500) * (2 if mode == "fine" else 1)).astype(int)
    markers = (g["Aqp4"] > 0).astype(int) + (g["Aldh1l1"] > 0).astype(int)
    strata = 10*bins + (0 if mode == "depth" else markers)
    x, y = g["Slc1a2"], g[target]
    # A sensitivity check uses a common denominator within each depth bin.
    score = x if mode == "counts" else 1e6*x/depth
    p = [1-math.prod((n-500-i)/(n-i) for i in range(k)) if k <= n-500 else 1.
         for n, k in zip(map(int, depth), map(int, y))]
    return strata, score, y, 1e6*y/depth, np.array(p)


def analyze(groups, target="Slc7a11"):
    rows, overlap = [], []
    for label in ("exclude", "alt", "both", "reference"):
        for mode in ("primary", "fine", "depth", "counts"):
            ctrl, ko = [metrics(*groups[label, a], mode, target) for a in ARMS]
            shared = sorted(set(ctrl[0]) & set(ko[0]))
            # Equal stratum composition across genotype pools.
            weights = {k: min(int((p[0] == k).sum()) for p in (ctrl, ko)) for k in shared}
            cap = np.percentile(np.concatenate([ctrl[3], ko[3]]), 95)
            sc, xc = ctrl[:2]
            cw = np.array([weights.get(k, 0) / (sc == k).sum() for k in sc])
            for q in ([.5, 1/3, 2/3] if mode == "primary" else [.5]):
                order = np.argsort(xc)
                cut = xc[order[np.searchsorted(np.cumsum(cw[order]), q*cw.sum())]]
                if mode == "counts":
                    # Use a fixed control median of raw counts separately in each bin.
                    cuts = {k: np.median(xc[sc == k]) for k in shared}
                else:
                    cuts = {k: cut for k in shared}
                grouped = {}
                for arm, (s, x, y, cpm, p) in zip(ARMS, (ctrl, ko)):
                    high = x >= np.array([cuts.get(k, np.inf) for k in s])
                    for upper in (False, True):
                        grouped[arm, upper] = {k: (s == k) & (high == upper) for k in shared}
                    # Excess joint non-detection relative to the product of marginals
                    # in each stratum. This is not a test of biological independence.
                    values = []
                    for k in shared:
                        h, miss = high[s == k], y[s == k] == 0
                        values.append([h.mean(), miss.mean(), (h & miss).mean(), h.mean()*miss.mean()])
                    res = np.average(values, axis=0, weights=list(weights.values()))*100
                    meta = [label, mode, round(q, 4), round(cut, 3) if mode != "counts" else "local"]
                    overlap.append([*meta, arm, len(y), sum(weights.values()),
                                    *np.round([*res, res[2]-res[3]], 4)])
                # Same support and weights across both bands AND both genotypes.
                counts = {k: min(int(m[k].sum()) for m in grouped.values()) for k in shared}
                keys = [k for k in shared if counts[k]]
                if not keys:
                    raise ValueError(f"No common support: {meta}")
                for arm, (s, x, y, cpm, p) in zip(ARMS, (ctrl, ko)):
                    for upper in (False, True):
                        mm = [grouped[arm, upper][k] for k in keys]
                        use = np.logical_or.reduce(mm)
                        vals = np.array([cpm, 100*(y > 0), 100*p, np.minimum(cpm, cap)])
                        # Post hoc sensitivity, keeping strata and cutoffs fixed.
                        w = np.zeros(len(y))
                        leave = []
                        for k, m in zip(keys, mm):
                            weight = counts[k] / sum(counts.values())
                            w[m] = weight / m.sum()
                            if m.sum() > 1:
                                leave.extend(weight * (cpm[m].mean()-cpm[m]) / (m.sum()-1))
                        result = np.average([vals[:, m].mean(axis=1) for m in mm],
                                            axis=0, weights=[counts[k] for k in keys])
                        assert np.isclose(w.sum(), 1) and np.isclose(w @ cpm, result[0])
                        peak = np.max(w*cpm)
                        influence = [peak, min(leave, default=0), max(leave, default=0)]
                        rows.append([*meta, arm, "high" if upper else "low", len(keys),
                                     sum(counts.values()), int(use.sum()), int(y[use].sum()),
                                     int((y[use] > 0).sum()), *np.round(result, 4), *np.round(influence, 4)])
    return rows, overlap


if __name__ == "__main__":
    bands, joint = analyze(inputs(Path(sys.argv[1]))[0])
    key = "selector mode quantile cut arm "
    tsv(HERE/"bands.tsv", (key+"Slc1a2_band strata common_weight nuclei Slc7a11_UMI "
                           "Slc7a11_detected Slc7a11_CPM detected_pct expected500_pct capped_CPM max_contribution omit_min_change omit_max_change").split(), bands)
    tsv(HERE/"joint.tsv", (key+"nuclei common_weight high_pct undetected_pct joint_pct "
                           "product_pct excess_pp").split(), joint)
