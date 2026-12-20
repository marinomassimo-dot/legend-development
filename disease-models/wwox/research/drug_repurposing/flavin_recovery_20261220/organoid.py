"""Reanalyse one GEO organoid count table. Uses the Python standard library."""
from __future__ import annotations
import csv
import gzip
import hashlib
from math import log2
from pathlib import Path
from statistics import mean
import sys

SHA = "54259fc10f09567f1cb315bf897976aa7f3e41fd6fa4c1a5481e78bbec4c61f1"
NEURONAL = "TUBB3 MAP2 RBFOX3 SYN1 SLC17A7".split()
GENERAL = "RPLP0 TBP PPIA POLR2A HPRT1 TPT1 UBC RPL13A".split()
TARGET = ["SLC52A2", "RFK", "FLAD1"]


def load(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Check archive version and compression before comparing.")
    with gzip.open(path, "rt") as f:
        reader = csv.reader(f, delimiter="\t")
        if next(reader) != ["gene", "cko1", "cko2", "cko3", "cko4", "cwt1", "cwt2"]:
            raise ValueError("Unexpected library order")
        values = {}
        for gene, *fields in reader:
            if gene in values or len(fields) != 6:
                raise ValueError(gene)
            values[gene] = list(map(float, fields))
    total = [sum(col) for col in zip(*values.values())]
    return {g: [log2(n / size * 1e6) for n, size in zip(values[g], total)]
            for g in TARGET + GENERAL + NEURONAL}


def delta(vector, omit=None):
    return mean(vector[i] for i in range(4) if i != omit) - mean(
        vector[i] for i in (4, 5) if i != omit)


def compare(values, g, ref):
    v = [x - (mean(values[r][i] for r in ref) if ref else 0)
         for i, x in enumerate(values[g])]
    d = [delta(v, i) for i in range(6)]
    return delta(v), min(d), max(d)


def main(path):
    v = load(path)
    print("gene", "reference", "KO_minus_WT_log2", "omit_library_min", "omit_library_max", sep="\t")
    for g in TARGET:
        cases = {"library": [], "general": GENERAL, "neuronal": NEURONAL}
        for names, panel in [("neuronal", NEURONAL), ("general", GENERAL)]:
            for r in panel:
                cases[names + "_minus_" + r] = [s for s in panel if s != r]
                cases[r] = [r]
        if g == "FLAD1":
            cases.update({"SLC52A2": ["SLC52A2"], "RFK": ["RFK"]})
        for name, ref in cases.items():
            print(g, name, *(f"{x:.6f}" for x in compare(v, g, ref)), sep="\t")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
