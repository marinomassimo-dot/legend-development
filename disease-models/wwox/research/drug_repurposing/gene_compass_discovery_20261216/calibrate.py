"""Independent positive comparator and disease-side limits of an otherwise complete assay."""

import csv
import gzip
import sys
import tarfile
from pathlib import Path
from collections import defaultdict
import numpy as np
from inputs import metadata, aggregate
from project import assess, checks, mc, normalized, write, ROUTES, gc, OPTIONS, MODULES
from transfer import symbols, wwox
from glia import axes
import stability
import preflight


def jimpy(src, files):
    lookup = symbols(files)
    sets = [metadata(src / f"GSE277705-GPL{p}_series_matrix.txt.gz") for p in (21103, 24247)]
    rows = sets[0] + sets[1]
    ix = {m["geo_accession"]: i for i, m in enumerate(rows)}
    assert len(ix) == 57
    data = defaultdict(lambda: np.zeros(len(ix)))
    seen = set()
    with tarfile.open(src / "GSE277705_RAW.tar") as arch:
        for obj in arch:
            i = ix[obj.name.split("_")[0]]
            assert i not in seen and obj.name in rows[i]["supplementary_file_1"]
            seen.add(i)
            age, group = rows[i]["treatment"].split(", ")
            if group.endswith("Diet"):
                flag = "2bact" in obj.name.lower()
                assert (flag != (group == "2BAct Diet")) == (
                    age == "P7" and rows[i]["genotype"] == "Jimpy"
                )
            if age == "P7":
                continue
            with gzip.open(arch.extractfile(obj), "rt") as f:
                assert next(f).strip() == "Gene\tCounts"
                for line in f:
                    label, v = line.split()
                    if label in lookup:
                        data[lookup[label]][i] += int(v)
    assert len(seen) == 57
    for drug, age, expected in [
        ("2BAct", "P14", [3, 3, 3, 4]),
        ("2BAct", "P19", [3, 3, 4, 3]),
        ("genetic_control", "P19", [4] * 4),
    ]:
        keys = (
            ["Control Diet", "2BAct Diet"]
            if drug == "2BAct"
            else ["olig2-Cre neg.", "olig2-Cre pos."]
        )
        arms = [
            [
                i
                for i, m in enumerate(rows)
                if m["genotype"].split()[0] == k and m["treatment"] == f"{age}, {b}"
            ]
            for k in ("WT", "Jimpy")
            for b in keys
        ]
        assert list(map(len, arms)) == expected, arms
        yield "GSE277705", drug, "Jimpy brain", age, keys[0], rows, data, arms


