#!/usr/bin/env python3
"""Overlay public review decisions on a locked Gene Compass 2.0 run, preserving every RNA rank."""
import argparse
import csv
from collections import Counter
import io
from pathlib import Path
import tempfile

import compass_v2 as gc
import concordance_v2
import fda_index
import identity_v21

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "references/pharmacology.md"
CARDS = ROOT / "references/public_reviews.json"
ALGORITHMS = [Path(m.__file__) for m in (gc, concordance_v2, fda_index, identity_v21)] + [Path(__file__)]
OUTPUTS = ("assessments.tsv", "decisions.json", "fda.tsv", "fda.audit.json",
           "identity.json", "summary.json")
SCOPE = ("source", "compound_id", "context", "program")
CATEGORIES = {
    "purpose": {"seizure_control", "functional_recovery"},
    "role": {"candidate", "comparator", "counterexample"},
    "mechanism": {"wwox_function", "transferred_function", "hypothesis", "opposed"},
    "exposure": {"bridged", "unresolved", "infeasible"},
    "pediatric": {"same_endpoint", "other_indication", "unresolved"},
    "safety": {"exclude", "unresolved", "reviewed"},
    "form": {"confirmed", "label_only", "unresolved"},
}
TEXT = ("compound", "evidence", "formulation_and_exposure", "pediatric_context",
        "epilepsy_and_interactions", "alternative", "comparator", "next_check", "stop_if")
DANGER = {"conflicting_structure", "incomplete_key"}
LOOKUP = ("fda_status", "lookup_name", "name_origin", "shared_name_keys")
EXTRA = ("identity", "stratum_n", "top_ten", "top_decile", "worst_in_decile",
         "rna_limits", "cortical_robust", "cortical_failed_checks", "role",
         "mechanism", "exposure", "pediatric", "safety", "decision")


def index_cards(data, expected):
    if (not isinstance(data, dict) or set(data) != {"schema", "receipt_sha256", "reviews"}
            or data["schema"] != "public-review-2.1" or data["receipt_sha256"] != expected
            or not isinstance(data["reviews"], list)):
        raise ValueError("Wrong review schema or RNA receipt")
    out = {}
    for card in data["reviews"]:
        if not isinstance(card, dict) or set(card) != set(SCOPE + TEXT + ("sources",)) | set(CATEGORIES):
            raise ValueError("Unexpected or missing review fields")
        for field in SCOPE + TEXT:
            value = card[field]
            if not isinstance(value, str) or not value.strip() or value != value.strip():
                raise ValueError("Missing or noncanonical " + field)
        for field, allowed in CATEGORIES.items():
            if not isinstance(card[field], str) or card[field] not in allowed:
                raise ValueError("Bad review category " + field)
        urls = card["sources"]
        if not isinstance(urls, list) or not urls or any(
                not isinstance(u, str) or not u.startswith("https://") or len(u) <= 8 for u in urls):
            raise ValueError("Public evidence URL required")
        key = tuple(card[k] for k in SCOPE)
        if key in out:
            raise ValueError("Repeated review")
        out[key] = card
    return out


def decision(card, identity):
    """Research disposition. A high score or product listing can never override a veto."""
    if card is None:
        return "unassessed"
    if card["safety"] == "exclude" or card["mechanism"] == "opposed" or card["exposure"] == "infeasible":
        return "do_not_advance"
    if identity in DANGER or card["form"] == "unresolved":
        return "identity_review"
    if card["role"] != "candidate":
        return "comparator_only" if card["role"] == "comparator" else "stress_test_only"
    if card["mechanism"] == "hypothesis":
        return "test_mechanism"
    if card["form"] != "confirmed":
        return "identity_review"
    if card["exposure"] != "bridged":
        return "test_exposure"
    if card["pediatric"] == "unresolved" or card["safety"] != "reviewed":
        return "specialist_review"
    return "preclinical_review"


def row_key(row):
    return tuple(row[k] for k in SCOPE)


def group(row):
    return tuple(row[k] for k in gc.KEY)


def limits(row, identity, cortical):
    if not row["rank"]:
        yield row["status"]
    if identity in DANGER:
        yield "identity_hold"
    if row["source"] in ("Ginkgo-ReFRAME", "Ginkgo-ReFRAME-continuous"):
        yield "non_neural"
    if "i" in row["coverage"] or row["basis"].startswith("inferred"):
        yield "inferred"
    if "partial_background" in row["basis"]:
        yield "partial_background"
    for field in ("sign_conflict", "within_condition_conflict", "omit_flip"):
        if row[field] == "1":
            yield field
    if int(row["preserve_fall_profiles"]):
        yield "preservation_warning"
    if cortical and cortical[0] != "1":
        yield "cortical_checks_failed"


def annotate(row, n, identity, cortical, card):
    if card and (row["compound"] != card["compound"] or row["status"] == "membership_only"):
        raise ValueError("Label mismatch or duplicate membership view")
    rank = row["rank"]
    if rank and not (1 <= int(rank) <= int(row["weakest_rank"]) <= n):
        raise ValueError("Inconsistent RNA stratum")
    return dict(identity=identity, stratum_n=n or "",
                top_ten=int(int(rank) <= 10) if rank else "",
                top_decile=int(int(rank) * 10 <= n) if rank else "",
                worst_in_decile=int(int(row["weakest_rank"]) * 10 <= n) if rank else "",
                rna_limits="|".join(limits(row, identity, cortical)),
                cortical_robust=cortical[0] if cortical else "",
                cortical_failed_checks=cortical[1] if cortical else "",
                **{k: card[k] if card else "" for k in ("role", "mechanism", "exposure", "pediatric", "safety")},
                decision=decision(card, identity))


