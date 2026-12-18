"""Replay the published GSE110256 plasticity screen and compare two RNA scores.

Use the frozen rules in gene_compass_screen_20261215/plan.md. The alternate
reference flags describe the original joint rule. They are dependent sensitivity
checks on one exposure per compound. No treated WWOX arm, functional outcome
or independent replication is available. The comparison is descriptive.
"""

import argparse
import csv
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import io
import json
from pathlib import Path
from statistics import correlation
import sys


DEFAULT_DATA = (Path(__file__).resolve().parents[4] /
                "disease-models/wwox/research/drug_repurposing/gene_compass_screen_20261215")
OMISSIONS = 9
STAGES = ("core", "support", "compensation", "physiology", "activity", "stress")
META = {"compound", "gsm", "nominal_uM"}
GUARDS = ("NPTX2", "NPY", "HSPB6", "SLC2A4")
SUPPORT = ("GAMT", "SLC16A7")
PANEL = ("other_IEG", "glycolysis", "respiration", "synapse", "ISR", "heat")
SCREEN = (META | set(PANEL) | {"through_" + stage for stage in STAGES} |
          {"route", "core_value", "passes", "ratio", "omit", "block_n", "block", "robust"})
EFFECTS = META | {"ARC", "EGR1", *SUPPORT, *GUARDS}


def read_table(path, required, route=None):
    """Hash the same bytes we parse and key rows within a route by accession."""
    raw = path.read_bytes()
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8")), delimiter="\t")
    names = reader.fieldnames or []
    if len(set(names)) != len(names) or not required.issubset(names):
        raise ValueError(f"{path.name} has duplicate or missing columns")
    index = {}
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"{path.name} malformed row {reader.line_num}")
        if route is not None and row["route"] != route:
            continue
        key = row["gsm"]
        if not key or key in index:
            raise ValueError(f"{path.name} missing or duplicate gsm {key!r}")
        index[key] = row
    if not index:
        raise ValueError(f"{path.name} has no eligible rows")
    return index, sha256(raw).hexdigest()


def number(row, field):
    try:
        value = Decimal(row[field])
    except InvalidOperation as error:
        raise ValueError(f"{row['gsm']} invalid {field}") from error
    if not value.is_finite():
        raise ValueError(f"{row['gsm']} nonfinite {field}")
    return value


def evaluate(screen, effects):
    """Recompute the original gates with exact decimal input at deposited precision."""
    gsm = screen["gsm"]
    if any(not effects[k].strip() or effects[k] != screen[k] for k in META):
        raise ValueError(f"{gsm} exposure metadata mismatch")
    e = {k: number(effects, k) for k in EFFECTS - META}
    p = {k: number(screen, k) for k in PANEL}
    raw = min(e["ARC"], e["EGR1"])
    if raw != number(screen, "core_value"):
        raise ValueError(f"{gsm} inconsistent core value")
    margin = raw - p["other_IEG"]
    floor = Decimal("0.15")
    magnitude = raw >= Decimal("0.25")
    support = [e[k] for k in SUPPORT]
    gates = (
        magnitude and margin >= floor,
        min(support) >= -floor and max(support) >= floor,
        min(e[k] for k in GUARDS) >= -floor,
        min(p[k] for k in ("glycolysis", "respiration", "synapse")) >= -floor,
        (Decimal("-0.25") <= p["other_IEG"] <= Decimal("0.50")
         and max(e["ARC"], e["EGR1"]) >= Decimal("-0.25")),
        max(p["ISR"], p["heat"]) <= Decimal("0.25"),
    )
    through = {}
    for i, stage in enumerate(STAGES, 1):
        passed = all(gates[:i])
        through[stage] = passed
        if screen["through_" + stage] != str(int(passed)):
            raise ValueError(f"{gsm} {stage} inconsistent at deposited precision")
    primary = all(gates)
    if screen["passes"] != str(int(primary)):
        raise ValueError(f"{gsm} inconsistent primary flag")

    omit = int(screen["omit"])
    n = int(screen["block_n"])
    if not 0 <= omit <= OMISSIONS or not 0 <= n <= OMISSIONS or screen["ratio"] not in ("0", "1"):
        raise ValueError(f"{gsm} invalid sensitivity flag")
    if screen["block"] not in (("0", "1") if n else ("NA",)):
        raise ValueError(f"{gsm} invalid block flag")
    block = bool(int(screen["block"])) if n else None
    ratio = screen["ratio"] == "1"
    robust = primary and ratio and omit == OMISSIONS and block is True
    if screen["robust"] != str(int(robust)):
        raise ValueError(f"{gsm} inconsistent robustness flag")
    return dict(gsm=gsm, minimum=raw, margin=margin, magnitude=magnitude, through=through,
                primary=primary, ratio=ratio, omit=omit, block_n=n, block=block, robust=robust)


