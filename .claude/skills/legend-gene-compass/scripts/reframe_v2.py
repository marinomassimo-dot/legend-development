#!/usr/bin/env python3
r"""Extract direct RNA log2 fold changes from the Ginkgo reFRAME DESeq2 v1 release.

    python3 -B reframe_v2.py --archive profiles.zip --coverage coverage.tsv \
        --out reframe_dense.tsv

Local files only. Requires h5py and numpy for extraction. Place the ZIP on a
writable volume with space for a temporary 5.70 GB H5AD alongside it. The ZIP
and its sole data member must match the published hashes before parsing.
Use the archive's original condition IDs and PubChem CIDs. The six historical
label collisions in the directional GMT make names unsuitable as identifiers.

DESeq2 compares individual compound conditions to matched DMSO controls in
human THP-1 cells at 10 µM for 24 h. Use layers/logFC for signed effects.
X contains adjusted p values. Require a finite effect and a valid unadjusted
p value without a significance cutoff. Unavailable values stay absent.
OUT.metadata.json records coverage of every requested symbol and input hashes.

https://github.com/MaayanLab/PerturbSeqr/tree/main/libraries/ginkgo-reframe
See manifest.json, processing-notes.md, source-verification.json and prepare_sources.py.
Ginkgo Datapoints / Virtual Cell Pharmacology Initiative, ReFRAME collection
from Calibr-Skaggs at Scripps Research, CC BY 4.0. Output is a selected-gene
export of the continuous results. No compound matching, scoring or ranking.
"""
import argparse
import csv
import hashlib
import json
import math
import re
import shutil
import tempfile
import zipfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path


SOURCE = "Ginkgo-ReFRAME-continuous"
ARCHIVE_HASH = "0b3be1a88484ae16ab5cfbeefe583ff0ea81da24f043f13cb01860914b0e9b8c"
MEMBER_HASH = "4c9d51eed3e60ea8132224dcf2460df675a29dd32194c50b9d7cb039c2ea7636"
MEMBER_SIZE = 5693310288
MEMBER = "deseq2.h5ad"
SHAPE = (12377, 19161)
FIELDS = "profile_id compound_id compound source context dose time gene effect evidence".split()


def digest(stream, destination=None):
    state = hashlib.sha256()
    for block in iter(lambda: stream.read(8 << 20), b""):
        state.update(block)
        if destination is not None:
            destination.write(block)
    return state.hexdigest()


@contextmanager
def local_h5ad(path):
    with path.open("rb") as stream:
        if digest(stream) != ARCHIVE_HASH:
            raise ValueError("archive SHA-256 differs from the verified release")
        stream.seek(0)
        with zipfile.ZipFile(stream) as archive:
            members = [item for item in archive.infolist() if item.filename == MEMBER]
            if len(members) != 1 or members[0].file_size != MEMBER_SIZE:
                raise ValueError("unexpected archive member or size")
            if shutil.disk_usage(path.parent).free < MEMBER_SIZE + (1 << 30):
                raise ValueError("insufficient free space beside the input archive")
            # Ignore all other entries. Never use an embedded path for extraction.
            with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".h5ad") as tmp:
                with archive.open(members[0]) as data:
                    if digest(data, tmp) != MEMBER_HASH:
                        raise ValueError("H5AD SHA-256 differs from the verified release")
                tmp.flush()
                yield tmp.name


def panel(path):
    genes = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t")
        names = rows.fieldnames or []
        if len(set(names)) != len(names) or "gene" not in names:
            raise ValueError("coverage requires unique headers including gene")
        for row in rows:
            gene = row["gene"]
            if (None in row or None in row.values() or not gene or gene != gene.strip()
                    or not gene.isprintable() or gene in genes):
                raise ValueError(f"invalid or duplicate coverage gene on line {rows.line_num}")
            genes[gene] = None
    if not genes:
        raise ValueError("empty gene panel")
    return list(genes)


def axis(file, name):
    group = file[name]
    values = group[group.attrs["_index"]].asstr()[:].tolist()
    if any(not value or value.strip() != value for value in values) or len(set(values)) != len(values):
        raise ValueError(f"missing, padded or duplicate {name} identifier")
    return values


