"""Matched technical controls. No test of efficacy or population-level inference."""

from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import csv
import sys

import numpy as np

from plates import all_sources, design
from project import OPTIONS, gc, mc, write, checks
from transfer import wwox

SIGN = gc.directions("org")
PANEL = sorted(
    {g for c in gc.catalogue() if c["role"] == "harm_hypothesis" for g in c["genes"].split()}
)
assert len(PANEL) == 9
PAIRS = {
    "dge1": ("entinostat", ("3", "10"), "GAMT"),
    "dge2": ("pf-06463922", ("1", "10"), "ARFGEF1"),
}


def untreated(files, src):
    first = next(wwox(files, src))
    x = first[2]
    arms = first[3]
    assert list(map(len, arms)) == [2, 4]
    for j, k in enumerate([None] + sum(arms, [])):
        groups = [[i for i in arm if i != k] for arm in arms]
        refs = {}
        for g, v in x.items():
            a, b = [v[ii] for ii in groups]
            if min(a.mean(), b.mean()) >= 1:
                refs[g] = mc.Baseline.from_means(np.log2(1 + a).mean(), np.log2(1 + b).mean())
        yield f"omit{j}" if j else "full", refs


def match(idx, refs):
    zero = {"drug_shift": 0}
    controls = {
        g: zero for g in idx if g not in SIGN and g in refs and abs(refs[g].gap) >= 0.25 - 1e-12
    }
    for g in PANEL:
        if g not in refs or g not in idx:
            continue
        members = []
        score = mc.match(g, SIGN[g], zero, refs, controls, OPTIONS, members)
        if score["match_status"] != "matched":
            continue
        bounded = [idx[m["control"]] for m in members if m["within"]]
        nearest = [idx[m["control"]] for m in members[:100]]
        assert len(bounded) == score["bounded_n"] and len(nearest) == score["nearest_n"]
        yield g, np.array(bounded), np.array(nearest)


def assess_one(X, ids, refs, vehicle, sets):
    """Simultaneously score every disjoint triplet using this reference set."""
    trips = np.array(sets)
    d = X[:, trips]
    t = d.mean(2)
    c = X[:, vehicle]
    u = c.mean(1)[:, None]
    effect = t - u
    guard = effect[ids["NPTX2"]] >= -0.15 if "NPTX2" in ids else np.zeros(len(sets), bool)
    noalert = np.array([checks(effect[:, i], ids)["warnings"] == "-" for i in range(len(sets))])
    complete = np.array([checks(effect[:, i], ids)["uncovered"] == "-" for i in range(len(sets))])
    flags = np.zeros((len(PANEL), len(sets)), bool)
    eligible = np.zeros(len(PANEL), bool)
    for g, b, n in match(ids, refs):
        i = ids[g]
        selected = PANEL.index(g)
        eligible[selected] = True
        target = -SIGN[g] * effect[i]
        bg = -SIGN[g] * effect[b]
        rank = ((bg >= target) | np.isclose(bg, target, atol=1e-12, rtol=1e-12)).sum(0)
        passed = (
            (target >= 0.25)
            & (rank <= len(b) * 0.10)
            & (target > np.median(bg, axis=0))
            & (target > np.median(-SIGN[g] * effect[n], axis=0))
        )
        keep = np.where(passed)[0]
        if not len(keep):
            continue
        choose = np.r_[i, b]
        t0 = t[np.ix_(choose, keep)]
        u0 = u[choose, :]
        C = c[choose, :]
        D = d[choose][:, keep, :]
        variants = np.concatenate(
            [
                t0[:, :, None] - (u0 * len(vehicle) - C)[:, None, :] / (len(vehicle) - 1),
                (t0[:, :, None] * 3 - D) / 2 - u0[:, :, None],
            ],
            axis=2,
        )
        oriented = -SIGN[g] * variants
        floors = np.maximum(0, np.median(oriented[1:], axis=0))
        flags[selected, keep] = (oriented[0] > floors).all(1)
    return flags, eligible, guard, noalert, complete


def plate(arrays, wells):
    for method, genes, values in arrays:
        for norm in [method] if method == "CPM" else [method, "center"]:
            yield norm, genes, values[:, wells]


def score(arrays, wells, refs, vehicle, sets, return_all=False):
    results = {}
    for norm, genes, values in plate(arrays, wells):
        good = values[:, vehicle].mean(1) >= 1
        idx = {g: i for i, g in enumerate(np.array(genes)[good].tolist())}
        x = np.log2(1 + values[good])
        if norm == "center":
            x -= np.median(x, axis=0)
        results[norm] = assess_one(x, idx, refs, vehicle, sets)
    if return_all:
        return results
    return tuple(np.logical_and.reduce(arrays) for arrays in zip(*results.values()))


def read(folder, name):
    with open(folder / (name + ".tsv")) as f:
        return list(csv.DictReader(f, delimiter="\t"))


