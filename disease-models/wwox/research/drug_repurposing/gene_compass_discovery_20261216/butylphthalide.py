"""Post-selection tests of transfer, overshoot, and possible compensation."""

import itertools
from collections import defaultdict
from pathlib import Path
import sys
import numpy as np
from timing import benchmarks
from transfer import wwox
from project import GUARDS, MODULES, OPTIONS, normalized, write, disease, gc, mc
import stability

TARGETS = "SLC32A1 PVALB KCNC1 KCNC2 GAD1 ATP1A2 NPTX2 NPY".split()
AXES = {
    "neuronal": MODULES["neuronal"],
    "interneuron": "GAD1 GAD2 DLX1 DLX2 LHX6 SOX6 ERBB4",
    "fast_spiking": "PVALB KCNC1 KCNC2 SYT2",
}


def omissions(arms):
    for skip in [None] + sum(arms, []):
        yield [[j for j in a if j != skip] for a in arms]


def axes(out, labels, v, arms, key):
    pool = dict(zip(labels, v))
    for which, genes in ({"raw": ""} | AXES).items():
        use = [g for g in genes.split() if g in pool]
        if len(use) * 2 < len(genes.split()):
            continue
        axis = np.median([pool[g] for g in use], axis=0) if use else 0
        y = pool["SLC32A1"] - axis
        vals = np.array([[y[arm].mean() for arm in indices] for indices in omissions(arms)])
        gap = vals[:, 1] - vals[:, 0]
        row = key | dict(
            axis=which,
            used=" ".join(use) or "-",
            gap=gap[0],
            gap_low=min(gap[1:]),
            gap_high=max(gap[1:]),
        )
        names = ["shift", "shift_low", "shift_high", "gain", "gain_low", "gain_high"]
        if len(arms) == 3:
            delta = vals[:, 2] - vals[:, 1]
            gain = np.abs(gap) - np.abs(gap + delta)
            row.update(
                dict(
                    zip(
                        names,
                        [
                            delta[0],
                            min(delta[1:]),
                            max(delta[1:]),
                            gain[0],
                            min(gain[1:]),
                            max(gain[1:]),
                        ],
                    )
                )
            )
        else:
            row.update({k: "NA" for k in names})
        out["axes"].append(row)


def guards(out, labels, v, arms, key):
    for g in GUARDS:
        if g not in labels:
            continue
        y = v[labels.index(g)]
        vals = np.array([[y[a].mean() for a in ii] for ii in omissions(arms)])
        gap = vals[:, 1] - vals[:, 0]
        delta = vals[:, 2] - vals[:, 1]
        flags = [stability.guard_drop(a, b, 0.25, 0.15) for a, b in zip(gap, delta)]
        out["guards"].append(
            key
            | dict(
                gene=g,
                gap=gap[0],
                shift=delta[0],
                residual=gap[0] + delta[0],
                flag=flags[0],
                omissions=len(flags) - 1,
                reproduce=flags[1:].count(flags[0]),
                omit_min=min(gap[1:] + delta[1:]),
                omit_max=max(gap[1:] + delta[1:]),
            )
        )


def matching(out, key, data, arms, ww, hold):
    a, b, c = arms
    train, ev = arms[:2], arms
    if hold:
        train = [[k for k in group if k != h] for h, group in zip(hold, arms[:2])]
        ev = [[hold[0]], [hold[1]], c]
    # Both selection floors are untreated. Freeze before testing.
    idx, v = normalized(data, "normalized", [train[0], [], train[1], []])
    baseline = [v[:, a].mean(1) for a in train]
    starts = {g: mc.Baseline.from_means(baseline[0][i], baseline[1][i]) for g, i in idx.items()}
    y = np.array([[v[:, a].mean(1) for a in aa] for aa in ([ev] if hold else omissions(ev))])
    gap = y[:, 1] - y[:, 0]
    shift = y[:, 2] - y[:, 1]
    gain = np.abs(gap) - np.abs(gap + shift)
    anchors = gc.directions("hip")
    for g in TARGETS:
        if not anchors[g] or g not in idx:
            continue
        sign = anchors[g]
        i = idx[g]
        oriented = -sign * shift
        pools = {}
        for name, refs in [("Wwox", ww), ("KA", starts)]:
            if g not in refs or sign * refs[g].gap < 0.25:
                pools[name] = []
                continue
            pools[name] = [
                idx[h]
                for h in idx
                if h not in anchors
                and h in refs
                and sign * refs[h].gap >= 0.25
                and abs(refs[h].level - refs[g].level) <= OPTIONS.level_window
                and abs(refs[h].gap - refs[g].gap) <= OPTIONS.gap_window
            ]
        pools["both"] = sorted(set(pools["Wwox"]) & set(pools["KA"]))
        for name, peers in pools.items():
            n = len(peers)
            row = key | dict(
                gene=g,
                sign=sign,
                held_out=",".join(map(str, hold)) if hold else "-",
                pool=name,
                wwox=ww[g].gap if g in ww else "NA",
                train=starts[g].gap,
                test=gap[0, i],
                shift=shift[0, i],
                gain=gain[0, i],
                min_gain=min(gain[:, i]),
                n=n,
            )
            if peers:
                excess = oriented[:, i] - np.median(oriented[:, peers], axis=1)
                advantage = gain[:, i] - np.median(gain[:, peers], axis=1)
                ge = (oriented[0, peers] >= oriented[0, i] - 1e-12).sum()
                row.update(
                    confirmed=(gap[0, peers] * sign >= 0.25).sum(),
                    ge=ge,
                    excess=excess[0],
                    min_excess=min(excess),
                    gain_excess=advantage[0],
                    min_gain_excess=min(advantage),
                    gain_ge=(gain[0, peers] >= gain[0, i] - 1e-12).sum(),
                )
            else:
                row.update(
                    {
                        k: "NA"
                        for k in "confirmed ge excess min_excess gain_excess min_gain_excess gain_ge".split()
                    }
                )
            passed = (
                n >= 20
                and gap[0, i] * sign >= 0.25
                and min(gain[:, i]) > 0
                and ge <= n / 10
                and excess[0] > 0
                and advantage[0] > 0
            )
            row["passes"] = int(passed)
            out["split" if hold else "pools"].append(row)


def run(files, src, folder):
    folder.mkdir(exist_ok=True, parents=True)
    out = defaultdict(list)
    ww = disease(files, 2)
    for name, check, data, arms, sex in wwox(files, src):
        if name in ["hippocampus", "cortex"]:
            idx, v = normalized(data, "normalized", [arms[0], [], arms[1], []])
            axes(out, list(idx), v, arms, dict(model=name, method="TPM"))

    def callback(geo, model, drug, arms, data, method):
        idx, v = normalized(data, "normalized", [arms[0], [], arms[1], []])
        key = dict(model=model, method=method)
        guards(out, list(idx), v, arms, key)
        if model == "KA":
            axes(out, list(idx), v, arms, key)
            matching(out, key, data, arms, ww, None)
            for pair in itertools.product(arms[0], arms[1]):
                matching(out, key, data, arms, ww, pair)

    benchmarks(src, None, callback)
    for k, data in out.items():
        write(folder, k, data)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
