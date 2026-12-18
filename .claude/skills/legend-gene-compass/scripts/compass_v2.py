#!/usr/bin/env python3
"""Lock a public directional screen, then project and verify it offline."""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
from itertools import groupby
import json
import math
from pathlib import Path
import re
import platform
import importlib.metadata
from bisect import bisect_right
from statistics import median, mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CORTEX_PLAN = "74dfcf3e5e04ecaf7435304731ea5aa3d040243cdfc7584211ae74373387453c"
CONFIG = HERE.parent / "references/screening.json"
CORTEX = HERE.parents[3] / "disease-models/wwox/research/drug_repurposing/gene_compass_screen_20261215"
META = "profile_id compound_id compound source context dose time".split()
LONG = META + ["gene", "effect", "evidence"]
KEY = ["source", "context", "program", "basis", "coverage"]
AUDIT = "passes robust fail ratio omit block_n block same_drug_ge any_drug_ge draws".split()
PROFILE = META + ["program", "basis", "coverage", "missing", "inferred", "core", "margin",
                  "score", "core_floor", "support_best", "preserve_falls", "stress_mean",
                  "energy_mean", "aligned", "opposed", "isoform_status", "isoform_flags",
                  "unit_type", "estimand_class", "scope", "direction_frame", "core_n", "core_total",
                  "background_n", "background_total", "trace"] + ["v1_" + k for k in AUDIT]
OUTPUT = KEY + ["estimand_class", "compound_id", "compound", "profiles", "conditions", "scored", "positive",
                "sign_conflict", "within_condition_conflict", "omit_flip", "preserve_fall_profiles", "score", "low", "high", "rank",
                "raw_core", "raw_rank", "weakest_rank", "top10_stable", "status"]


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def save(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, sort_keys=True, indent=2, allow_nan=False)
        f.write("\n")


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def check(plan):
    if (set(plan) != {"version", "context", "programs", "preserve", "watch", "stress", "energy"}
            or plan["version"] != "2.0" or not plan["context"] or not plan["programs"]):
        raise ValueError("Expected a complete 2.0 plan")
    groups = [plan[k] for k in ("preserve", "watch", "stress", "energy")]
    for name, rule in plan["programs"].items():
        if (not re.fullmatch(r"[a-z0-9_-]+", name)
                or set(rule) != {"up", "down", "support", "background", "aggregation"}
                or rule["aggregation"] not in ("minimum", "median")):
            raise ValueError("Invalid program")
        groups.extend(rule[k] for k in ("up", "down", "support", "background"))
        core = rule["up"] + rule["down"]
        disjoint = core + rule["support"] + rule["background"]
        if (not core or len(set(disjoint)) != len(disjoint)
                or set(core) & set(plan["preserve"] + plan["watch"])):
            raise ValueError("Empty, conflicting or protected direction")
    for genes in groups:
        if (not isinstance(genes, list) or len(genes) != len(set(genes))
                or any(not re.fullmatch(r"[A-Z0-9_.-]+", g) for g in genes)):
            raise ValueError("Use arrays of unique exact uppercase gene symbols")


def records(path, required):
    with path.open(encoding="utf-8", newline="") as stream:
        table = csv.DictReader(stream, delimiter="\t")
        names = table.fieldnames or []
        if len(set(names)) != len(names) or not set(required) <= set(names):
            raise ValueError(f"{path.name} requires unique headers including {required}")
        for row in table:
            if None in row or None in row.values() or any(not row[k].strip() for k in required):
                raise ValueError(f"{path.name} malformed row {table.line_num}")
            yield row


def valid_number(x):
    v = float(x)
    if not math.isfinite(v) or v == -666:
        raise ValueError("Non-finite or sentinel effect")
    return v


