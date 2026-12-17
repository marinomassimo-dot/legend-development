"""Reproduce the exploratory Slc7a11 ordering from two local GEO files."""
import csv
import gzip
import hashlib
import math
from pathlib import Path
import sys
import tarfile


def checked(folder, suffix, digest):
    path = folder / ("GSE112627_" + suffix)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected GEO file version: {path}")
    return path


def replay(folder):
    archive = checked(folder, "RAW.tar",
                      "c920455a22f024e75bb357a20a0cb2fbd625003255a069789799abb31ec9a67f")
    matrix = checked(folder, "Normalized_counts_file_on_ALL_groups.tab.gz",
                     "171e8d7fc3a800d0ab4451081d621d5a4dac580e1aa9a9324869f4c13b0f9df7")
    with gzip.open(matrix, "rt") as stream:
        rows = csv.reader(stream, delimiter="\t")
        labels = [v.split(": ")[1] for v in next(rows)[1:6]]
        published = {row[0]: list(map(float, row[1:6])) for row in rows}

    # Match the entire profile up to a library-specific multiplier.
    # Within-group column order differs from GSM order.
    result = {}
    table = []
    with tarfile.open(archive) as tar:
        for i in range(3074527, 3074532):
            name, = [n for n in tar.getnames() if n.startswith(f"GSM{i}_")]
            with tar.extractfile(name) as stream:
                raw = dict(line.split("\t") for line in gzip.decompress(stream.read()).decode().splitlines())
            counts = {gene: int(v) for gene, v in raw.items()}
            if counts.keys() != published.keys() or len(counts) != 24421:
                raise ValueError(f"Gene mismatch in {name}")
            total = sum(counts.values())
            matches = []
            for j in range(5):
                scale = sum(row[j] for row in published.values()) / total
                if all(math.isclose(count * scale, published[g][j], rel_tol=1e-10)
                       for g, count in counts.items()):
                    matches.append(j)
            col, = matches
            expected = "P24_F1_KO_Sz" if i <= 3074529 else "P24_F1_KO"
            if col in result or labels[col] != expected:
                raise ValueError(f"Column or group mismatch in {name}")
            value = counts["Slc7a11"]
            result[col] = published["Slc7a11"][col], value * 1e6 / total
            state = "Recorded" if expected.endswith("_Sz") else "None observed"
            norm, cpm = result[col]
            table.append(f"| GSM{i} | {state} | {col+1} | {norm:.2f} | {value} | {total} | {cpm:.2f} |")
    for metric, series in zip(("normalised", "CPM"), zip(*(result[i] for i in range(5)))):
        if max(series[:3]) >= min(series[3:]):
            raise ValueError(f"Ordering failed on {metric}")
    print("\n".join(table))


if __name__ == "__main__":
    replay(Path(sys.argv[1]))
