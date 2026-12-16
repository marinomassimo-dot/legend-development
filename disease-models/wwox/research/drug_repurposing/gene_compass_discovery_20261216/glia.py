"""Independent lineage and state axes for the initially selected drug signals and new preparations."""

import csv
import gzip
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from stages import experiments
from transfer import symbols, wwox, hdac
from project import DRUG, write, normalized
from bulk_lineage import CORE, AXES
import marker_axes as ma

sys.path.append(str(DRUG / "continuous_compounds/metformin"))
import replay_paired_geo as pairs

TESTED = CORE.split() + ["CMTM5", "MOG", "MOBP", "SLC16A1", "KCNJ10", "ATP1A2", "PSENEN", "ACACA"]
PANELS = {"core": CORE.split()} | {g: [g] for g in TESTED}
MARKERS = set(TESTED + " ".join(AXES.values()).split())


def axes(tag, idx, x, arms, mode, records, blocks=None):
    """Call the installed scientific skill on actual data. Omit whole units."""
    labels = [str(i) for i in range(x.shape[1])]
    columns = {z: int(z) for z in labels}
    mapping = [
        (str(i), str(blocks[i] if blocks else i), a)
        for a, ii in zip(ma.GROUPS[mode], arms)
        for i in ii
    ]
    data = {g: x[idx[g]] for g in MARKERS if g in idx}
    for panel, genes in PANELS.items():
        sets = ma.panels(genes, AXES["lineage"].split(), AXES["late"].split())
        for row in ma.audit(data, columns, mapping, mode, sets):
            schema = [
                "target_coverage",
                "target_used",
                "axis",
                "axis_coverage",
                "axis_used",
                "status",
                "valid_omissions",
                "invalid_omissions",
            ]
            schema += [
                k + t
                for k in (
                    "baseline",
                    "drug_shift",
                    "reference_shift",
                    "distance_gain",
                    "interaction",
                )
                for t in ("", "_lo", "_hi")
            ]
            records["markers"].append(
                dict(
                    assay=tag,
                    mode=mode,
                    n="/".join(map(str, map(len, arms))),
                    target=panel,
                    **{k: row.get(k, "NA") for k in schema},
                )
            )


def validate(files, src, records):
    for n, drug, cell, time, control, context, scale, samples, arms, data in experiments(
        src, symbols(files)
    ):
        if n not in (134460, 134467):
            break
        idx, x = normalized(data, scale, arms)
        axes(drug + "_" + time, idx, x, arms, "reference", records)
    samples, arms, data = hdac(files, src)
    idx, x = normalized(data, "counts", arms)
    axes("E6R", idx, x, arms, "four", records)
    for name, check, data, arms, sex in wwox(files, src):
        if check == "original":
            idx, x = normalized(data, "normalized", [arms[0], [], arms[1], []])
            axes(name, idx, x, arms, "baseline", records)


def metformin(src, records):
    titles, groups, missing = pairs.read_pairs(src / "GSE247159_series_matrix.txt.gz")
    assert sum(map(len, groups.values())) == 14 and sum(missing.values()) == 1
    book = src / "GSE247159_Metformin_Raw_Readcounts.xlsx"
    rows = pairs.worksheet_rows(book)
    order = [s.split("_", 1)[1] for s in next(rows)[1:]]
    assert sorted(order) == sorted(titles) and len(set(order)) == 29
    ii = [order.index(t) for t in titles]
    data = defaultdict(float)
    for gene, symbol, *values in rows:
        assert gene.startswith("ENSG") and len(values) == len(titles)
        data[symbol.upper()] += np.array([int(values[i]) for i in ii], float)
    donors = [name.split("_")[0] for name in titles]
    values = np.stack(list(data.values()))
    gm = values[values.min(1) > 0]
    ratios = np.log2(gm)
    den = 2 ** np.median(ratios - ratios.mean(1)[:, None], axis=0)
    for scale, mat in (("CPM", values * 1e6 / values.sum(0)), ("ratio", values / den)):
        log = np.log2(1 + mat)
        which = {g: i for i, g in enumerate(data)}
        for (age, frac), matched in sorted(groups.items()):
            arms = list(map(list, zip(*matched)))
            idx = {g: i for g, i in which.items() if mat[i, arms[0]].mean() >= 1}
            axes(f"MET_{age}_{frac}_{scale}", idx, log, arms, "reference", records, donors)
        for age in ["Ped", "Adult"]:
            both = {f: {donors[i]: (i, j) for i, j in groups[age, f]} for f in ("Aneg", "Apos")}
            common = sorted(set.intersection(*map(set, both.values())))
            for label, genes in PANELS.items():
                if not set(genes) <= set(which):
                    continue
                z = np.median([log[which[g]] for g in genes], axis=0)
                changes = []
                for f in ["Aneg", "Apos"]:
                    changes.append(np.array([z[both[f][d][1]] - z[both[f][d][0]] for d in common]))
                d = changes[0] - changes[1]
                rest = [np.delete(d, i).mean() for i in range(len(d))]
                records["within_donor"].append(
                    dict(
                        age=age,
                        method=scale,
                        target=label,
                        n=len(d),
                        negative_fraction=changes[0].mean(),
                        positive_fraction=changes[1].mean(),
                        neg_minus_pos=d.mean(),
                        positive_differences=int((d > 0).sum()),
                        omit_low=min(rest, default="NA"),
                        omit_high=max(rest, default="NA"),
                    )
                )


