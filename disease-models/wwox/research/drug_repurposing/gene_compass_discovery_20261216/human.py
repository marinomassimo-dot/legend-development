"""Independent negative and positive challenges with human neuronal datasets."""

import csv
import gzip
import sys
import math
from collections import defaultdict, Counter
from pathlib import Path
from statistics import median

import numpy as np
from plates import names, selection
from transfer import wwox
from project import OPTIONS, MODULES, assess, gc, mc, write, checks, normalized
from inputs import metadata
import stability

WATCH = "ARC EGR1 NPTX2 ARFGEF1 GAMT SLC16A7 NPY".split()
IDENTITY = "SATB2 NEUROD6 NFIB ARHGAP33".split()
PANEL = (MODULES["neuronal"] + " " + MODULES["synapse"]).split() + IDENTITY


def neural_drug(src, refs, out):
    # The author table can be sparse. Read by explicit well, never positional blocks.
    counts = defaultdict(lambda: np.zeros((2, 68)))
    mapping = {}
    genes = defaultdict(set)
    wells = {}
    levels = {}
    totals = defaultdict(float)
    sparse = Counter()
    with gzip.open(src / "GSE292759_counts_entrectinib_ngn2.csv.gz", "rt") as fp:
        rows = csv.reader(fp)
        next(rows)
        for _, w, t, d, ens, g, count, tpm in rows:
            i = wells.setdefault(w, len(wells))
            level = float(d or 0)
            assert levels.setdefault(i, level) == level
            totals[i] += float(tpm)
            sparse[i] += 1
            if g in ("", "NA"):
                continue
            g = g.upper()
            genes[g].add(ens)
            counts[g][0, i] += float(count)
            counts[g][1, i] += float(tpm)
    for w, i in wells.items():
        out["depth"].append(
            dict(
                well=w,
                nominal_uM=levels[i],
                reported_entries=sparse[i],
                total_TPM=totals[i],
                annotated_counts=sum(v[0, i] for v in counts.values()),
            )
        )
    assert len(metadata(src / "GSE292759_series_matrix.txt.gz")) == len(wells) == 68
    assert Counter(levels.values())[0] == 28 and len(set(levels.values())) == 11
    with gzip.open(src / "GSE292759_fold_changes_entrectinib_ngn2.csv.gz", "rt") as fp:
        for r in csv.DictReader(fp):
            g = r["hgnc_symbol"].upper()
            if g not in WATCH or len(genes[g]) != 1:
                continue
            mapping[float(r["compound_concentration"]), g] = (
                r["log2_fold_change"],
                r["q_value"],
                r["is_shrunk"],
            )
    all_ref = [i for i in levels if not levels[i]]
    strategies = {
        "all": all_ref,
        "same_rows": [i for w, i in wells.items() if not levels[i] and w[0] in "EF"],
    }
    strategies.update(
        {f"column{col}": [i for w, i in wells.items() if w[1:] == str(col)] for col in [2, 23]}
    )
    for j, mode in enumerate(["counts", "TPM"]):
        data = {g: z[j] for g, z in counts.items()}
        for lab, ref in strategies.items():
            idx, x = normalized(data, mode, [ref, []])
            for conc in sorted(set(levels.values()) - {0}):
                drug = [i for w, i in wells.items() if levels[i] == conc]
                assert len(drug) == 4
                key = dict(
                    study="GSE292759",
                    drug="entrectinib",
                    cell="NGN2",
                    time="72h",
                    control=lab,
                    context="org",
                    norm=mode,
                    nominal_uM=conc,
                )
                if lab in ("all", "same_rows") and mode == "counts":
                    assess(idx, x, [ref, drug], "org", refs, key, out)
                for g in WATCH:
                    author = mapping.get((conc, g), ("NA",) * 3)
                    z = dict(shift="NA", row_E="NA", row_F="NA", first="NA", second="NA")
                    z.update(detection_floor="NA", detection_by_arm="NA", sparse_vehicle_arms="NA")
                    if g in idx:
                        v = x[idx[g]]
                        support = stability.detection(
                            v, [{"reference_vehicle": ref, "reference_drug": drug}], 1.0
                        )
                        z.update(support)
                        z["shift"] = v[drug].mean() - v[ref].mean()
                        for row in "EF":
                            arm = [i for w, i in wells.items() if i in drug and w[0] == row]
                            base = [i for w, i in wells.items() if i in ref and w[0] == row]
                            z["row_" + row] = v[arm].mean() - v[base].mean()
                        for half in [True, False]:
                            arm = [
                                i
                                for w, i in wells.items()
                                if i in drug and (int(w[1:]) < 13) == half
                            ]
                            z["first" if half else "second"] = v[arm].mean() - v[ref].mean()
                    out["layout"].append(
                        key
                        | dict(
                            gene=g,
                            n_ref=len(ref),
                            n_drug=len(drug),
                            author_lfc=author[0],
                            author_q=author[1],
                            shrunk=author[2],
                        )
                        | z
                    )