def long_profiles(path):
    rows = records(path, LONG)
    seen = set()
    provenance = Path(str(path) + ".provenance.tsv")
    expected = {}
    if provenance.exists():
        for r in records(provenance, META + ["measured", "inferred"]):
            key = r["source"], r["profile_id"]
            if key in expected:
                raise ValueError(f"Duplicate provenance {key}")
            expected[key] = r
    audit_path = Path(str(path) + ".audit.json")
    audit = read(audit_path) if audit_path.exists() else None
    dense_path = Path(str(path) + ".metadata.json")
    dense = read(dense_path) if dense_path.exists() else None
    if dense and (dense["output_sha256"] != digest(path) or dense["empty_profiles"]):
        raise ValueError("Missing or altered continuous profiles")
    if audit and audit["output_sha256"] != digest(path):
        raise ValueError("Membership output differs from import audit")
    for key, group in groupby(rows, lambda r: (r["source"], r["profile_id"])):
        if key in seen:
            raise ValueError(f"Non-contiguous profile {key}")
        seen.add(key)
        meta, shifts = None, {}
        for row in group:
            data = {k: row[k] for k in META}
            if any(data[k] != data[k].strip() for k in META):
                raise ValueError(f"Padded metadata {key}")
            if meta is not None and meta != data:
                raise ValueError(f"Inconsistent metadata {key}")
            meta = data
            gene, kind, value = row["gene"], row["evidence"], valid_number(row["effect"])
            if gene != gene.strip() or gene in shifts:
                raise ValueError(f"Repeated or padded gene {key} {gene}")
            if kind not in ("measured", "inferred", "membership") or (
                    kind == "membership" and abs(value) != 1):
                raise ValueError(f"Invalid evidence {key}")
            shifts[gene] = value, kind
        if len({k == "membership" for v, k in shifts.values()}) != 1:
            raise ValueError(f"Mixed membership and continuous input {key}")
        if key[0] == "GSE110256":
            raise ValueError("Reserved source GSE110256 requires --cortex")
        if key[0] in ("GSE92742", "GSE70138") or provenance.exists():
            if key not in expected:
                raise ValueError(f"Missing signature provenance {key}")
            item = expected.pop(key)
            counts = Counter(k for v, k in shifts.values())
            if (any(item[k] != meta[k] for k in META) or counts["membership"]
                    or any(int(item[k]) != counts[k] for k in ("measured", "inferred"))):
                raise ValueError(f"Signature metadata or counts differ {key}")
        if key[0] == "Ginkgo-ReFRAME-continuous" or dense:
            if not dense or key[0] != dense["source"] or any(
                    k != "measured" for v, k in shifts.values()):
                raise ValueError("Missing continuous source metadata")
        if key[0] == "Ginkgo-ReFRAME" or audit:
            if not audit or audit["source"] != key[0] or not all(
                    k == "membership" for v, k in shifts.values()):
                raise ValueError("Missing or inconsistent membership provenance")
        yield meta, shifts, {}
    if (expected or (audit and audit["pairs"] != len(seen))
            or (dense and dense["profiles"] != len(seen))):
        raise ValueError("Profile coverage differs from sidecar")
    if not seen:
        raise ValueError("Empty input")


def cortex_profiles(folder):
    from masked_v2 import cortical_shifts
    by_gene, med, ids, controls, _, _ = cortical_shifts(folder)
    eligible = {r["gene"] for r in records(CORTEX / "coverage.tsv", ["gene", "usable"])
                if r["usable"] == "1"}
    if any(med.get(g, 0) < 1 for g in eligible):
        raise ValueError("Invalid vehicle coverage")
    matched = {}
    for r in records(CORTEX / "matched.tsv", ["gsm", "route", "same_drug_ge", "any_drug_ge"]):
        key = r["gsm"], r["route"]
        if key in matched:
            raise ValueError("Duplicate cortical match")
        matched[key] = r
    audit = {}
    for name in ("screen.tsv", "vehicles.tsv"):
        for r in records(CORTEX / name, ["gsm", "compound", "route", "passes", "robust"]):
            key = r["gsm"], r["route"]
            if key in audit:
                raise ValueError("Duplicate cortical audit")
            audit[key] = r
    for i, gsm in enumerate(ids + sorted(controls)):
        control = gsm in controls
        r = audit[gsm, "plasticity"]
        checks = {}
        for p in ("inhibition", "axonal", "plasticity"):
            source = audit.pop((gsm, p))
            if r["compound"] != source["compound"] or r["nominal_uM"] != source["nominal_uM"]:
                raise ValueError("Cortical metadata mismatch")
            row = {k: source[k] for k in ("passes", "robust", "fail", "ratio", "omit",
                                            "block", "block_n", "core_value")}
            if not control:
                null = matched.pop((gsm, p))
                if null["compound"] != r["compound"] or null["core_value"] != source["core_value"]:
                    raise ValueError("Matched control mismatch")
                row.update({k: null[k] for k in ("same_drug_ge", "any_drug_ge", "draws")})
            checks[p] = row
        values = {g: (float(controls[gsm][g] if control else by_gene[g][i]), "measured")
                  for g in eligible}
        meta = dict(zip(META, [gsm, gsm, r["compound"], "GSE110256", "DIV21",
                               "vehicle" if control else r["nominal_uM"] + " uM", "8 h"]))
        yield meta, values, checks
    if audit or matched:
        raise ValueError("Orphan cortical rows")


