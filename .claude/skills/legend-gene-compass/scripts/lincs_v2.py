#!/usr/bin/env python3
r"""Extract Gene Compass profiles from one local Broad LINCS Level 5 MODZ release.

    python3 -B lincs_v2.py --source GSE92742 --gctx level5.gctx \
        --sig-info sig_info.txt.gz --gene-info gene_info.txt.gz \
        --pert-info pert_info.txt.gz --coverage coverage.tsv --out profiles.tsv

Use the matching metadata for GSE70138 or GSE92742. Text inputs accept gzip.
Compressed GCTX needs room for a temporary decompressed copy beside the output.
Only matrix extraction needs numpy and h5py. No lookup, normalization or scoring.

The output retains signed z values, source order of signatures and exact symbols.
All requested genes, including guards, appear in OUT.coverage.tsv. Missing effects
and genes outside the landmark/BING set are omitted from OUT. OUT.provenance.tsv
retains each included signature, even if it has no usable effects. A full InChIKey
when available is annotation only. The compound key is always the exact pert_id.
"""
import argparse
import csv
import gzip
import json
import math
import re
import shutil
import tempfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path


FIELDS = "profile_id compound_id compound source context dose time".split()
MISSING = {"", "-666", "-666.0", "NA", "N/A"}


def records(path, required):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t", quoting=csv.QUOTE_NONE)
        fields = rows.fieldnames or []
        if len(set(fields)) != len(fields) or not set(required.split()) <= set(fields):
            raise ValueError(f"{path} requires distinct columns including {required}")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"Malformed row {rows.line_num} in {path}")
            yield row


def add_unique(index, key, value, kind):
    if key.strip() in MISSING or key.strip() != key or key in index:
        raise ValueError(f"Missing, padded or duplicate {kind} {key!r}")
    index[key] = value


def panel(coverage, gene_info):
    requested = {}
    for row in records(coverage, "gene"):
        add_unique(requested, row["gene"], ("", "absent_metadata"), "coverage gene")
    if not requested:
        raise ValueError("Empty gene panel")
    ids = {}
    for row in records(gene_info, "pr_gene_id pr_gene_symbol pr_is_lm pr_is_bing"):
        gene, gid = row["pr_gene_symbol"], row["pr_gene_id"]
        add_unique(ids, gid, gene, "pr_gene_id")
        if gene not in requested:
            continue
        if requested[gene][0]:
            raise ValueError(f"Ambiguous gene symbol {gene}")
        lm, bing = row["pr_is_lm"], row["pr_is_bing"]
        if lm not in ("0", "1") or bing not in ("0", "1"):
            raise ValueError(f"Invalid landmark/BING flags for {gene}")
        requested[gene] = gid, ("measured" if lm == "1" else
                                "inferred" if bing == "1" else "outside_bing")
    return requested


def exposure(row, field):
    display = row.get("pert_i" + field, "")
    if display not in MISSING:
        return display
    number = row.get("pert_" + field, "")
    unit = row.get("pert_" + field + "_unit", "")
    if number in MISSING:
        return "UNKNOWN"
    return number if unit in MISSING else f"{number} {unit}"


def signatures(args):
    chosen, names, keys = {}, {}, {}
    seen = set()
    for row in records(args.sig_info, "sig_id cell_id pert_type pert_id pert_iname"):
        sig = row["sig_id"]
        if sig in seen or sig.strip() in MISSING or sig != sig.strip():
            raise ValueError(f"Missing, padded or duplicate sig_id {sig!r}")
        seen.add(sig)
        if row["pert_type"] != "trt_cp" or row["cell_id"] not in args.cells:
            continue
        pid, name = row["pert_id"], row["pert_iname"]
        if pid.strip() in MISSING or pid != pid.strip():
            raise ValueError(f"Invalid pert_id for {sig}")
        if name in MISSING:
            name = pid
        if names.setdefault(pid, name) != name:
            raise ValueError(f"Conflicting compound names for {pid}")
        chosen[sig] = (sig, pid, name, args.source, row["cell_id"],
                       exposure(row, "dose"), exposure(row, "time"))
    if args.pert_info:
        for row in records(args.pert_info, "pert_id inchi_key"):
            pid, key = row["pert_id"], row["inchi_key"]
            if pid not in names or row.get("pert_type", "trt_cp") != "trt_cp":
                continue
            if key in MISSING or key.lower() == "restricted":
                continue
            if not re.fullmatch(r"[A-Z]{14}-[A-Z]{10}-[A-Z]", key):
                raise ValueError(f"Invalid full InChIKey for {pid}")
            if keys.setdefault(pid, key) != key:
                raise ValueError(f"Conflicting InChIKeys for {pid}")
    return chosen, keys