def validate(folder, plate_id, drug, conc, results):
    for method, (flags, eligible, guard, noalert, complete) in results.items():
        rows = read(folder, method + "_genes")
        for i, k in enumerate(conc):
            subset = [
                r
                for r in rows
                if r["drug"] == drug
                and r["control"] == plate_id
                and r["nominal_uM"] == k
                and r["gene"] in PANEL
            ]
            assert len(subset) == len(PANEL)
            for r in subset:
                j = PANEL.index(r["gene"])
                assert (r["match_status"] == "matched") == eligible[j]
                assert (r["durable_sign"] == "1" and abs(float(r["drug_shift"])) >= 0.25) == flags[
                    j, i
                ]


def run(files, src, out, stage):
    out.mkdir(exist_ok=True, parents=True)
    meta, samples, depth, arrays = all_sources(src, src / "ren")
    groups = {
        (d["plate"], d["drug"], d["nominal_uM"]): arms for d, arms in design(meta, samples, depth)
    }
    selection = list(untreated(files, src))
    rec = defaultdict(list)
    for plate_id, (drug, conc, target) in PAIRS.items():
        first = groups[plate_id, drug, conc[0]]
        second = groups[plate_id, drug, conc[1]]
        assert first[0] == second[0] and len(first[1]) == len(second[1]) == 3
        all_ids = first[0] + first[1] + second[1]
        assert len(set(all_ids)) == len(all_ids)
        n = len(first[0])
        base = list(range(n))
        exposed = [tuple(range(n, n + 3)), tuple(range(n + 3, n + 6))]
        if stage == "real":
            for key, refs in selection:
                actual = score(arrays, all_ids, refs, base, exposed, True)
                if key == "full":
                    validate(src / "run8", plate_id, drug, conc, actual)
                for norm, (flags, eligible, guard, noalert, complete) in actual.items():
                    for j, k in enumerate(conc):
                        rec["anchor_challenge"].append(
                            dict(
                                plate=plate_id,
                                drug=drug,
                                gene=target,
                                level=k,
                                norm=norm,
                                wwox=key,
                                matched=int(eligible[PANEL.index(target)]),
                                effect=int(flags[PANEL.index(target), j]),
                                NPTX2=int(guard[j]),
                                no_alert=int(noalert[j]),
                                complete=int(complete[j]),
                            )
                        )
            for method, genes, values in arrays:
                for k, drug_ids in zip(conc, [first[1], second[1]]):
                    inner = lambda i: (
                        samples[i][5] not in "AP" and samples[i][6:] not in ("01", "24")
                    )
                    for kind in ("all", "interior"):
                        c, d = [
                            [i for i in ii if kind == "all" or inner(i)]
                            for ii in (first[0], drug_ids)
                        ]
                        for gene in (target, "NPTX2"):
                            x = values[genes.index(gene)]
                            shift = (
                                "NA"
                                if min(len(c), len(d)) < 2 or x[c].mean() < 1
                                else (np.log2(1 + x[d]).mean() - np.log2(1 + x[c]).mean())
                            )
                            rec["geometry"].append(
                                dict(
                                    plate=plate_id,
                                    drug=drug,
                                    level=k,
                                    subset=kind,
                                    norm=method,
                                    gene=gene,
                                    ref=len(c),
                                    drug_n=len(d),
                                    shift=shift,
                                )
                            )
            continue
        assert stage == "placebo"
        tally = Counter()
        refs = selection[0][1]
        for j, chosen in enumerate(combinations(base, 6)):
            vehicle = sorted(set(base) - set(chosen))
            left = [c for c in combinations(chosen, 3) if chosen[0] in c]
            right = [tuple(sorted(set(chosen) - set(c))) for c in left]
            sets = left + right + exposed
            flags, eligible, guard, noalert, complete = score(arrays, all_ids, refs, vehicle, sets)
            for name, a, b in [
                ("vehicle", slice(0, 10), slice(10, 20)),
                ("observed", slice(20, 21), slice(21, 22)),
            ]:
                both = flags[:, a] & flags[:, b]
                ok = guard[a] & guard[b]
                safe = noalert[a] & noalert[b]
                covered = complete[a] & complete[b]
                for gene in PANEL + ["any"]:
                    p = both.any(0) if gene == "any" else both[PANEL.index(gene)]
                    active = eligible.any() if gene == "any" else eligible[PANEL.index(gene)]
                    counts = dict(
                        total=len(p),
                        assessable=len(p) * int(active),
                        opposition=p.sum(),
                        nptx_preserved=(p & ok).sum(),
                        no_alert=(p & safe).sum(),
                        full=(p & safe & covered).sum(),
                    )
                    for k, v in counts.items():
                        tally[(name, gene, k)] += int(v)
            if j % 100 == 0:
                print(plate_id, j, flush=True)
        for group in ("vehicle", "observed"):
            for gene in PANEL + ["any"]:
                rec["placebo_pairs"].append(
                    dict(
                        plate=plate_id,
                        contrast=group,
                        compound=drug,
                        gene=gene,
                        primary=int(gene == target),
                        **{k: tally[group, gene, k] for k in counts},
                    )
                )
        assert tally["vehicle", "any", "total"] == (4620 if plate_id == "dge1" else 9240)
    for k, v in rec.items():
        write(out, k, v)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:4]), sys.argv[4])