def evaluate(meta, shifts, plan, program, checks):
    rule = plan["programs"][program]
    core = rule["up"] + rule["down"]
    bg = rule["background"]
    genes = sorted(set(core + bg + rule["support"] + plan["preserve"] + plan["watch"]
                       + plan["stress"] + plan["energy"]))
    available = {g: shifts[g][0] for g in genes if g in shifts}
    inferred = sorted(g for g in available if shifts[g][1] == "inferred")
    sparse = next(iter(shifts.values()))[1] == "membership"
    signed = {g: available[g] * (-1 if g in rule["down"] else 1) for g in core if g in available}
    missing = sorted(set(genes) - set(available))
    required = core + bg
    # Keep profiles with different evidence or missing backgrounds in separate lists.
    coverage = "".join(shifts[g][1][0] if g in shifts else "-" for g in required)
    basis = "inferred_input" if inferred else "measured"
    score = center = margin = floor = None
    if sparse:
        basis, coverage = "membership_only", "thresholded"
    elif len(signed) < len(core):
        basis = "incomplete_core"
    else:
        floor = min(signed.values())
        center = floor if rule["aggregation"] == "minimum" else median(signed.values())
        if not bg:
            score = center
        else:
            rivals = [available[g] for g in bg if g in available]
            if len(rivals) == len(bg):
                margin = score = center - mean(rivals)
            elif len(rivals) >= 2 and len(rivals) * 5 >= len(bg) * 4:
                basis += "_partial_background"
                score = center - mean(rivals)
            else:
                basis = "incomplete_background"
    # A relative margin can look good when the entire panel falls.
    # Require positive movement as well as selectivity for a positive queue score.
    if bg and score is not None:
        margin = score
        score = min(center, margin)

    def module(k):
        if not sparse and plan[k] and all(g in available for g in plan[k]):
            return mean(available[g] for g in plan[k])
    audit = checks.get(program, {})
    if audit and abs(float(audit["core_value"]) - center) > .00000051:
        raise ValueError(f"Deposited core mismatch {meta['profile_id']} {program}")
    return dict(meta, program=program, basis=basis, coverage=coverage, missing=",".join(missing),
                inferred=",".join(inferred), core=center, margin=margin, score=score,
                core_floor=floor, support_best=None if sparse else max(
                    (available[g] for g in rule["support"] if g in available), default=None),
                preserve_falls=",".join(g for g in plan["preserve"] if g in available and available[g] < 0),
                stress_mean=module("stress"), energy_mean=module("energy"),
                aligned=",".join(g for g, v in signed.items() if v > 0),
                opposed=",".join(g for g, v in signed.items() if v < 0),
                isoform_status="unresolved", isoform_flags="gene_only",
                unit_type="vehicle" if audit and meta["dose"] == "vehicle" else "exposure",
                estimand_class="DESCRIPTIVE" if sparse else "PROJECTION", scope="bulk",
                direction_frame="signed_program", core_n=len(signed), core_total=len(core),
                background_n=sum(g in available for g in bg), background_total=len(bg),
                **{"v1_" + k: audit.get(k, "NA") for k in AUDIT},
                trace="|".join(f"{g}={v:.9g}" for g, v in available.items()))


