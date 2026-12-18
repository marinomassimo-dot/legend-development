#!/usr/bin/env python3
r"""Compare exact, shared conditions in two LINCS releases from one verified run.

    python3 -B concordance_v2.py --out RUN --sha256 RECEIPT_SHA256 \
        --provenance A.tsv.provenance.tsv --provenance B.tsv.provenance.tsv

The expected receipt digest must come from the frozen run. Both provenance
files must have their original basenames and locked digests. Output is JSON
on stdout. No rankings are read or modified. Python 3.10+ standard library.
"""

import argparse
from collections import Counter, defaultdict
import csv
import json
import math
from pathlib import Path
import re
from statistics import correlation, mean, median

from benchmark_v2 import midranks
import compass_v2 as gc


SOURCES = ("GSE92742", "GSE70138")
STRATUM = ("context", "dose", "time", "program", "basis", "coverage")
KEY = re.compile(r"[A-Z]{14}-[A-Z]{10}-[A-Z]")
UNKNOWN = {"", "UNKNOWN", "NA", "N/A", "NONE", "NULL", "-666", "-666.0", "RESTRICTED"}
NUMBER = r"([+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*"
UNITS = {"dose": r"(?:[pnuµμm]?M|[pnuµμm]?mol/[lL]|[pnuµμm]?g/[mµu]?[lL])",
         "time": r"(?:[smhd]|sec(?:ond)?s?|min(?:ute)?s?|h(?:ou)?rs?|days?)"}


def known(value, kind):
    """Require a positive nominal quantity with units. Matching keeps the literal text."""
    match = re.fullmatch(NUMBER + UNITS[kind], value, flags=re.IGNORECASE)
    return bool(match and 0 < float(match.group(1)) < math.inf)


def provenance(paths, inputs):
    signatures, files = {}, {}
    for path in paths:
        if not path.name.endswith(".provenance.tsv") or gc.digest(path) != inputs.get(path.name):
            raise ValueError(f"Unverified provenance {path.name}")
        source = None
        for row in gc.records(path, gc.META + ["measured", "inferred"]):
            if "inchi_key" not in row:
                raise ValueError("Missing inchi_key column")
            if row["source"] not in SOURCES or source not in (None, row["source"]):
                raise ValueError("Unexpected or mixed provenance source")
            source = row["source"]
            pair = source, row["profile_id"]
            if pair in signatures:
                raise ValueError(f"Duplicate provenance signature {pair}")
            signatures[pair] = row
        if not source or source in files:
            raise ValueError("Expected one nonempty provenance file per release")
        files[source] = path.name
    if set(files) != set(SOURCES):
        raise ValueError("Both LINCS provenance files are required")
    return signatures, files


def eligibility(signatures):
    """Exclude unresolved identities before looking at scores or condition overlap."""
    aliases, keys, owners = defaultdict(set), defaultdict(set), defaultdict(set)
    for (source, _), row in signatures.items():
        pid, key = row["compound_id"], row["inchi_key"]
        aliases[pid].add(row["compound"])
        if KEY.fullmatch(key):
            keys[pid].add(key)
            owners[source, key].add(pid)

    counts = {s: Counter() for s in SOURCES}
    keep = set()
    for pair, row in signatures.items():
        source, _ = pair
        pid, key = row["compound_id"], row["inchi_key"]
        if len(aliases[pid]) > 1:
            reason = "conflicting_alias_for_id"
        elif len(keys[pid]) > 1:
            reason = "conflicting_key_for_id"
        elif key.upper() in UNKNOWN:
            reason = "missing_key"
        elif not KEY.fullmatch(key):
            reason = "invalid_full_key"
        elif len(owners[source, key]) > 1:
            reason = "multiple_ids_for_key_in_release"
        elif row["context"].upper() in UNKNOWN:
            reason = "unknown_context"
        elif not known(row["dose"], "dose"):
            reason = "unknown_or_unitless_dose"
        elif not known(row["time"], "time"):
            reason = "unknown_or_unitless_time"
        else:
            keep.add(pair)
            continue
        counts[source][reason] += 1
    return keep, counts


def collect(rows, signatures, eligible, programs):
    """One median per source, full key and exact stratum, preserving repeated signatures."""
    seen = set()
    values = {s: defaultdict(list) for s in SOURCES}
    unscored = Counter()
    for row in rows:
        source = row["source"]
        if source not in SOURCES:
            continue
        pair = source, row["profile_id"]
        sig = signatures.get(pair)
        if not sig or any(row[k] != sig[k] for k in gc.META):
            raise ValueError(f"Profile and provenance metadata differ at {pair}")
        token = pair, row["program"]
        if token in seen or row["program"] not in programs:
            raise ValueError(f"Repeated or unplanned profile program at {pair}")
        seen.add(token)
        if pair not in eligible:
            continue
        if row["score"] == "":
            unscored[source] += 1
            continue
        condition = (sig["inchi_key"],) + tuple(row[f] for f in STRATUM)
        values[source][condition].append(gc.valid_number(row["score"]))
    if len(seen) != len(signatures) * len(programs):
        raise ValueError("Missing signature or program in verified profiles")
    return values, unscored


