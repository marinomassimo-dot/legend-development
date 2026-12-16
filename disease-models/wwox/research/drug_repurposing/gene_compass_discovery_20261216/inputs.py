"""Read the public neural experiments. Fail on ambiguous sample identity."""

import csv
import gzip
import hashlib
import re
import tarfile
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

import numpy as np


def metadata(path):
    with gzip.open(path, "rt") as f:
        rows = [r for r in csv.reader(f, delimiter="\t") if r and r[0].startswith("!Sample_")]
    return [
        {r[0][8:]: r[i] for r in rows if r[0] != "!Sample_characteristics_ch1"}
        | dict(r[i].split(": ", 1) for r in rows if r[0] == "!Sample_characteristics_ch1" and r[i])
        for i in range(1, len(rows[0]))
    ]


def verify(folder):
    for line in Path(__file__).with_name("inputs.sha256").read_text().splitlines():
        sha, name = line.split()
        h = hashlib.sha256()
        with (folder / name).open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        if h.hexdigest() != sha:
            raise ValueError(f"Checksum mismatch {name}")


def aggregate(labels, values):
    out = defaultdict(float)
    for symbol, row in zip(labels, values, strict=True):
        if symbol and symbol != "-" and "," not in symbol and ";" not in symbol:
            out[symbol.strip().upper()] += np.asarray(row, float)
    return dict(out)


def fpkm(folder, acc):
    samples = metadata(folder / f"GSE{acc}_series_matrix.txt.gz")
    n = len(samples)
    idx = {r["geo_accession"]: i for i, r in enumerate(samples)}
    seen = set()
    data = defaultdict(lambda: np.zeros(n))
    with tarfile.open(folder / f"GSE{acc}_RAW.tar") as arch:
        for entry in arch:
            if not entry.name.endswith(".gz"):
                continue
            gsm = entry.name.split("_")[0]
            i = idx[gsm]
            assert i not in seen and entry.name in samples[i]["supplementary_file_1"]
            seen.add(i)
            with gzip.open(arch.extractfile(entry), "rt") as f:
                rows = csv.reader(f, delimiter="\t")
                header = next(rows)
                assert [header[j] for j in (4, 9, 12)] == ["gene_short_name", "FPKM", "FPKM_status"]
                ids = set()
                for r in rows:
                    k = r[4].upper()
                    if not k or k == "-" or "," in k or ";" in k:
                        continue
                    feature = (r[0], r[6])
                    if feature in ids:
                        raise ValueError("Repeated feature " + r[0])
                    ids.add(feature)
                    data[k][i] += float(r[9]) if r[12] == "OK" else np.nan
    assert len(seen) == n
    return samples, dict(data)


def ribo(folder, n, platform):
    samples = metadata(folder / f"GSE286904-GPL{platform}_series_matrix.txt.gz")

    def label(s):
        return re.search(r"AG-?(\d+)", s).group(1)

    names = {label(r["description"]): r for r in samples}
    with gzip.open(next(folder.glob(f"GSE286904_{n}_*.matrix.gz")), "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        labels = [label(s) for s in next(rd)[1:]]
        assert n == len(labels) == len(set(labels)) == len(samples) and set(labels) == set(names)
        ordered = [names[x] for x in labels]
        assert all(label(r["supplementary_file_1"]) == x for x, r in zip(labels, ordered))
        rows = [r for r in rd if r]
    return ordered, aggregate([r[0] for r in rows], [r[1:] for r in rows])


def read_counts(xlsx):
    """Stream the GEO worksheet. Only the 94 raw count columns are used."""
    with zipfile.ZipFile(xlsx) as z:
        strings = ["".join(el.itertext()) for el in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        with z.open("xl/worksheets/sheet1.xml") as raw:
            buf = b""
            while chunk := raw.read(1024 * 1024):
                *rows, buf = (buf + chunk).split(b"</row>")
                for row in rows:
                    cells = dict(re.findall(rb'<c r="([A-Z]+)\d+"[^>]*><v>([^<>]+)</v>', row))
                    if b"C" not in cells:
                        raise ValueError("Missing symbol")
                    if b'<row r="1"' in row:
                        cols = {
                            k: strings[int(v)][:-11]
                            for k, v in cells.items()
                            if strings[int(v)].endswith("_Read_Count")
                        }
                        assert len(cols) == 94
                        yield list(cols.values())
                    else:
                        assert all(k in cells for k in cols)
                        yield strings[int(cells[b"C"])], [float(cells[k]) for k in cols]


def ts(folder):
    samples = metadata(folder / "GSE252135_series_matrix.txt.gz")
    lookup = {re.match(r"\d+H?C", r["title"])[0]: r for r in samples}
    table = read_counts(next(folder.glob("GSE252135_*.xlsx")))
    ids = next(table)
    assert len(set(ids)) == len(lookup) == len(samples) and set(ids) == set(lookup)
    ordered = [lookup[k] for k in ids]
    check = {}
    for name, r in zip(ids, ordered):
        assert name.endswith("HC") == (r["tissue"] == "Hippocampus")
        mouse = name.rstrip("HC")
        status = (r["genotype"], r["treatment"])
        assert check.setdefault(mouse, status) == status
    names, counts = zip(*table)
    assert len(names) == 45777
    return ordered, aggregate(names, counts)


def experiments(folder):
    yield "OPC", "FPKM", *fpkm(folder, 63804)
    yield "PFC", "FPKM", *fpkm(folder, 117174)
    yield "DOI", "counts", *ribo(folder, 90, 24247)
    yield "Psilocybin", "counts", *ribo(folder, 28, 34328)
    yield "Ts65Dn", "counts", *ts(folder)


if __name__ == "__main__":
    import sys

    verify(Path(sys.argv[1]))
    for name, scale, rows, data in experiments(Path(sys.argv[1])):
        print(name, scale, len(rows), len(data), rows[0].get("treatment"), flush=True)