def collapse(entries):
    """Equal weight per distinct exposure condition, irrespective of repeat count."""
    conditions = defaultdict(list)
    for r in entries:
        conditions[r["dose"], r["time"]].append(r)
    head = entries[0]
    row = {k: head[k] for k in KEY + ["compound_id", "compound"]}
    row.update(estimand_class=head["estimand_class"], profiles=len(entries), conditions=len(conditions), scored=0,
               preserve_fall_profiles=sum(bool(r["preserve_falls"]) for r in entries),
               status=head["basis"])
    if head["score"] is None:
        return row
    if any(r["score"] is None for r in entries):
        raise ValueError("Incompatible evidence in a ranking stratum")
    def medians(field):
        return [median(r[field] for r in group) for group in conditions.values()]
    scores = medians("score")
    within = any(min(r["score"] for r in group) < 0 < max(r["score"] for r in group)
                 for group in conditions.values())
    flip = None
    if len(scores) > 1:
        ordered_scores = sorted(scores)
        flip = int((median(ordered_scores[1:]) > 0) != (median(ordered_scores[:-1]) > 0))
    row.update(within_condition_conflict=int(within), omit_flip=flip, scored=len(scores), positive=sum(v > 0 for v in scores),
               sign_conflict=int(min(scores) < 0 < max(scores)), score=median(scores),
               low=min(scores), high=max(scores), raw_core=median(medians("core")),
               status="direction_only")
    return row


def ranks(rows, field, target):
    previous = None
    for i, row in enumerate(sorted(rows, key=lambda x: -x[field]), 1):
        if previous != row[field]:
            place = i
            previous = row[field]
        row[target] = place


def ordered(buckets):
    groups = defaultdict(list)
    for key in sorted(buckets):
        groups[key[:-1]].append(collapse(buckets[key]))
    for key, rows in groups.items():
        if rows[0]["status"] == "direction_only":
            ranks(rows, "score", "rank")
            ranks(rows, "raw_core", "raw_rank")
            # Bound ranks when one switches independently among observed conditions.
            upper = sorted(r["high"] for r in rows)
            for r in rows:
                r["weakest_rank"] = 1 + len(rows) - bisect_right(upper, r["low"]) - int(r["high"] > r["low"])
                if r["conditions"] > 1 and len(rows) > 10:
                    r["top10_stable"] = int(r["weakest_rank"] <= 10)
            rows.sort(key=lambda r: (r["rank"], r["compound_id"]))
        yield key, rows


def writer(f, fields):
    w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
    w.writeheader()
    return w


def screen(inputs, plan, folder):
    buckets, seen, labels, modes = defaultdict(list), set(), {}, {}
    sources, counts, controls = Counter(), [], Counter()
    with (folder / "profiles.tsv").open("x", encoding="utf-8", newline="") as out:
        profiles = writer(out, PROFILE)
        for feed in inputs:
            for meta, shifts, checks in feed:
                source, pid = meta["source"], meta["profile_id"]
                key = source, meta["compound_id"]
                if (source, pid) in seen:
                    raise ValueError(f"Duplicate exposure {source} {pid}")
                if labels.setdefault(key, meta["compound"]) != meta["compound"]:
                    raise ValueError(f"Contradictory identity {key}")
                sparse = next(iter(shifts.values()))[1] == "membership"
                if modes.setdefault(source, sparse) != sparse:
                    raise ValueError("One modality per source")
                seen.add((source, pid))
                control = checks and meta["dose"] == "vehicle"
                if control:
                    controls[source] += 1
                else:
                    sources[source] += 1
                for p in plan["programs"]:
                    r = evaluate(meta, shifts, plan, p, checks)
                    profiles.writerow(r)
                    if control:
                        continue
                    buckets[tuple(r[k] for k in KEY + ["compound_id"])].append({
                        k: r[k] for k in KEY + ["estimand_class", "compound_id", "compound", "dose", "time",
                                                "score", "core", "preserve_falls"]})
    if not seen:
        raise ValueError("No profiles")
    with (folder / "compounds.tsv").open("x", encoding="utf-8", newline="") as out:
        compounds = writer(out, OUTPUT)
        for key, rows in ordered(buckets):
            compounds.writerows(rows)
            counts.append(dict(zip(KEY, key), identities=len(rows),
                               ranked=sum("rank" in r for r in rows),
                               positive=sum(r.get("score", 0) > 0 for r in rows),
                               sign_conflicts=sum(r.get("sign_conflict", 0) for r in rows)))
    save(folder / "audit.json", dict(
        profiles=sources, controls=controls,
        scope="Separate descriptive strata. Membership and continuous forms of one release share data.",
        source_specific_ids={s: sum(k[0] == s for k in labels) - controls[s] for s in sources},
        comparisons=counts, matched_disease_controls="absent in projection",
        isoforms="gene only", decision="hypothesis generation only"))