def metrics(x, y):
    """Paired Lin concordance using population moments and Spearman with tied ranks."""
    n = len(x)
    if n != len(y) or not n:
        raise ValueError("A nonempty paired roster is required")
    signs = Counter("zero" if not a or not b else "positive" if a > 0 and b > 0
                    else "negative" if a < 0 and b < 0 else "opposite" for a, b in zip(x, y))
    same = signs["positive"] + signs["negative"]
    nonzero = n - signs["zero"]
    rho = ccc = None
    if n > 1:
        mx, my = mean(x), mean(y)
        denominator = sum((a - mx)**2 + (b - my)**2 for a, b in zip(x, y)) + n * (mx - my)**2
        if denominator:
            ccc = 2 * sum((a - mx) * (b - my) for a, b in zip(x, y)) / denominator
        if len(set(x)) > 1 and len(set(y)) > 1:
            rho = correlation(midranks(x), midranks(y))
    top = None
    if n > 10:
        def leaders(scores):
            cutoff = sorted(scores, reverse=True)[9]
            return {i for i, score in enumerate(scores) if score >= cutoff}
        left, right = leaders(x), leaders(y)
        top = dict(overlap=len(left & right), sizes=dict(zip(SOURCES, [len(left), len(right)])),
                   all_included_by_ties=max(len(left), len(right)) == n)
    return dict(shared_keys=n, medians=dict(zip(SOURCES, [median(x), median(y)])),
                median_absolute_difference=median(abs(a-b) for a, b in zip(x, y)),
                both_positive=signs["positive"], both_negative=signs["negative"],
                opposite=signs["opposite"], either_zero=signs["zero"], nonzero_pairs=nonzero,
                sign_concordance=same / nonzero if nonzero else None,
                lin_concordance=ccc, spearman=rho, top10=top)


def harmonized(values):
    """Sensitivity for the two source spellings of nominal micromolar doses."""
    result = {s: defaultdict(list) for s in SOURCES}
    for source, entries in values.items():
        for key, scores in entries.items():
            match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?) (?:um|µM|uM|μM)", key[2])
            if match:
                # Numeric identity only. No mass conversion, rounding or binning.
                whole, _, fraction = match.group(1).partition(".")
                dose = str(int(whole))
                if fraction.rstrip("0"):
                    dose += "." + fraction.rstrip("0")
                key = (*key[:2], dose + " uM", *key[3:])
            result[source][key].extend(scores)
    return result


def summarize(values):
    left, right = (values[s] for s in SOURCES)
    matched = left.keys() & right.keys()
    roster = defaultdict(list)
    for key in sorted(matched):
        roster[key[1:]].append(key)
    results = []
    for stratum, keys in sorted(roster.items()):
        x, y = ([median(vals[k]) for k in keys] for vals in (left, right))
        results.append(dict(zip(STRATUM, stratum), **metrics(x, y),
                            profiles={s: sum(len(values[s][k]) for k in keys) for s in SOURCES},
                            within_condition_sign_conflicts={
                                s: sum(min(values[s][k]) < 0 < max(values[s][k]) for k in keys)
                                for s in SOURCES}))
    # Each step counts distinct shared tuples at its own granularity, not attrition.
    overlap = {}
    for i, name in enumerate(("inchi_key", *STRATUM), 1):
        overlap[name] = len({k[:i] for k in left} & {k[:i] for k in right})
    reason = None
    if not matched:
        if not left or not right:
            reason = "At least one release has no eligible scored condition"
        else:
            first = next(field for field, n in overlap.items() if not n)
            reason = f"No shared tuple after requiring exact {first}"
    return dict(shared_tuple_counts=overlap, matched_conditions=len(matched),
                unmatched_conditions={s: len(values[s]) - len(matched) for s in SOURCES},
                no_match_reason=reason, strata=results)


def compare(folder, expected, paths):
    gc.verify(folder, expected)
    lock = gc.read(folder / "plan.lock.json")
    signatures, files = provenance(paths, lock["inputs"])
    eligible, exclusions = eligibility(signatures)
    rows = gc.records(folder / "profiles.tsv", gc.META + list(STRATUM[3:]))
    values, unscored = collect(rows, signatures, eligible, lock["programs"]["programs"])
    report = summarize(values)
    report["nominal_uM_sensitivity"] = summarize(harmonized(values))
    report.update(receipt_sha256=expected, provenance_sha256={s: lock["inputs"][files[s]] for s in SOURCES},
                  signatures={s: sum(k[0] == s for k in signatures) for s in SOURCES},
                  eligible_signatures={s: sum(k[0] == s for k in eligible) for s in SOURCES},
                  excluded_signatures=exclusions,
                  eligible_unscored_program_rows={s: unscored[s] for s in SOURCES},
                  rules=[
                      "One exclusion per signature, identities checked before exposure.",
                      "Shared tuple counts use progressively longer keys and can increase.",
                      "One median signed score per exact condition per release. No averaging across strata.",
                      "Sign agreement omits zeros. Undefined correlations are null. Small rosters are descriptive.",
                      "Top ten uses the shared roster and includes cutoff ties. Withheld for ten or fewer.",
                      "Literal dose and time in primary. Sensitivity equates um, uM, μM, µM and decimal zeros.",
                      "Nominal concentration does not establish free exposure.",
                      "Cells, signatures and releases may be dependent. No independent replication or efficacy claim.",
                  ])
    # Check the same locked bytes after reading the two sidecars and profile table.
    gc.verify(folder, expected)
    if any(gc.digest(path) != lock["inputs"][path.name] for path in paths):
        raise ValueError("Provenance changed while comparing")
    return report


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("--out", type=Path, required=True, help="Verified run directory")
    cli.add_argument("--sha256", required=True, help="Expected receipt.json digest")
    cli.add_argument("--provenance", type=Path, required=True, action="append",
                     help="Locked .provenance.tsv file, once per release")
    args = cli.parse_args(argv)
    try:
        print(json.dumps(compare(args.out, args.sha256, args.provenance), indent=2, allow_nan=False))
    except (OSError, KeyError, ValueError, TypeError, csv.Error) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
