"""Independent vehicles, stages and backgrounds. See plan.md for scope."""

import csv
import gzip
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from inputs import aggregate, metadata
from transfer import symbols
from project import MONITOR, assess, disease, normalized, write


def sheet(path):
    with zipfile.ZipFile(path) as book:
        strings = [
            "".join(el.itertext()) for el in ET.fromstring(book.read("xl/sharedStrings.xml"))
        ]
        with book.open("xl/worksheets/sheet1.xml") as raw:
            buf = b""
            while chunk := raw.read(1024 * 1024):
                *rows, buf = (buf + chunk).split(b"</row>")
                for row in rows:
                    cells = dict(re.findall(rb'<c r="([A-Z]+)\d+"[^>]*><v>([^<>]+)</v>', row))
                    if b'<row r="1"' in row:
                        cols = [k for k in cells if k != b"A"]
                        yield [strings[int(cells[c])] for c in cols]
                    else:
                        yield strings[int(cells[b"A"])], [int(cells[c]) for c in cols]


def matrix(path, start, gene, mapper, decimal=False):
    with gzip.open(path, "rt") as f:
        rows = csv.reader(f, delimiter="," if ".csv." in path.name else "\t")
        names = next(rows)[start:]
        labels, values = [], []
        for row in rows:
            symbol = mapper(row[gene])
            if not symbol:
                continue
            labels.append(symbol.upper())
            values.append(
                [float(c.replace(",", ".")) if decimal else float(c) for c in row[start:]]
            )
    assert len(set(names)) == len(names) == len(values[0]) and np.min(values) >= 0
    return names, aggregate(labels, values), Counter(labels)


def align(info, names, key):
    by_name = {key(m): m for m in info}
    assert len(info) == len(by_name) == len(names) == len(set(names))
    return [by_name[name] for name in names]


def public(src, n):
    return metadata(src / f"GSE{n}_series_matrix.txt.gz")


def experiments(src, sym):
    def mouse(g):
        return sym.get(g.split(".")[0])

    for n, drug, size in [(134467, "beta-sitosterol", 4), (134460, "stigmasterol", 3)]:
        rows = sheet(src / f"GSE{n}_processed1_raw_counts.xlsx")
        samples = align(public(src, n), next(rows), lambda r: r["title"])
        pairs = [(mouse(g), v) for g, v in rows if g.startswith("ENSMUSG")]
        data = aggregate(*zip(*pairs))
        for t in ["1h", "6h"]:
            arms = [
                [
                    i
                    for i, m in enumerate(samples)
                    if t in m["title"] and (m["title"].startswith("v") or "Veh" in m["title"]) == v
                ]
                for v in (True, False)
            ]
            assert list(map(len, arms)) == [size] * 2
            yield n, drug, "Hippocampus", t, "vehicle", "hip", "counts", samples, arms, data
    n = 189653
    names, data, _ = matrix(src / "GSE189653_processed_data_DESeq_count.txt.gz", 1, 0, mouse)
    samples = align(public(src, n), names, lambda r: r["description"])
    arms = [
        [i for i, v in enumerate(names) if v.startswith(f"W10-{dr}-{g}")]
        for g in ["WT", "HT"]
        for dr in ["V", "F"]
    ]
    assert list(map(len, arms)) == [5] * 4 and all(
        "P120" in samples[i]["title"] for i in sum(arms, [])
    )
    yield (
        n,
        "fluoxetine",
        "Arid1b whole brain",
        "P120",
        "vehicle",
        "ctx",
        "normalized",
        samples,
        arms,
        data,
    )
    n = 162092
    names, data, _ = matrix(src / "GSE162092_CAMPUZANO_02_norm_counts.txt.gz", 3, 1, str, True)
    samples = align(
        public(src, n), [v.split("-")[0] for v in names], lambda r: r["title"].split(":")[0]
    )
    arms = [
        [i for i, m in enumerate(samples) if f": {dr} {g} rep" in m["title"]]
        for g in ["WT", "CD"]
        for dr in ["Untreated", "Treated"]
    ]
    assert list(map(len, arms)) == [3] * 4
    yield (
        n,
        "verapamil+curcumin",
        "CD cortex",
        "16w",
        "untreated",
        "ctx",
        "normalized",
        samples,
        arms,
        data,
    )
    n = 247577
    names, data, frequency = matrix(src / "GSE247577_raw_counts.txt.gz", 5, 3, str)
    samples = align(public(src, n), names, lambda r: r["description"])
    excluded = [names[i] for i, m in enumerate(samples) if "EXCLUDED" in m["title"].upper()]
    assert excluded == ["C_11"]
    for drug in ["phenobarbital", "levetiracetam"]:
        for block in ["pooled", "5-10", "12-18", "pooled_unique"]:
            arms = [
                [
                    i
                    for i, (name, m) in enumerate(zip(names, samples))
                    if name not in excluded
                    and m["treatment"].split()[0] == group
                    and (
                        block.startswith("pooled")
                        or (int(name.split("_")[1]) <= 10) == (block == "5-10")
                    )
                ]
                for group in ["VEHICLE", drug.upper()]
            ]
            assert list(map(len, arms)) == (
                [13, 14] if block.startswith("pooled") else [6, 6] if block == "5-10" else [7, 8]
            )
            values = (
                data
                if block != "pooled_unique"
                else {g: v for g, v in data.items() if frequency[g] == 1}
            )
            yield n, drug, "rat hippocampus", "P10", block, "hip", "counts", samples, arms, values
    n = 229627
    for cell, size in [("Neurons", 2), ("Astrocyte", 3)]:
        names, data, _ = matrix(src / f"GSE229627_{cell}_NormalizedCounts.csv.gz", 1, 0, str)
        prep = cell.rstrip("s")
        samples = align(
            [m for m in public(src, n) if m["title"].startswith(prep)],
            [name.replace("Vehical ", "Veh-").replace("Allo ", "Allo-") for name in names],
            lambda m: m["title"].split()[-1],
        )
        groups = [
            [i for i, m in enumerate(samples) if m["title"].split()[-1].startswith(f"{t}-{k}")]
            for t in ("Veh", "Allo")
            for k in range(1, size + 1)
        ]
        assert sorted(sum(groups, [])) == list(range(len(samples)))
        av = np.stack(
            [np.mean(np.stack(list(data.values()))[:, g], axis=1) for g in groups], axis=1
        )
        pooled = [
            {"geo_accession": "+".join(samples[i]["geo_accession"] for i in group)}
            for group in groups
        ]
        arms = [list(range(size)), list(range(size, 2 * size))]
        yield (
            n,
            "allopregnanolone",
            "rat " + cell,
            "culture",
            "vehicle",
            "ctx",
            "normalized",
            pooled,
            arms,
            dict(zip(data, av)),
        )