def profile(signature):
    fields = signature.split("::")
    if len(fields) != 4 or fields[1:] != ["THP-1", "24h", "10000.0"]:
        raise ValueError(f"unexpected condition {signature!r}")
    cid = fields[0]
    if not re.fullmatch(r"[1-9][0-9]*", cid):
        raise ValueError(f"invalid PubChem CID {cid!r}")
    return signature, "PubChem:" + cid, "CID " + cid, SOURCE, "THP-1", "10 µM", "24 h"


def export(file, genes, table, np):
    observations, symbols = axis(file, "obs"), axis(file, "var")
    index = {gene: idx for idx, gene in enumerate(symbols)}
    retained = [g for g in genes if g in index]
    if not retained:
        raise ValueError("no exact gene matches")
    columns = [index[g] for g in retained]
    if (len(observations), len(symbols)) != SHAPE:
        raise ValueError("unexpected dimensions")
    effects, pvalues = file["layers/logFC"], file["layers/pValue"]
    if any(layer.shape != SHAPE or layer.dtype.kind != "f" for layer in (effects, pvalues, file["X"])):
        raise ValueError("invalid or misaligned statistic matrices")
    profiles = [profile(obs) for obs in observations]
    if len(set(p[1] for p in profiles)) != len(profiles):
        raise ValueError("duplicate PubChem CID in a single condition")
    counts, missing_effect, missing_test = Counter(), Counter(), Counter()
    empty = []
    with table.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(FIELDS)
        for start in range(0, len(profiles), 64):
            block = profiles[start:start + 64]
            signs = effects[start:start + 64, :][:, columns]
            tests = pvalues[start:start + 64, :][:, columns]
            if np.any((tests < 0) | (tests > 1)):
                raise ValueError("raw p value out of range")
            for meta, shifts, raw in zip(block, signs.tolist(), tests.tolist()):
                present = False
                for gene, effect, pvalue in zip(retained, shifts, raw):
                    if not math.isfinite(effect) or effect == -666:
                        missing_effect[gene] += 1
                    elif not math.isfinite(pvalue):
                        missing_test[gene] += 1
                    else:
                        writer.writerow((*meta, gene, effect, "measured"))
                        counts[gene] += 1
                        present = True
                if not present:
                    empty.append(meta[0])
    if not counts:
        raise ValueError("no usable effects")
    return dict(source=SOURCE, release="ginkgo-reframe/deseq2-v1",
                statistic="layers/logFC, DESeq2 log2 fold change vs DMSO, finite raw p value required",
                context="human THP-1, 10 µM, 24 h", identifiers="PubChem CID from obs index",
                profiles=len(profiles), profiles_with_effects=len(profiles) - len(empty),
                empty_profiles=empty, requested=len(genes), matched=len(retained),
                effects=sum(counts.values()), missing_effects=sum(missing_effect.values()),
                untested_finite_effects=sum(missing_test.values()),
                genes={g: dict(index=index.get(g), present=counts[g],
                               missing_effect=missing_effect[g], missing_pvalue=missing_test[g])
                       for g in genes})


def run(archive, coverage, out):
    import h5py
    import numpy as np

    genes = panel(coverage)
    metadata = Path(str(out) + ".metadata.json")
    paths = [out, metadata, Path(str(out) + ".audit.json"), Path(str(out) + ".provenance.tsv")]
    if any(p.exists() or p.is_symlink() for p in paths):
        raise ValueError("use a new output path with no prior files or sidecars")
    with tempfile.TemporaryDirectory(dir=out.parent) as scratch:
        table, report = Path(scratch) / "table", Path(scratch) / "report"
        with local_h5ad(archive) as path, h5py.File(path, "r") as file:
            summary = export(file, genes, table, np)
        with coverage.open("rb") as stream:
            summary["coverage_sha256"] = digest(stream)
        with table.open("rb") as stream:
            summary["output_sha256"] = digest(stream)
        summary.update(archive_sha256=ARCHIVE_HASH, member_sha256=MEMBER_HASH, member=MEMBER)
        report.write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        metadata.hardlink_to(report)
        try:
            out.hardlink_to(table)
        except OSError:
            metadata.unlink()
            raise
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("archive", "coverage", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    try:
        summary = run(**vars(parser.parse_args()))
    except (OSError, ImportError, ValueError, csv.Error, zipfile.BadZipFile) as exc:
        parser.error(str(exc))
    print(json.dumps({k: v for k, v in summary.items() if k != "genes"}, sort_keys=True))


if __name__ == "__main__":
    main()
