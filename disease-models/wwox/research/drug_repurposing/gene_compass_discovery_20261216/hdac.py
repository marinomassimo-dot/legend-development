"""Conditional HDAC comparisons. Keep a marker pair separate from a complete process."""

import csv
import gzip
import sys
import tarfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from project import normalized, assess, disease, write, checks, summarize_matrix
from plates import names, selection
from transfer import symbols
from stages import public, align, matrix
from extension import three

PAIR = [
    "GAMT",
    "NPTX2",
    "ARFGEF1",
    "SLC6A8",
    "GATM",
    "ARC",
    "EGR1",
    "SLC16A7",
    "ATP1A2",
    "SLC32A1",
    "KCNC1",
    "GAD1",
]


def neurons(src):
    lookup = {}
    with gzip.open(src / "Mus_musculus.gene_info.gz", "rt") as f:
        assert next(f).startswith("#tax_id")
        for ln in f:
            sp, ident, g = ln.split("\t", 3)[:3]
            if sp == "10090":
                lookup[ident] = g.upper()
    with gzip.open(src / "GSE249964_all_counts.txt.gz", "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        cols = next(rd)[2:]

        def label(r):
            gt = "WT" if r["kat6b genotype"] == "WT" else "Dec"
            return "_".join(
                ["Kat6b", gt, r["mouse id"], r["treatment"], r["description"].split("_")[0]]
            )

        samples = align(public(src, 249964), cols, label)
        values = defaultdict(float)
        for row in rd:
            gene = lookup.get(row[0])
            if gene:
                values[gene] += np.asarray(row[2:], float)
    assert len(samples) == 47 and len(values) > 14000
    libs = defaultdict(list)
    for i, r in enumerate(samples):
        libs[r["mouse id"], r["treatment"]].append(i)
    assert Counter(map(len, libs.values())) == {1: 1, 2: 23}
    samples = [samples[group[0]] for group in libs.values()]
    mat = np.stack(list(values.values()))
    joined = np.stack([mat[:, group].sum(1) for group in libs.values()], axis=1)
    assert mat.sum() == joined.sum()
    data = dict(zip(values, joined))
    for tr in ("VPA", "ALCAR"):
        arms = [
            sorted(
                [
                    i
                    for i, m in enumerate(samples)
                    if m["kat6b genotype"] == g and m["treatment"] == t
                ],
                key=lambda i: samples[i]["mouse id"],
            )
            for g in ("WT", "Dec/+")
            for t in ("Vehicle", tr)
        ]
        assert list(map(len, arms)) == [4] * 4
        pairs = [[samples[i]["mouse id"] for i in arm] for arm in arms]
        litters = [[samples[i]["litter id"] for i in arm] for arm in arms]
        assert pairs[0] == pairs[1] and pairs[2] == pairs[3] and len(set(sum(pairs, []))) == 8
        idx, x = normalized(data, "counts", arms)
        for unit, groups in [("embryo", pairs), ("litter", litters)]:
            yield "GSE249964", tr, "Kat6b", "culture", unit, "ctx", "counts", idx, x, arms, groups


def adult(src):
    ids, data, _ = matrix(src / "GSE160374_mouse_HDAC_counts.csv.gz", 1, 0, str)
    m = align(public(src, 160374), ids, lambda r: r["description"])
    for tr in ("VPA", "ACY"):
        arms = [
            [i for i, r in enumerate(m) if r["genotype"] == g and r["treatment"] == t]
            for g in ("Wildtype", "Clock delta 19 mutant")
            for t in ("VEH_" + tr, tr)
        ]
        assert sum(map(len, arms)) == 32 and min(map(len, arms)) >= 3
        idx, x = normalized(data, "counts", arms)
        yield (
            "GSE160374",
            "ACY957" if tr == "ACY" else tr,
            "VTA",
            "14d",
            "VEH_" + tr,
            "ctx",
            "counts",
            idx,
            x,
            arms,
            False,
        )


def saha(files, src):
    for acc, syms in [(115205, names(src)), (115206, symbols(files))]:
        prefix = f"GSE{acc}"
        with gzip.open(next(src.glob(prefix + "_normalizedFPKM_*gz")), "rt") as f:
            rd = csv.reader(f, delimiter="\t")
            ids = next(rd)[1:]
            m = align(public(src, acc), ids, lambda r: r["title"].split(":")[0])
            data = defaultdict(list)
            for row in rd:
                g = syms.get(row[0].split(".")[0])
                if g:
                    data[g].append(row[1:])
        genes = sorted(g for g in data if len(data[g]) == 1)
        z = np.array([data[g][0] for g in genes], float)
        assert np.isfinite(z).all() and len(genes) > 12000
        if acc == 115205:
            types = ["iPSC"]
            for r in m:
                r["stratum"] = r["diagnosis/patient"].split()[0]
        else:
            types = ["high", "intermediate"]
            for r in m:
                r["stratum"] = r["construct"]
        for code in types:
            backgrounds = (
                ["Control", "Patient"] if code == "iPSC" else ["control" + code, "miR203" + code]
            )
            for dose in (
                ["500nM_SAHA", "1uM_SAHA", "2.5uM SAHA"]
                if code == "iPSC"
                else ["500nM_SAHA", "1uM_SAHA"]
            ):
                arms = [
                    [i for i, r in enumerate(m) if r["stratum"] == s and r["saha dose"] == t]
                    for s in backgrounds
                    for t in ("DMSO", dose)
                ]
                assert min(map(len, arms)) >= 2
                good = (z[:, arms[0]].mean(1) >= 0) & (z[:, arms[2]].mean(1) >= 0)
                idx = {g: i for i, g in enumerate(np.array(genes)[good].tolist())}
                batch = [[m[i]["batch"] for i in group] for group in arms]
                yield (
                    prefix,
                    "vorinostat",
                    code,
                    dose,
                    "DMSO",
                    "org" if code == "iPSC" else "ctx",
                    "adjusted_log",
                    idx,
                    z[good],
                    arms,
                    batch,
                )


def ca1(files, src, records):
    sym = symbols(files)
    samples = public(src, 159441)
    counts = defaultdict(lambda: np.zeros(len(samples)))
    seen = set()
    indx = {m["geo_accession"]: i for i, m in enumerate(samples)}
    with tarfile.open(src / "GSE159441_RAW.tar") as arch:
        for entry in arch:
            i = indx[entry.name.split("_")[0]]
            assert i not in seen and entry.name in samples[i]["supplementary_file_1"]
            seen.add(i)
            with gzip.open(arch.extractfile(entry), "rt") as f:
                for line in f:
                    label, value = line.split()
                    g = sym.get(label.split(".")[0])
                    if g:
                        counts[g][i] += float(value)
    assert len(seen) == 28 and len(counts) > 12000
    arms = [
        [i for i, m in enumerate(samples) if m["genotype"] == g and m["agent"] == t]
        for g, t in [
            ("wildtype", "vehicle"),
            ("CamkdeltaC transgenic", "vehicle"),
            ("CamkdeltaC transgenic", "vorinostat"),
        ]
    ]
    den = sum(counts.values()) / 1e6
    three(
        "GSE159441",
        "CamkdeltaC",
        "vorinostat",
        [dict(batch="not_reported") for r in samples],
        arms,
        {g: v / den for g, v in counts.items()},
        "CPM",
        records,
        context="hip",
    )


def run(files, src, out):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    refs = {"ctx": disease(files, 1), "org": selection(files, src)}
    ca1(files, src, records)
    for generator in (neurons(src), adult(src), saha(files, src)):
        for study, drug, cell, time, control, context, scale, idx, x, arms, paired in generator:
            print(study, drug, cell, time, control, flush=True)
            key = dict(
                study=study, drug=drug, cell=cell, time=time, control=control, context=context
            )
            records["designs"].append(
                key
                | dict(
                    units="/".join(map(str, map(len, arms))), paired=int(bool(paired)), assay=scale
                )
            )
            for norm, y in [(scale, x), ("center", x - np.median(x, axis=0))]:
                assess(
                    idx,
                    y,
                    arms,
                    context,
                    refs[context],
                    key | dict(norm=norm),
                    records,
                    paired=paired,
                )
                for k, kind in [(0, "reference"), (2, "other")]:
                    groups = arms[k : k + 2]
                    units = paired[k : k + 2] if paired else False
                    deltas = summarize_matrix([y[:, ii] for ii in groups], units)["shift"]
                    status = checks(deltas[:, 0], idx)
                    for g in PAIR:
                        shift = lo = hi = up = "NA"
                        if g in idx:
                            s = deltas[idx[g]]
                            shift, lo, hi = s[0], min(s[1:]), max(s[1:])
                            if study == "GSE249964":
                                up = int((y[idx[g], groups[1]] > y[idx[g], groups[0]]).sum())
                        records["within"].append(
                            key
                            | dict(
                                norm=norm,
                                arm=kind,
                                gene=g,
                                shift=shift,
                                omit_min=lo,
                                omit_max=hi,
                                n_embryos_up=up,
                                warnings=status["warnings"],
                                uncovered=status["uncovered"],
                            )
                        )
    for name, rows in records.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