def bryo(src):
    meta = metadata(src / "GSE280579_series_matrix.txt.gz")
    descriptions = {m["description"]: m for m in meta}
    with gzip.open(src / "GSE280579_readcount_genename.tsv.gz", "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        header = next(rd)
        assert header[28] == "gene_name"
        names = header[1:28]
        rows = [descriptions[n] for n in names]
        assert set(names) == set(descriptions) and len(rows) == 27
        raw = list(rd)
    data = aggregate([r[28] for r in raw], [r[1:28] for r in raw])
    for group, exp, before, after in [
        ("NT", 2, "NT{}_R2", "Bryo_{}"),
        ("IL4", 2, "IL4_{}", "IL4Bryo{}"),
        ("LPS", 1, "LPS{}", "LPSBryo{}"),
        ("LPS_IFNg", 1, "LPSIFNY{}", "LIB{}"),
    ]:
        arms = [[names.index(p.format(n)) for n in range(1, 4)] for p in [before, after]]
        assert all(f"Exp{exp}" in rows[i]["title"] for i in sum(arms, []))
        assert all(("Bryo" in rows[i]["title"]) == bool(k) for k, ii in enumerate(arms) for i in ii)
        yield "GSE280579", "bryostatin-1", "mixed glia", "24h", group, rows, data, arms


def baseline(idx, x, arms):
    f, g = [x[:, ii].mean(axis=1) for ii in arms]
    return {gene: mc.Baseline.from_means(f[i], g[i]) for gene, i in idx.items()}


def stress(tag, idx, x, a, b, out):
    gs = MODULES["ISR"].split()
    valid = [g for g in gs if g in idx]
    if not valid:
        return
    m = x[[idx[g] for g in valid]].mean(0)

    def change(drop):
        return m[[i for i in b if i != drop]].mean() - m[[i for i in a if i != drop]].mean()

    loo = [change(j) for j in a + b]
    out["stress"].append(
        dict(
            assay=tag,
            n=f"{len(a)}/{len(b)}",
            genes=" ".join(valid),
            coverage=f"{len(valid)}/{len(gs)}",
            change=change(None),
            lo=min(loo),
            hi=max(loo),
        )
    )


def ceiling(files, src, out):
    refs = {}
    for number, (model, _, data, groups, _) in enumerate(wwox(files, src)):
        if number > 2:
            break
        ctx = ["org", "ctx", "hip"][number]
        anchor = gc.directions(ctx)
        for drop in [None] + sum(groups, []):
            arms = [[i for i in ii if i != drop] for ii in groups]
            idx, x = normalized(data, "input", [arms[0], [], arms[1], []])
            base = baseline(idx, x, arms)
            if drop is None:
                refs[ctx] = base
                stress(model, idx, x, *arms, out)
            controls = {
                g: {"drug_shift": 0.0}
                for g, b in base.items()
                if g not in anchor and abs(b.gap) >= 0.25 - 1e-12
            }
            flags = checks(np.zeros(len(idx)), idx)
            missing = [] if flags["uncovered"] == "-" else flags["uncovered"].split()
            for route, (core, support) in ROUTES.items():
                details = {}
                key = dict(
                    context=ctx,
                    route=route,
                    dropped_column="none" if drop is None else drop,
                    ref_n=len(arms[0]),
                    mut_n=len(arms[1]),
                )
                for g in (core + " " + support).split():
                    info = (
                        mc.match(g, anchor[g], {"drug_shift": 0.0}, base, controls, OPTIONS, [])
                        if g in base
                        else mc.empty("missing")
                    )
                    diagnostic = preflight.overlap(g, anchor, base, OPTIONS)
                    if g in base:
                        assert diagnostic["match_status"] == info["match_status"]
                        assert diagnostic["bounded"] == info["bounded_n"]
                    out["overlap"].append(key | diagnostic)
                    details[g] = dict(
                        direction=anchor[g],
                        measured=g in base,
                        baseline=base[g].gap if g in base else None,
                        match_status=info["match_status"],
                    )
                    out["peers"].append(
                        key
                        | dict(
                            gene=g,
                            direction=anchor[g],
                            gap=base[g].gap if g in base else "NA",
                            matched=info["bounded_n"],
                            status=info["match_status"],
                        )
                    )
                audit = stability.route_capacity(core.split(), support.split(), details, [])
                out["ceiling"].append(
                    key | audit | dict(untreated_guard_gaps=" ".join(missing) or "-")
                )
    return refs


def run(files, src, out):
    out.mkdir(parents=True, exist_ok=True)
    rec = defaultdict(list)
    refs = ceiling(files, src, rec)
    for study, drug, cell, age, ctrl, rows, data, arms in [*jimpy(src, files), *bryo(src)]:
        key = dict(study=study, drug=drug, cell=cell, time=age, control=ctrl, context="ctx")
        for label, ii in zip(["W0", "W1", "M0", "M1"], arms):
            rec["units"].append(
                key | dict(arm=label, n=len(ii), geo=" ".join(rows[i]["geo_accession"] for i in ii))
            )
        # Restrict to included columns only, so excluded stages never enter CPM calculations.
        indices = sum(arms, [])
        indices_map = {j: i for i, j in enumerate(indices)}
        arms = [[indices_map[j] for j in ii] for ii in arms]
        idx, x = normalized({g: v[indices] for g, v in data.items()}, "counts", arms)
        for norm, y in [("CPM", x), ("center", x - np.median(x, axis=0))]:
            assess(idx, y, arms, "ctx", refs["ctx"], key | dict(norm=norm), rec)
        name = drug + "_" + age + "_" + ctrl
        axes(name, idx, x, arms, "four" if len(arms) == 4 else "reference", rec)
        if len(arms) == 4:
            stress(name + "_gap", idx, x, arms[0], arms[2], rec)
            stress(name + "_shift", idx, x, arms[2], arms[3], rec)
    for name, rows in rec.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
