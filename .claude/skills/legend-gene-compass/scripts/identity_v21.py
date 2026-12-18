#!/usr/bin/env python3
r"""Audit LINCS names and structures within each release in a frozen Gene Compass 2.0 run.

    python3 -B identity_v21.py --out RUN --sha256 RECEIPT_SHA256 \
        --provenance A.tsv.provenance.tsv --provenance B.tsv.provenance.tsv

Supply the trusted receipt digest and the original locked provenance files. The
audit prints JSON. A name defines a diagnostic comparison only. Results and
identity flags stay keyed by release and perturbation ID. Python 3.10+.
"""

import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
from statistics import median

import compass_v2 as gc
from concordance_v2 import KEY, SOURCES, STRATUM, UNKNOWN, known, provenance


def _identities(signatures):
    """Reject inconsistent ID metadata even when the conflicting profiles lack scores."""
    labels = {s: defaultdict(dict) for s in SOURCES}
    seen = {}
    for (source, _), row in signatures.items():
        pid, name, key = row["compound_id"], row["compound"], row["inchi_key"]
        if seen.setdefault((source, pid), (name, key)) != (name, key):
            raise ValueError(f"Inconsistent name or InChIKey for {source} {pid}")
        labels[source][name][pid] = key if KEY.fullmatch(key) else None

    flags, totals = {}, {}
    for source, names in labels.items():
        counts = dict(labels=len(names), multiple_ids=0,
                      multiple_known_full_keys=0, multiple_known_first_blocks=0)
        id_flags = Counter(single_id=0, incomplete_key=0, same_key_multiple_ids=0, conflicting_structure=0)
        for entries in names.values():
            keys = set(entries.values()) - {None}
            counts["multiple_ids"] += len(entries) > 1
            counts["multiple_known_full_keys"] += len(keys) > 1
            counts["multiple_known_first_blocks"] += len({k[:14] for k in keys}) > 1
            if len(keys) > 1:
                code = "conflicting_structure"
            elif None in entries.values():
                code = "incomplete_key"
            elif len(entries) > 1:
                code = "same_key_multiple_ids"
            else:
                code = "single_id"
            id_flags[code] += len(entries)
            for pid in entries:
                flags[source, pid] = code
        counts["id_flags"] = id_flags
        counts["ids"] = sum(id_flags.values())
        counts["ids_without_valid_key"] = sum(k is None for group in names.values() for k in group.values())
        totals[source] = counts
    return labels, flags, totals


def _collect(rows, signatures, programs):
    """Bind every program row to one locked signature before testing comparability."""
    seen = set()
    scores = {s: defaultdict(lambda: defaultdict(list)) for s in SOURCES}
    coverage = {s: Counter(scored_known_exposure=0, unknown_exposure=0, unscored=0) for s in SOURCES}
    for row in rows:
        source = row["source"]
        if source not in SOURCES:
            continue
        token = source, row["profile_id"]
        sig = signatures.get(token)
        if not sig or any(row[k] != sig[k] for k in gc.META):
            raise ValueError(f"Profile and provenance metadata differ at {token}")
        program = row["program"]
        if (token, program) in seen or program not in programs:
            raise ValueError(f"Repeated or unplanned profile program at {token}")
        seen.add((token, program))
        if row["score"] == "":
            coverage[source]["unscored"] += 1
            continue
        value = gc.valid_number(row["score"])
        if row["context"].upper() in UNKNOWN or not all(known(row[k], k) for k in ("dose", "time")):
            coverage[source]["unknown_exposure"] += 1
            continue
        coverage[source]["scored_known_exposure"] += 1
        condition = (row["compound"],) + tuple(row[k] for k in STRATUM)
        scores[source][condition][row["compound_id"]].append(value)
    if len(seen) != len(signatures) * len(programs):
        raise ValueError("Missing signature or program in verified profiles")
    return scores, coverage


