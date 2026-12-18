#!/usr/bin/env python3
r"""Replay a fixed generic-activity comparison in mouse visual cortex (GSE102827).

    mkdir -p /tmp/light
    python3 -B light_check.py --urls | while read -r url; do
        curl --fail --location --output "/tmp/light/$(basename "$url")" "$url" || exit 1
    done
    python3 -B light_check.py /tmp/light > /tmp/light/check.json

The script reads local files only. GEO titles link the bulk columns to GSMs.
Four libraries per arm have inhibitor cocktail, with either 1 h of light or
darkness. Exclude the four dark libraries without cocktail. Animal identity
and independence are unresolved. All comparisons are descriptive.

The TMM table omits Egr3. Reconstruct the scale on raw counts using the median
TMM CPM/count of positive non-panel genes in each library. Require agreement
across all exact shared gene names, including the ten panel genes available
in the table. Preserve unmatched rows as a count. Never repair date-like names
or impute missing counts. Also report raw library-size CPM as a sensitivity.

For each gene use the light minus dark difference of mean log2(1 + CPM).
Subtract the nine-gene mean from the smaller of the two target shifts. Omission
ranges reuse libraries and do not estimate uncertainty across animals.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import itertools
import json
import math
from pathlib import Path
from statistics import fmean, median

TARGETS = ("Arc", "Egr1")
CONTROLS = ("Dusp1", "Egr2", "Egr3", "Fos", "Fosb", "Homer1", "Junb", "Npas4", "Nr4a1")
PANEL = TARGETS + CONTROLS
SOFT = "GSE102827_family.soft.gz"
MATRIX = "GSE102827_TMM_norm_cpm_bulk.csv.gz"
GEO = "https://ftp.ncbi.nlm.nih.gov/geo"
SERIES = f"{GEO}/series/GSE102nnn/GSE102827"
# Exact files used for this replay, in GSM2816599 through GSM2816606 order.
COUNT_HASHES = (
    "f986f5db63b633a9044d972da0b940793b40628fea58e7bea630f8d1ee5f2b75",
    "859d42209a812fd3b1a59fb9e341bef9057768c2438274990cb4b6cb45f9bd9c",
    "8020acaf6ac7e0a60536c64ca9c5172102b338532d5ee0ec344e53e3e3f47d37",
    "af41953d3031f2afb1d932e53a538ab2ce14c5d738e3827fa4133cbb706910ed",
    "13d48fac2c52c5d071278aafeba63b4af47c5b5c7f621d44cf3aa7b72ff319a7",
    "28ba6a76673776c3953ad68e43098c8f350e1caae10e501ccc9037c90c8ebae8",
    "27ff0ea78f2612292cd86c353227420e091305e4adf330d4253a94874e941978",
    "4f1c5b23b8a0a8720a0c207991edc43e7190abbafc60cacfc37d8c0a2d2537ed",
)
MATRIX_HASH = "3b324ff9b30752826a45d8f42a5c5cea0e9af6385a41b16daf1ec7a472f8016a"


def files():
    yield f"{SERIES}/soft/{SOFT}", None  # GEO can refresh the metadata envelope.
    yield f"{SERIES}/suppl/{MATRIX}", MATRIX_HASH
    for i, digest in enumerate(COUNT_HASHES, 5):
        gsm = f"GSM{2816594 + i}"
        yield f"{GEO}/samples/GSM2816nnn/{gsm}/suppl/{gsm}_4-99-{i}_counts.txt.gz", digest


def sample_groups(lines):
    """Bind the deposited matrix titles to accessions and exposure metadata."""
    records = {}
    current = None
    for line in lines:
        if line.startswith("^SAMPLE = "):
            current = line.strip().split(" = ")[1]
            if current in records:
                raise ValueError(f"duplicate accession {current}")
            records[current] = {}
        elif current and line.startswith("!Sample_"):
            key, _, value = line.removeprefix("!Sample_").strip().partition(" = ")
            if key == "characteristics_ch1":
                key, _, value = value.partition(": ")
            records[current].setdefault(key, []).append(value)
    groups = {"dark": {}, "light": {}, "excluded": {}}
    for i in range(1, 13):
        gsm = f"GSM{2816594 + i}"
        title = f"4-99-{i}"
        expected = dict(title=title, geo_accession=gsm, organism_ch1="Mus musculus",
                        source_name_ch1="visual cortex", age="6-8wk",
                        stimulus="unstimulated" if i <= 8 else "1 hour light exposure",
                        treatment="control" if i <= 4 else "inhibitor cocktail")
        if i > 4:
            expected["supplementary_file_1"] = (
                f"ftp://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2816nnn/{gsm}/suppl/"
                f"{gsm}_{title}_counts.txt.gz"
            )
        for field, value in expected.items():
            if records.get(gsm, {}).get(field) != [value]:
                raise ValueError(f"{gsm}: conflicting or missing {field}")
        arm = "excluded" if i <= 4 else "dark" if i <= 8 else "light"
        groups[arm][title] = gsm
    return groups


def read_matrix(stream, titles):
    rows = csv.reader(stream)
    header = next(rows, [])
    if header[:1] != ["ORF"] or len(header) != 13 or set(header[1:]) != set(titles):
        raise ValueError("unexpected bulk library titles")
    columns = {title: {} for title in header[1:]}
    unmatched = []
    for row in rows:
        if len(row) != len(header):
            raise ValueError(f"invalid bulk row {rows.line_num}")
        symbol = row[0]
        if symbol in columns[header[1]]:
            if symbol in PANEL:
                raise ValueError(f"duplicate bulk panel gene {symbol}")
            unmatched.append(symbol)
            continue
        for title, field in zip(header[1:], row[1:]):
            value = float(field)
            if value < 0 or not math.isfinite(value):
                raise ValueError(f"invalid CPM for {title} and {symbol}")
            columns[title][symbol] = value
    return columns, unmatched


def read_counts(stream, title):
    next(stream, "")
    header = next(stream, "").rstrip().split("\t")
    if len(header) != 7 or header[0] != "Geneid" or not header[-1].endswith(f"_{title}/accepted_hits.bam"):
        raise ValueError(f"count column mismatch for {title}")
    counts = {}
    for line in stream:
        gene, _, rest = line.partition("\t")
        count = int(rest.rsplit("\t", 1)[-1])
        if count < 0 or not gene or gene in counts:
            raise ValueError(f"duplicate or invalid count for {gene}")
        counts[gene] = count
    return counts


def calibrate(counts, normalized):
    """Estimate a library's multiplicative factor without using the fixed panel."""
    if set(PANEL) - counts.keys() or set(PANEL) - normalized.keys() != {"Egr3"}:
        raise ValueError("unexpected panel coverage in raw counts or bulk matrix")
    shared = sorted(normalized.keys() & counts.keys())
    ratios = [normalized[g] / counts[g] for g in shared
              if g not in PANEL and counts[g] > 0 and normalized[g] > 0]
    if not ratios:
        raise ValueError("no independent scale references")
    scale = median(ratios)
    residual = max(abs(counts[g] * scale - normalized[g]) / max(1.0, normalized[g]) for g in shared)
    if residual > 1e-8:
        raise ValueError("count and normalized columns disagree")
    return dict(cpm_per_count=scale, shared=len(shared), reference_genes=len(ratios),
                max_scaled_residual=residual)