def midranks(scores):
    """Descending one-based average ranks. Include all boundary ties in top sets."""
    order = sorted(range(len(scores)), key=scores.__getitem__, reverse=True)
    ranks = [None] * len(scores)
    first = 0
    while first < len(order):
        end = first + 1
        while end < len(order) and scores[order[first]] == scores[order[end]]:
            end += 1
        for position in range(first, end):
            ranks[order[position]] = (first + 1 + end) / 2
        first = end
    return ranks


def stability(rows):
    """All alternate flags refer to the full original rule, never to a score alone."""
    return dict(n=len(rows), primary=sum(r["primary"] for r in rows),
                ratio_pass=sum(r["ratio"] for r in rows),
                omit_any=sum(r["omit"] > 0 for r in rows),
                omit_all=sum(r["omit"] == OMISSIONS for r in rows),
                block_available=sum(r["block"] is not None for r in rows),
                block_missing=sum(r["block"] is None for r in rows),
                block_pass=sum(r["block"] is True for r in rows),
                robust=sum(r["robust"] for r in rows))


def benchmark(folder=DEFAULT_DATA, top=10, details=False):
    screen, screen_hash = read_table(folder / "screen.tsv", SCREEN, route="plasticity")
    effects, effects_hash = read_table(folder / "effects.tsv", EFFECTS)
    if screen.keys() != effects.keys():
        raise ValueError("screen and effects GSM sets differ")
    rows = [evaluate(screen[g], effects[g]) for g in sorted(screen)]
    if not 1 <= top <= len(rows):
        raise ValueError("top must be between 1 and the number of exposures")
    subsets = {}
    for name in ("minimum", "margin"):
        scores = [r[name] for r in rows]
        cutoff = sorted(scores, reverse=True)[top - 1]
        subsets[name] = [r for r in rows if r[name] >= cutoff]
        for row, rank in zip(rows, midranks(scores)):
            row[name + "_rank"] = rank

    raw_ranks = [r["minimum_rank"] for r in rows]
    margin_ranks = [r["margin_rank"] for r in rows]
    varying = len(set(raw_ranks)) > 1 and len(set(margin_ranks)) > 1

    def summary(row):
        return {k: float(v) if isinstance(v, Decimal) else v for k, v in row.items()}

    result = {
        "screen": "GSE110256 plasticity, reference culture RNA",
        "sha256": {"screen.tsv": screen_hash, "effects.tsv": effects_hash},
        "scope": ("One library per exposure. Sensitivity flags evaluate the original joint rule "
                  "on shared data. No independent validation or functional efficacy endpoint."),
        "scores": {"minimum": "min(ARC, EGR1)", "margin": "minimum - other_IEG"},
        "ranking": "Descending midranks across all exposures, with all cutoff ties included.",
        "spearman": round(correlation(raw_ranks, margin_ranks), 9) if varying else None,
        "funnel": {"exposures": len(rows), "minimum_ge_0.25": sum(r["magnitude"] for r in rows),
                   "also_margin_ge_0.15": sum(r["through"]["core"] for r in rows),
                   "also_support": sum(r["through"]["support"] for r in rows),
                   "all_primary_checks": sum(r["primary"] for r in rows),
                   "robust": sum(r["robust"] for r in rows)},
        "through": {stage: sum(r["through"][stage] for r in rows) for stage in STAGES},
        "reference_checks": {"ratio": "median-ratio normalization",
                             "omit": "single vehicle omissions passing out of nine",
                             "block": "sequencing identifier proxy, null when unavailable"},
        "all": stability(rows),
        "primary_passes": [summary(r) for r in rows if r["primary"]],
        "top": {"requested": top, **{k: stability(v) for k, v in subsets.items()},
                "overlap": len({r["gsm"] for r in subsets["minimum"]} &
                               {r["gsm"] for r in subsets["margin"]})},
    }
    if details:
        result["rows"] = list(map(summary, rows))
    return result


def main(argv=None, out=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA,
                        help="Directory holding the deposited screen.tsv and effects.tsv")
    parser.add_argument("--top", type=int, default=10, help="Top set size before expanding ties")
    parser.add_argument("--details", action="store_true", help="Include scores and flags in GSM order")
    args = parser.parse_args(argv)
    try:
        result = benchmark(args.data, args.top, args.details)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False), file=sys.stdout if out is None else out)


if __name__ == "__main__":
    main()