def diagnostic(src, sym, records):
    names, data, _ = matrix(src / "GSE328496_normalized_counts_batch_CPM.txt.gz", 2, 0, sym.get)
    samples = align(
        [m for m in public(src, 328496) if " NOR " in m["title"]],
        names,
        lambda m: "X" + m["description"].split()[-1],
    )
    arms = [
        [i for i, m in enumerate(samples) if m["title"].startswith(label + " NOR")]
        for label in ("WT", "TS", "TS+SAHA")
    ]
    assert list(map(len, arms)) == [4, 4, 3]
    for g in sorted(MONITOR & set(data)):
        x = data[g]
        a, b, c = [x[ids].mean() for ids in arms]
        aa, bb, cc = [np.log2(1 + x[ids]).mean() for ids in arms]
        records["diagnostic"].append(
            dict(
                study="GSE328496",
                drug="vorinostat",
                gene=g,
                WT=a,
                TS=b,
                treated_TS=c,
                pre_sign=int(np.sign(b - a)),
                shift_sign=int(np.sign(c - b)),
                log_pre_sign=int(np.sign(bb - aa)),
                log_shift_sign=int(np.sign(cc - bb)),
                classification="scale_unresolved_no_score",
            )
        )


def run(files, src, out):
    out.mkdir(parents=True, exist_ok=True)
    records = defaultdict(list)
    sym = symbols(files)
    wwox = {c: disease(files, i) for i, c in enumerate(["ctx", "hip"], 1)}
    diagnostic(src, sym, records)
    for n, drug, cell, time, control, context, scale, samples, arms, data in experiments(src, sym):
        print(n, drug, cell, time, control, flush=True)
        key = dict(
            study=f"GSE{n}", drug=drug, cell=cell, time=time, control=control, context=context
        )
        idx, x = normalized(data, scale, arms)
        assert len(set(sum(arms, []))) == sum(map(len, arms))
        for role, indices in zip(
            ["WT0", "WT1", "M0", "M1"] if len(arms) == 4 else ["ref", "drug"], arms
        ):
            records["units"].append(
                key
                | dict(
                    arm=role,
                    n=len(indices),
                    geo=" ".join(samples[i]["geo_accession"] for i in indices),
                )
            )
        for norm, y in [(scale, x), ("center", x - np.median(x, axis=0))]:
            assess(idx, y, arms, context, wwox[context], key | dict(norm=norm), records)
    for name, rows in records.items():
        write(out, name, rows)
    assert len(records["genes"]) == 107 * 16 * 2


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