def overlay(folder, dest, flags, fda, cards):
    # The receipt binds the exposure-level controls. No aggregation of names or ranking of products.
    cortical = {}
    with (folder / "profiles.tsv").open(encoding="utf-8", newline="") as stream:
        for r in csv.DictReader(stream, delimiter="\t"):
            if r["source"] == "GSE110256" and r["unit_type"] == "exposure":
                k = row_key(r)
                if k in cortical or r["v1_robust"] not in ("0", "1"):
                    raise ValueError("Missing or ambiguous cortical controls")
                cortical[k] = r["v1_robust"], r["v1_fail"]
    compounds = folder / "compounds.tsv"
    with compounds.open(encoding="utf-8", newline="") as stream:
        sizes = Counter(group(r) for r in csv.DictReader(stream, delimiter="\t") if r["rank"])
    products = {(r["source"], r["compound_id"]): r
                for r in csv.DictReader(io.StringIO(fda.decode()), delimiter="\t")}
    counts, decisions, hazards = Counter(), [], Counter()
    stress = {}
    seen, bound = set(), set()
    with compounds.open(encoding="utf-8", newline="") as src, \
            (dest / "assessments.tsv").open("x", encoding="utf-8", newline="") as dst:
        reader = csv.DictReader(src, delimiter="\t")
        out = csv.DictWriter(dst, fieldnames=reader.fieldnames + list(LOOKUP + EXTRA),
                             delimiter="\t", lineterminator="\n")
        out.writeheader()
        for row in reader:
            key = row_key(row)
            pair = key[:2]
            product = products[pair]
            if row["compound"] != product["compound"]:
                raise ValueError("Roster label mismatch")
            if pair[0] in identity_v21.SOURCES:
                identity = flags[pair]
                bound.add(pair)
            else:
                identity = "study_id_only"
            check = cortical.pop(key) if pair[0] == "GSE110256" else None
            card = cards.get(key)
            extra = annotate(row, sizes[group(row)], identity, check, card)
            if row["rank"]:
                review = stress.setdefault(pair[0], Counter())
                review["scored"] += 1
                review["top_ten"] += extra["top_ten"]
                review["top_decile"] += extra["top_decile"]
                review["worst_in_decile"] += extra["worst_in_decile"]
                if extra["top_decile"] and int(row["conditions"]) > 1:
                    review["decile_multiple_conditions"] += 1
                    review["of_these_worst_in_decile"] += extra["worst_in_decile"]
            if card:
                if key in seen:
                    raise ValueError("Ambiguous review stratum")
                seen.add(key)
                decisions.append(dict(review=card, assessment=extra, rna=row))
            counts[extra["decision"]] += 1
            hazards.update(filter(None, extra["rna_limits"].split("|")))
            out.writerow({**row, **{k: product[k] for k in LOOKUP}, **extra})
    if cortical or seen != cards.keys() or bound != flags.keys():
        raise ValueError("Incomplete review, cortical or identity binding")
    gc.save(dest / "decisions.json", decisions)
    gc.save(dest / "summary.json", dict(rows=sum(counts.values()), decision_rows=counts,
                                       warning_rows=hazards, rank_diagnostics=stress, manual_reviews=len(seen),
                                       unit="study ID x context x program, including unscored views"))


def manifest(args):
    return dict(schema="public-overlay-2.1", rna=args.sha256, reviews=gc.digest(args.reviews),
                decision_contract=gc.digest(GUIDE), orange_book=gc.digest(args.orange_book),
                pubchem=gc.digest(args.pubchem) if args.pubchem else None,
                provenance=sorted(map(gc.digest, args.provenance)),
                code={p.name: gc.digest(p) for p in ALGORITHMS})


def run(args):
    if args.out.exists():
        raise ValueError("Use a new output directory")
    before = manifest(args)
    gc.verify(args.rna, args.sha256)
    cards = index_cards(gc.read(args.reviews), args.sha256)
    flags, identity = identity_v21.audit(args.rna, args.sha256, args.provenance)
    fda, audit = fda_index.build((args.rna / "compounds.tsv").read_bytes(),
                                 args.orange_book.read_bytes(),
                                 args.pubchem.read_bytes() if args.pubchem else None)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as tmp:
        dest = Path(tmp) / "run"
        dest.mkdir()
        (dest / "fda.tsv").write_bytes(fda)
        gc.save(dest / "fda.audit.json", audit)
        gc.save(dest / "identity.json", identity)
        overlay(args.rna, dest, flags, fda, cards)
        gc.verify(args.rna, args.sha256)
        if manifest(args) != before:
            raise ValueError("Review inputs changed")
        gc.save(dest / "receipt.json", dict(inputs=before,
                                             outputs={name: gc.digest(dest / name) for name in OUTPUTS}))
        dest.rename(args.out)
    return gc.digest(args.out / "receipt.json")


def verify(folder, expected):
    receipt = folder / "receipt.json"
    if gc.digest(receipt) != expected or gc.read(receipt)["outputs"] != {
            name: gc.digest(folder / name) for name in OUTPUTS}:
        raise ValueError("Review receipt or output mismatch")
    return "Verified " + expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    check = commands.add_parser("verify")
    check.add_argument("--out", type=Path, required=True)
    check.add_argument("--sha256", required=True)
    create = commands.add_parser("run")
    for option in ("rna", "out", "orange-book"):
        create.add_argument("--" + option, type=Path, required=True)
    create.add_argument("--sha256", required=True, help="Precommitted 2.0 receipt SHA-256")
    create.add_argument("--provenance", type=Path, action="append", required=True)
    create.add_argument("--pubchem", type=Path)
    create.add_argument("--reviews", type=Path, default=CARDS)
    args = parser.parse_args()
    try:
        print(run(args) if args.action == "run" else verify(args.out, args.sha256))
    except (ValueError, KeyError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