def data_tables(src):
    lookup = names(src)
    ids = {}
    with gzip.open(src / "Homo_sapiens.gene_info.gz", "rt") as info:
        for line in info:
            z = line.split("\t")
            ids[z[1]] = z[2].upper()
    for name in sorted(src.glob("GSE172544_*DESeq2*.csv.gz")):
        tag = (
            name.name[10:].split("_DESeq2")[0]
            if "iPSC" in name.name
            else name.name.split("DESeq2_")[1].split(".")[0]
        )
        d = defaultdict(list)
        with gzip.open(name, "rt", encoding="utf-8-sig") as srcfile:
            rd = csv.reader(srcfile)
            next(rd)
            for record in rd:
                k = record[0]
                g = (
                    lookup.get(k.split(".")[0])
                    if tag == "iPSC_2"
                    else ids.get(k)
                    if tag == "iPSC_3"
                    else k.upper()
                )
                if not g or record[1] in ("", "NA") or record[2] in ("", "NA"):
                    continue
                if float(record[1]) >= 1 and math.isfinite(float(record[2])):
                    d[g].append((float(record[2]), record[-1]))
        yield tag, {g: rows[0] for g, rows in d.items() if len(rows) == 1}


def positive(files, src, refs, out):
    org = next(wwox(files, src))
    anchor = gc.directions("org")
    chosen = []
    for g in PANEL:
        h = refs[g].gap if g in refs else None
        m = "NA"
        if h is not None:
            v = np.log2(org[2][g] + 1)
            wt, ko = org[3]
            m = max(
                v[[i for i in ko if i != j]].mean() - v[[i for i in wt if i != j]].mean()
                for j in wt + ko
            )
            if h <= -0.25 and m < 0:
                chosen.append(g)
        out["anchor"].append(
            dict(gene=g, gap=h if h is not None else "NA", max_gap=m, included=int(g in chosen))
        )
    excluded = set(PANEL + WATCH) | set(anchor)
    for tag, values in data_tables(src):
        signs = (1, -1) if tag == "DMSO_GE" else (1,)
        for orientation in signs:
            effect = {g: orientation * y[0] for g, y in values.items()}
            labels = list(effect)
            idx = {g: i for i, g in enumerate(labels)}
            checks_agg = checks(np.asarray(list(effect.values())), idx)
            pool = {
                g: dict(drug_shift=z)
                for g, z in effect.items()
                if g not in excluded and g in refs and abs(refs[g].gap) >= 0.25
            }
            key = dict(line=tag, orientation=orientation)
            raw = []
            bounds = []
            nearest = []
            for g in WATCH + PANEL:
                gap = refs[g].gap if g in refs else None
                sign = anchor.get(g, 0) if g in WATCH else -1 if g in chosen else 0
                res = mc.empty("not_selected")
                if g in chosen and g in effect:
                    raw.append(effect[g])
                if sign and g in effect and gap is not None:
                    res = mc.match(g, sign, dict(drug_shift=effect[g]), refs, pool, OPTIONS, None)
                    if g in chosen and res["match_status"] == "matched":
                        bounds.append(effect[g] - res["bounded_oriented_median"])
                        nearest.append(effect[g] - res["nearest_oriented_median"])
                out["maturation"].append(
                    key
                    | dict(
                        gene=g,
                        chosen=int(g in chosen),
                        wwox_gap=gap if gap is not None else "NA",
                        lfc=effect.get(g, "NA"),
                        author_adj=values.get(g, ("NA", "NA"))[1],
                        **{
                            k: res[k]
                            for k in (
                                "match_status",
                                "bounded_n",
                                "bounded_oriented_median",
                                "bounded_oriented_ge",
                                "nearest_oriented_median",
                            )
                        },
                    )
                )
            out["maturation_check"].append(
                key
                | dict(
                    n_genes=len(effect),
                    panel=len(chosen),
                    measured=len(raw),
                    n_matched=len(bounds),
                    median=median(raw) if raw else "NA",
                    relative=median(bounds) if bounds else "NA",
                    nearest=median(nearest) if nearest else "NA",
                )
                | checks_agg
            )
    assert len(out["maturation_check"]) == 7


def run(files, src, folder):
    folder.mkdir(exist_ok=True, parents=True)
    out = defaultdict(list)
    refs = selection(files, src)
    positive(files, src, refs, out)
    neural_drug(src, refs, out)
    for k, data in out.items():
        write(folder, k, data)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