def _comparisons(labels, scores, programs):
    """Only the block diagnostic pools scores within a known connectivity block."""
    def counters():
        return {p: dict(total=0, opposite=0, any_zero=0) for p in programs}

    def count(bucket, values):
        opposite = min(values) < 0 < max(values)
        bucket["total"] += 1
        bucket["opposite"] += opposite
        bucket["any_zero"] += 0 in values
        return opposite

    blocks, pairs, repeats = counters(), counters(), counters()
    compared, opposed = set(), set()
    for condition, by_id in scores.items():
        name, *stratum = condition
        program = stratum[STRATUM.index("program")]
        by_block = defaultdict(list)
        for pid, values in by_id.items():
            if len(values) == 2:
                count(repeats[program], values)
            key = labels[name][pid]
            if key:
                by_block[key[:14]].extend(values)
        if len(by_block) < 2:
            continue
        compared.add(name)
        medians = [median(group) for group in by_block.values()]
        if count(blocks[program], medians):
            opposed.add(name)
        if len(by_id) == 2 and all(len(v) == 1 for v in by_id.values()):
            count(pairs[program], medians)

    summary = dict(total=sum(c["total"] for c in blocks.values()), labels=len(compared),
                   opposite=sum(c["opposite"] for c in blocks.values()), opposite_labels=len(opposed),
                   by_program=blocks)
    return dict(first_block_conditions=summary,
                two_id_first_block_pairs=pairs, same_id_repeat_pairs=repeats)


def audit(folder, expected, paths):
    """Return ID flags and an aggregate report, with both releases checked against one receipt."""
    folder, paths = Path(folder), tuple(map(Path, paths))
    gc.verify(folder, expected)
    lock = gc.read(folder / "plan.lock.json")
    programs = lock["programs"]["programs"]
    inputs = lock["inputs"]
    signatures, files = provenance(paths, inputs)
    labels, flags, totals = _identities(signatures)
    rows = gc.records(folder / "profiles.tsv", gc.META + ["program", "basis", "coverage"])
    scores, coverage = _collect(rows, signatures, programs)
    for source in SOURCES:
        totals[source].update(signatures=sum(s == source for s, _ in signatures),
                              program_rows=coverage[source],
                              **_comparisons(labels[source], scores[source], programs))

    gc.verify(folder, expected)
    if any(gc.digest(path) != inputs[path.name] for path in paths):
        raise ValueError("Provenance changed during identity audit")
    return flags, dict(receipt_sha256=expected, provenance_sha256={s: inputs[files[s]] for s in SOURCES},
                       sources=totals, rules=[
                           "Names are literal within a release. Only well-formed full InChIKeys supply blocks.",
                           "Match exact " + ", ".join(STRATUM) + " within release. Skip unscored and unknown exposure.",
                           "Compare medians of scored signatures per known first block within a name and condition.",
                           "Opposite requires both signs. A zero alone with either sign is not opposite.",
                           "Two-ID sensitivity requires two blocks and exactly one score per ID.",
                           "Repeat baseline uses exactly two scores for the same ID, even without a key.",
                           "Dependent descriptive comparisons. No attribution to structure or independent replication.",
                       ])


def identity_flags(folder, expected, paths):
    """Return {(source, compound_id): code} for all LINCS IDs, including unscored ones.

    Within each literal name and release the first applicable code wins.
    conflicting_structure means multiple distinct known full InChIKeys.
    incomplete_key means at least one key is missing or malformed.
    same_key_multiple_ids means all IDs share one well-formed full key.
    single_id means one ID with a well-formed full key. Neither key syntax
    nor name uniqueness verifies material identity.
    """
    return audit(folder, expected, paths)[0]


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("--out", type=Path, required=True, help="Verified run directory")
    cli.add_argument("--sha256", required=True, help="Expected receipt.json digest")
    cli.add_argument("--provenance", type=Path, required=True, action="append",
                     help="Locked .provenance.tsv file, once per release")
    args = cli.parse_args(argv)
    try:
        _, report = audit(args.out, args.sha256, args.provenance)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (OSError, KeyError, ValueError, TypeError, csv.Error) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