def counts_for_species(src, species, records):
    import h5py

    human = species == "human"
    with gzip.open(src / f"GSE282369_chi_{species}.csv.gz", "rt") as f:
        cells = list(csv.DictReader(f))
    panels = ["all", "OPC", "COP", "CYP", "Oligo"] if human else ["Oligo", "Astrocyte"]
    pools = ["ddH2O_A", "ddH2O_B", "Metformin_A", "Metformin_B", "Metformin_C"]
    matrices = defaultdict(list)
    sizes = defaultdict(list)
    for j, k in enumerate(pools):
        rows = [r for r in cells if r["Sample"] == k]
        gsm = f"GSM{(8642090 if human else 8642085) + j}"
        suffix = "raw" if human and k in ("Metformin_A", "ddH2O_A") else "filtered"
        path = src / (
            gsm + "_" + ("human_" if human else "") + k + f"_{suffix}_feature_bc_matrix.h5"
        )
        with h5py.File(path) as f:
            a = f["matrix"]
            assert set(a["features"]["genome"][:]) == ({b"GRCh38"} if human else {b"mm10"})
            names = [v.decode().upper() for v in a["features"]["name"][:]]
            if j == 0:
                genes = names
            assert names == genes
            labels = {b.decode(): i for i, b in enumerate(a["barcodes"][:])}
            val = a["data"][:].astype(np.int64)
            ix = a["indices"][:]
            ptr = a["indptr"][:]
        assert len({r["Barcode"] for r in rows}) == len(rows) > 0
        total = np.diff(np.r_[0, np.cumsum(val)][ptr])
        assert all(total[labels[r["Barcode"]]] == float(r["sum"]) for r in rows)
        # Match by sample and barcode and validate library sums. Never classify by sequence alone.
        mapped = np.array([labels[r["Barcode"]] for r in rows])
        categories = [r["paper_annot"].split("_")[1] if human else r["CellType"] for r in rows]
        for panel in panels:
            subset = mapped[[panel == "all" or c == panel for c in categories]]
            sizes[panel].append(len(subset))
            col = np.zeros(len(names), dtype=np.int64)
            for i in subset:
                sl = slice(ptr[i], ptr[i + 1])
                col[ix[sl]] += val[sl]
            assert col.sum() == total[subset].sum()
            matrices[panel].append(col)
            records["coverage"].append(
                dict(
                    species=species,
                    pool=k,
                    geo=gsm,
                    source=suffix,
                    cells=len(rows),
                    stage=panel,
                    n=len(subset),
                    umi=int(col.sum()),
                    chip=rows[0]["chip"],
                    all_sums_verified=1,
                )
            )
    return {p: dict(zip_genes(genes, np.stack(matrices[p], axis=1))) for p in panels}, sizes


def zip_genes(names, mat):
    out = defaultdict(float)
    for i, name in enumerate(names):
        out[name] += mat[i]
    return out


def chimeras(src, records):
    # Chip numbering differs by species. Partition is identical.
    for species in ["human", "mouse"]:
        data, sizes = counts_for_species(src, species, records)
        complete = [p for p in data if min(sizes[p]) >= 10]
        if species == "human":
            shared = [p for p in complete if p != "all"]
            assert set(shared) == {"COP", "Oligo"}
            norm = [np.stack(list(data[p].values())) for p in shared]
            data["balanced"] = dict(
                zip(data["all"], np.mean([a * 1e6 / a.sum(0) for a in norm], axis=0))
            )
            complete.append("balanced")
        for p in complete:
            for chip, arms in [
                ("all", [[0, 1], [2, 3, 4]]),
                ("A", [[0], [3]]),
                ("B", [[1], [2, 4]]),
            ]:
                idx, x = normalized(data[p], "counts", arms)
                tag = f"MET_{species}_{p}_{chip}"
                axes(tag, idx, x, arms, "reference", records)
                if chip == "all":
                    y = x - np.median(x, axis=0)
                    axes(tag + "_center", idx, y, arms, "reference", records)


def run(files, src, out):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    validate(files, src, records)
    metformin(src, records)
    chimeras(src, records)
    for name, rows in records.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
