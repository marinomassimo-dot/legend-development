#!/usr/bin/env python3
r"""Convert a local Perturb-Seqr drug GMT (.gmt or .gmt.gz) to long membership TSV.

    python3 -B perturb_gmt.py --gmt ginkgo-reframe.gmt.gz \
        --source ginkgo-reframe/deseq2-v1 --out /tmp/profiles.tsv \
        --sha256 ed239d4bb0d543febba7a0ead558a63f63c35b982e724794cb63ef0011e774a7
    python3 -B perturb_gmt.py --gmt local.gmt --source study-v1 \
        --mapping labels.tsv --out /tmp/mapped.tsv

Use the canonical five-field drug term, e.g. ExampleDrug::THP-1::::24H::10uM up.
Pair only identical term bodies in a single release. Keep empty fields unknown.
The context field uses drug|line=...|type=... with percent-encoded values.
Time and dose retain their original units. The optional UTF-8 TSV has columns
label and compound_id in that order. The mapping must uniquely identify
every paired label. Supply independently verified IDs including their namespace.
Without a map, identities refer only to exact labels within --source. Historical
label collisions and discarded directions cannot be repaired from the GMT.

Each output row denotes selection into one directional set (+1 or -1). Magnitudes,
ranks, significance and values of unlisted genes are unknown. No scores or network
requests. OUT.audit.json includes omitted terms, exact file hashes and SHA-256
of each decompressed line including its original line ending. Use new paths.

Public example location https://perturbseqr.s3.amazonaws.com/ginkgo-reframe.gmt.gz
Format and example hash from https://github.com/MaayanLab/PerturbSeqr/tree/main/libraries/ginkgo-reframe
Ginkgo Datapoints / Virtual Cell Pharmacology Initiative, ReFRAME collection
from Calibr-Skaggs at Scripps Research (CC BY 4.0). The example converts the
public directional selection, which is a subset of the full statistics.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import zlib
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote

HEADER = ("profile_id", "compound_id", "compound", "source", "context",
          "dose", "time", "gene", "effect", "evidence")


def _digest(data):
    return hashlib.sha256(data).hexdigest()


def _id(prefix, *fields):
    # JSON array encoding distinguishes fields even when labels contain separators.
    return prefix + _digest(json.dumps(fields, separators=(",", ":")).encode())


def _check(value, name):
    if not value or value.strip() != value or not value.isprintable():
        raise ValueError(f"empty or malformed {name}")
    return value


def _mapping(data):
    reader = csv.reader(io.StringIO(data.decode("utf-8-sig")), delimiter="\t", strict=True)
    if next(reader, None) != ["label", "compound_id"]:
        raise ValueError("expected mapping header label<TAB>compound_id")
    labels, ids = {}, set()
    for row in reader:
        if len(row) != 2:
            raise ValueError(f"mapping line {reader.line_num}: expected two columns")
        label, cid = (_check(field, "mapping field") for field in row)
        if label in labels or cid in ids or cid.startswith("label:"):
            raise ValueError(f"mapping line {reader.line_num}: duplicate or ambiguous identity")
        labels[label] = cid
        ids.add(cid)
    return labels


def _read(stream):
    groups = {}
    for number, line in enumerate(stream, 1):
        try:
            term, description, members = line.decode("utf-8").rstrip("\r\n").split("\t", 2)
            body, _, direction = term.rpartition(" ")
            fields = body.split("::")
            if len(fields) != 5 or direction not in ("up", "down"):
                raise ValueError("expected five canonical drug fields followed by up or down")
            _check(fields[0], "label")
            for value in fields[1:]:
                if value:
                    _check(value, "context, time or dose")
            if fields[-1].endswith((" up", " down")):
                raise ValueError("ambiguous direction")
            sides = groups.setdefault(tuple(fields), {})
            if direction in sides:
                raise ValueError("duplicate direction")
            genes = members.split("\t")
            seen = set()
            for gene in genes:
                if not gene or not gene.isprintable() or any(c.isspace() for c in gene) or "," in gene:
                    raise ValueError("expected unweighted gene symbols")
                key = gene.casefold()
                if key in seen:
                    raise ValueError("duplicate gene")
                seen.add(key)
            if sides:
                other, _ = next(iter(sides.values()))
                if not seen.isdisjoint(g.casefold() for g in other.split("\t")):
                    raise ValueError("overlapping directions")
            sides[direction] = (members, dict(term=term, line=number, description=description,
                                             line_sha256=_digest(line), genes=len(genes)))
        except ValueError as exc:
            raise ValueError(f"GMT line {number}: {exc}") from exc
    return groups


def convert(gmt: Path, source: str, out: Path, *, mapping: Path | None = None,
            sha256: str | None = None) -> dict:
    """Write a new TSV and adjacent audit, returning a compact summary."""
    _check(source, "source")
    audit = out.with_name(out.name + ".audit.json")
    if out.exists() or audit.exists():
        raise FileExistsError("choose a new path for the TSV and audit")
    raw = gmt.read_bytes()
    checksum = _digest(raw)
    if sha256 is not None and checksum != sha256.lower():
        raise ValueError("input SHA-256 mismatch")
    map_data = mapping.read_bytes() if mapping is not None else None
    ids = _mapping(map_data) if map_data is not None else None
    with io.BytesIO(raw) as stream:
        if raw.startswith(b"\x1f\x8b"):
            with gzip.GzipFile(fileobj=stream) as decoded:
                groups = _read(decoded)
        else:
            if gmt.suffix == ".gz":
                raise ValueError("expected gzip data")
            groups = _read(stream)

    terms, omissions = [], Counter()
    pairs = rows = 0
    with TemporaryDirectory(dir=out.parent) as stage:
        table, report = Path(stage) / "table", Path(stage) / "audit"
        with table.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(HEADER)
            for fields, sides in sorted(groups.items()):
                label, cell_line, cell_type, time, dose = fields
                if len(sides) != 2:
                    reason = "missing_down" if "up" in sides else "missing_up"
                    omissions[reason] += 1
                    _, record = next(iter(sides.values()))
                    terms.append(dict(record, omitted=reason))
                    continue
                if ids is not None and label not in ids:
                    raise ValueError(f"unmapped paired label {label!r}")
                cid = ids[label] if ids is not None else _id("label:", source, label)
                profile = _id("gmt:", source, *fields)
                context = f"drug|line={quote(cell_line, safe='')}|type={quote(cell_type, safe='')}"
                pairs += 1
                for direction, sign in (("up", 1), ("down", -1)):
                    members, record = sides[direction]
                    terms.append(dict(record, profile_id=profile, compound_id=cid))
                    for gene in members.split("\t"):
                        writer.writerow((profile, cid, label, source, context, dose, time,
                                         gene, sign, "membership"))
                        rows += 1
        if not pairs:
            raise ValueError(f"no complete drug pairs, omitted {len(terms)} sets {dict(omissions)}")
        digest = hashlib.sha256()
        with table.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
        summary = dict(source=source, modality="drug", input_sha256=checksum,
                       mapping_sha256=_digest(map_data) if map_data is not None else None,
                       identity="mapping" if ids is not None else "exact_label_within_source",
                       output_sha256=digest.hexdigest(), pairs=pairs, rows=rows,
                       input_terms=len(terms), omitted_unpaired=sum(omissions.values()),
                       omitted_by_reason=dict(omissions))
        report.write_text(json.dumps(dict(summary, terms=terms, caveats=[
            "Only selected set membership is known. Unlisted genes remain unknown.",
            "Labels alone cannot establish chemical identity or recover upstream collisions.",
        ]), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        # Hard links create new files exclusively. Expose the table only with its audit.
        audit.hardlink_to(report)
        try:
            out.hardlink_to(table)
        except OSError:
            audit.unlink()
            raise
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--gmt", type=Path, required=True)
    parser.add_argument("--source", required=True, help="unique library and release identifier")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--mapping", type=Path)
    parser.add_argument("--sha256", help="expected SHA-256 of exact input bytes")
    try:
        print(json.dumps(convert(**vars(parser.parse_args())), sort_keys=True))
    except (ValueError, OSError, EOFError, csv.Error, zlib.error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