def manifest(args):
    plan = read(args.plan)
    check(plan)
    if not (args.cortex or args.input):
        raise ValueError("Choose --cortex or at least one --input")
    if args.cortex and digest(args.plan) != CORTEX_PLAN:
        raise ValueError("The cortical replay is tied to the published directions")
    files = list(args.input)
    for path in args.input:
        for ext in (".provenance.tsv", ".coverage.tsv", ".audit.json", ".metadata.json"):
            sidecar = Path(str(path) + ext)
            if sidecar.exists():
                files.append(sidecar)
    if args.cortex:
        from masked_v2 import COUNTS, MATRIX
        files += [args.cortex / COUNTS, args.cortex / MATRIX]
        files += [CORTEX / f for f in ("effects.tsv", "coverage.tsv", "screen.tsv", "plan.md",
                                       "vehicles.tsv", "matched.tsv")]
    if len(set(f.name for f in files)) != len(files):
        raise ValueError("Choose distinct input basenames")
    return dict(schema="GC2.0", context=plan["context"], programs=plan,
                code={f.name: digest(f) for f in (Path(__file__), HERE / "lincs_v2.py",
                                                 HERE / "perturb_gmt.py", HERE / "benchmark_v2.py",
                                                 HERE / "masked_v2.py", HERE / "reframe_v2.py",
                                                 HERE / "concordance_v2.py")},
                python=platform.python_version(), cortical_replay=bool(args.cortex),
                numpy=importlib.metadata.version("numpy") if args.cortex else None, plan_sha256=digest(args.plan),
                inputs={f.name: digest(f) for f in files})


PRODUCTS = ("compounds.tsv", "profiles.tsv", "audit.json", "plan.lock.json")


def receipt(folder):
    return {f: digest(folder / f) for f in PRODUCTS}


def run(args):
    lock = read(args.lock)
    if manifest(args) != lock:
        raise ValueError("Code, plan or data changed after locking")
    if args.out.exists():
        raise ValueError("Choose a new output directory")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.out.parent) as temp:
        dest = Path(temp)
        feeds = [cortex_profiles(args.cortex)] if args.cortex else []
        feeds.extend(long_profiles(f) for f in sorted(args.input))
        screen(feeds, lock["programs"], dest)
        if manifest(args) != lock:
            raise ValueError("Inputs changed during computation")
        save(dest / "plan.lock.json", lock)
        save(dest / "receipt.json", receipt(dest))
        dest.rename(args.out)
    return digest(args.out / "receipt.json")


def verify(folder, expected):
    if digest(folder / "receipt.json") != expected or read(folder / "receipt.json") != receipt(folder):
        raise ValueError("Receipt or output mismatch")
    return "Verified " + expected


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    subs = cli.add_subparsers(dest="action", required=True)
    for action in ("lock", "run"):
        cmd = subs.add_parser(action)
        cmd.add_argument("--plan", type=Path, default=CONFIG)
        cmd.add_argument("--cortex", type=Path, metavar="RAW_DIR")
        cmd.add_argument("--input", type=Path, action="append", default=[])
        cmd.add_argument("--lock", type=Path, required=True)
        if action == "run":
            cmd.add_argument("--out", type=Path, required=True)
    cmd = subs.add_parser("verify")
    cmd.add_argument("--out", type=Path, required=True)
    cmd.add_argument("--sha256", required=True)
    args = cli.parse_args(argv)
    try:
        if args.action == "lock":
            save(args.lock, manifest(args))
            print(digest(args.lock))
        elif args.action == "run":
            print(run(args))
        else:
            print(verify(args.out, args.sha256))
    except (OSError, KeyError, TypeError, csv.Error, ValueError) as e:
        cli.error(str(e))


if __name__ == "__main__":
    main()