@contextmanager
def local_matrix(path, scratch):
    if path.suffix != ".gz":
        yield path
        return
    with tempfile.NamedTemporaryFile(dir=scratch, suffix=".gctx") as tmp:
        with gzip.open(path, "rb") as compressed:
            shutil.copyfileobj(compressed, tmp, 8 << 20)
        tmp.flush()
        yield tmp.name


def axis(file, name):
    index = {}
    for i, item in enumerate(file[f"0/META/{name}/id"][:].reshape(-1)):
        key = item.decode("utf-8") if isinstance(item, bytes) else str(item)
        add_unique(index, key, i, f"GCTX {name} id")
    return index


def selected_rows(matrix, columns, selected, indices, np):
    """Read each signature block at most once without loading the complete matrix."""
    n, m = matrix.shape
    if n == m or (n, m) not in ((columns, indices), (indices, columns)):
        raise ValueError(f"Ambiguous or inconsistent matrix shape {matrix.shape}")
    transposed = n != columns
    chunk = matrix.chunks[int(transposed)] if matrix.chunks else 1
    step = min(1024, chunk)
    block = None
    end = 0
    for sig, position in selected:
        if position >= end:
            start = position // step * step
            end = min(start + step, columns)
            block = matrix[:, start:end].T if transposed else matrix[start:end, :]
        yield sig, np.asarray(block[position - start])


def write_table(handle, header):
    writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
    writer.writerow(header)
    return writer


def extract(args, file, np, main_path, provenance_path, coverage_path):
    genes = panel(args.coverage, args.gene_info)
    profiles, keys = signatures(args)
    rows, cols = axis(file, "ROW"), axis(file, "COL")
    selected = [(sig, i) for sig, i in cols.items() if sig in profiles]
    if profiles and not selected:
        raise ValueError("No matching signature IDs between GCTX and sig_info")
    eligible = []
    for gene, (gid, label) in sorted(genes.items()):
        if label in ("measured", "inferred"):
            if gid in rows:
                eligible.append((gene, label, rows[gid]))
            else:
                genes[gene] = gid, "absent_matrix"
    present, cells, compounds = Counter(), Counter(), set()
    with main_path.open("w", encoding="utf-8", newline="") as out, \
            provenance_path.open("w", encoding="utf-8", newline="") as prov:
        effects = write_table(out, FIELDS + ["gene", "effect", "evidence"])
        provenance = write_table(prov, FIELDS + ["inchi_key", "measured", "inferred"])
        matrix = file["0/DATA/0/matrix"]
        for sig, values in selected_rows(matrix, len(cols), selected, len(rows), np):
            profile = profiles[sig]
            counts = Counter()
            for gene, label, position in eligible:
                value = float(values[position])
                if not math.isfinite(value) or value == -666:
                    continue
                effects.writerow((*profile, gene, value, label))
                present[gene] += 1
                counts[label] += 1
            pid = profile[1]
            compounds.add(pid)
            cells[profile[4]] += 1
            provenance.writerow((*profile, keys.get(pid, ""), counts["measured"], counts["inferred"]))
    with coverage_path.open("w", encoding="utf-8", newline="") as handle:
        coverage = write_table(handle, ["source", "gene", "pr_gene_id", "status",
                                        "profiles", "present", "missing"])
        for gene, (gid, status) in sorted(genes.items()):
            coverage.writerow([args.source, gene, gid, status, len(selected),
                               present[gene], len(selected) - present[gene]])
    return dict(source=args.source, profiles=len(selected), compounds=len(compounds),
                compounds_with_key=len(compounds.intersection(keys)), cells=dict(cells),
                missing_signatures=len(profiles) - len(selected), effects=sum(present.values()),
                genes=dict(Counter(status for _, status in genes.values())))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", required=True, choices=["GSE92742", "GSE70138"])
    for name in ("gctx", "gene-info", "sig-info", "coverage", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--pert-info", type=Path)
    parser.add_argument("--cells", nargs="+", default=["NEU", "NPC"])
    args = parser.parse_args(argv)
    try:
        import numpy as np
        import h5py
    except ImportError:
        parser.error("Matrix extraction requires numpy and h5py")
    outputs = [Path(str(args.out) + suffix) for suffix in ("", ".provenance.tsv", ".coverage.tsv")]
    inputs = [args.gctx, args.gene_info, args.sig_info, args.coverage, args.pert_info]
    if {p.resolve() for p in outputs} & {p.resolve() for p in inputs if p}:
        parser.error("Output would overwrite an input")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as scratch:
        temp = [Path(scratch) / path.name for path in outputs]
        with local_matrix(args.gctx, scratch) as path, h5py.File(path, "r") as file:
            summary = extract(args, file, np, *temp)
        for src, dst in zip(temp, outputs):
            src.replace(dst)
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