def contrast(values, dark, light, *, log_ratio=False):
    """Return all eleven shifts plus the fixed-panel summary."""
    def center(gene, names):
        xs = [values[name][gene] for name in names]
        return math.log2(fmean(xs)) if log_ratio else fmean(math.log2(1 + x) for x in xs)

    shifts = {g: center(g, light) - center(g, dark) for g in PANEL}
    minimum = min(shifts[g] for g in TARGETS)
    reference = fmean(shifts[g] for g in CONTROLS)
    return dict(shifts=shifts, minimum=minimum, comparator_mean=reference, margin=minimum - reference)


def sensitivity(values, dark, light):
    def margins(drops):
        results = [contrast(values, [d for d in dark if d not in omit],
                            [l for l in light if l not in omit])["margin"] for omit in drops]
        return dict(combinations=len(results), minimum=min(results), maximum=max(results))

    return dict(omit_one=margins((name,) for name in [*dark, *light]),
                omit_one_per_arm=margins(itertools.product(dark, light)))


def replay(directory):
    hashes = {}
    for url, expected in files():
        name = url.rsplit("/", 1)[1]
        hashes[name] = hashlib.sha256((directory / name).read_bytes()).hexdigest()
        if expected and hashes[name] != expected:
            raise ValueError(f"unexpected SHA-256 for {name}")
    with gzip.open(directory / SOFT, "rt", encoding="utf-8") as stream:
        groups = sample_groups(stream)
    dark, light = groups["dark"], groups["light"]
    with gzip.open(directory / MATRIX, "rt", encoding="utf-8", newline="") as stream:
        columns, duplicates = read_matrix(stream, dark | light | groups["excluded"])

    reconstructed, plain, diagnostics = {}, {}, {}
    for title, gsm in (dark | light).items():
        with gzip.open(directory / f"{gsm}_{title}_counts.txt.gz", "rt", encoding="utf-8") as stream:
            counts = read_counts(stream, title)
        if set(duplicates) & counts.keys():
            raise ValueError("ambiguous bulk symbols shared with raw counts")
        info = calibrate(counts, columns[title])
        if info["shared"] != 12457:
            raise ValueError(f"{title}: unexpected overlap")
        total = sum(counts.values())
        diagnostics[gsm] = dict(info, total=total, egr3_count=counts["Egr3"],
                                unmatched_rows=len(columns[title]) + len(duplicates) - info["shared"])
        reconstructed[title] = {g: counts[g] * info["cpm_per_count"] for g in PANEL}
        plain[title] = {g: counts[g] * 1e6 / total for g in PANEL}

    return dict(series="GSE102827", input_sha256=hashes, groups=groups,
                scope="Descriptive bulk library contrast. Animal independence unresolved.",
                contrast="1 h light minus dark, both with inhibitor cocktail, mean log2(1 + CPM)",
                scale="TMM scale reconstructed from raw counts. Egr3 absent from published CPM table.",
                diagnostics=diagnostics, primary=contrast(reconstructed, dark, light),
                sensitivity=sensitivity(reconstructed, dark, light),
                raw_cpm=contrast(plain, dark, light),
                log2_ratio_arithmetic_means=contrast(reconstructed, dark, light, log_ratio=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("directory", nargs="?", type=Path)
    parser.add_argument("--urls", action="store_true", help="print the ten public GEO input URLs")
    args = parser.parse_args()
    if args.urls:
        for url, _ in files():
            print(url)
    elif args.directory:
        try:
            print(json.dumps(replay(args.directory), indent=2, allow_nan=False))
        except (ValueError, OSError, EOFError, csv.Error) as exc:
            parser.error(str(exc))
    else:
        parser.error("supply a local input directory or --urls")


if __name__ == "__main__":
    main()
