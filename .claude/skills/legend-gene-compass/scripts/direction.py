"""Order WWOX processes by functional consequence and audit public RNA contrasts.

A role belongs to a process in context, never to a symbol alone.
"""
import argparse
import csv
import json
import math
import sys
from pathlib import Path

from gene_compass import INPUT, arm_levels, compare, controls, means
import matched_controls as mc
import isoforms

SKILL = Path(__file__).resolve().parents[1]
WWOX = SKILL.parents[2] / "disease-models/wwox/research/drug_repurposing/gene_compass_20261215"
CONTEXTS = ("org", "ctx", "hip", "nestin", "null")
ROLES = ("damage_marker", "harm_hypothesis", "protect_hypothesis", "dual", "unresolved", "control")
BASIS = ("WWOX_function", "WWOX_marker", "transfer", "RNA")
METRICS = ("baseline", "drug_shift", "reference_shift", "interaction", "distance_gain", "crosses")


def catalogue():
    cards = json.loads((SKILL / "references/wwox.json").read_text())
    seen = set()
    for c in cards:
        key = c["module"]
        if key in seen or not c["genes"].strip() or not c["sources"].strip():
            raise ValueError("Missing or repeated module, genes or source")
        seen.add(key)
        if c["role"] not in ROLES or c["basis"] not in BASIS or c["endpoint"] not in ("seizures", "development", "both"):
            raise ValueError("Unsupported role or evidence")
        if not set(c["contexts"].split()) <= set(CONTEXTS) or not c["contexts"].strip():
            raise ValueError("Invalid context")
        ranked = c["role"] in ("damage_marker", "harm_hypothesis")
        if c["severity"] not in ((1, 2, 3) if ranked else (0,)):
            raise ValueError("Only adverse processes can have a severity")
        if c["role"] == "damage_marker" and c["basis"] != "WWOX_function":
            raise ValueError("No direct functional anchor")
    return sorted(cards, key=lambda c: (-c["severity"], BASIS.index(c["basis"]) if c["severity"] else 0,
                                         ROLES.index(c["role"]), c["module"]))


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        yield from csv.DictReader(src, delimiter="\t")


def directions(context):
    if context in ("org", "ctx", "hip"):
        result = {r["gene"]: int(r[context+"_direction"]) for r in table(WWOX/"panel.tsv")}
    else:
        model = {"nestin": "N", "null": "null"}[context]
        result = {r["gene"]: int(r["direction"]) for r in table(WWOX/"hippocampus.tsv")
                  if r["model"] == model}
    for r in table(WWOX/"stable.tsv"):
        value = float(r[context])
        sign = 1 if value > 0 else -1
        if not math.isfinite(value) or value == 0 or result.get(r["gene"], sign) != sign:
            raise ValueError("Inconsistent frozen directions")
        result[r["gene"]] = sign
    return result


def shifts(path):
    """Drug minus vehicle, one stratum. Never impute a starting gap."""
    return {g: (None, {"drug_shift": v}) for g, (v,) in
            mc.read_values(path, ("gene", "drug_shift")).items()}


def transfer(context):
    region = {"ctx": "COR", "hip": "HIP"}[context]
    data = {}
    for r in table(WWOX/"transfer.tsv"):
        if r["region"] == region:
            if r["gene"] in data:
                raise ValueError("Duplicate transfer row")
            data[r["gene"]] = (int(r["wwox_direction"]),
                               {k: float(r[k]) for k in (*METRICS, "aligned_all", "closer_all")
                                if r[k] != "NA"})
    return data


def challenge():
    """Author contrasts during epileptiform activity. No genotype comparison."""
    path = WWOX.parent / "arc_egr1_screen_20261214/extension13/four_ap.tsv"
    return {r["gene"].upper(): (None, {"drug_shift": float(r["author_log2FC"])}) for r in table(path)}


def interpretation(role, sign, loss, obs):
    """Return descriptive evidence flags only. No transcript receives treatment credit."""
    flags = []
    if obs and "aligned_all" not in obs:
        flags.append("aggregate_only")
    if role == "control":
        return "|".join(flags+["verify_protein"])
    if sign is None or sign == 0:
        return "|".join(flags+["no_anchor" if sign is None else "unstable_low_or_small"])
    if not obs:
        return "no_exposure_data"
    opposes = obs["drug_shift"] * sign < 0
    if role == "protect_hypothesis" and opposes:
        flags.append("check_loss_of_compensation")
    if role in ("dual", "protect_hypothesis", "unresolved"):
        flags.append("no_benefit_direction")
    if "baseline" not in obs:
        match = "opposes" if opposes else "same_direction" if obs["drug_shift"] else "no_shift"
        return "|".join(flags+[match, "no_baseline"])
    if loss * sign <= 0:
        flags.append("anchor_mismatch")
    if obs["baseline"] * sign <= 0:
        flags.append("different_baseline")
    if "anchor_mismatch" in flags or "different_baseline" in flags:
        return "|".join(flags+["no_transfer"])
    if obs.get("aligned_all") == 0:
        flags.append("fragile_baseline")
    if obs["crosses"]:
        flags.append("crosses_reference")
    if abs(obs["reference_shift"]) >= abs(obs["drug_shift"]) and obs["reference_shift"] != 0:
        flags.append("reference_sensitive")
    gain = obs["distance_gain"]
    flags.append("closer" if gain > 0 else "farther" if gain < 0 else "unchanged_distance")
    if gain > 0 and obs.get("closer_all") == 0:
        flags.append("fragile_gain")
    if gain > 0 and role in ("damage_marker", "harm_hypothesis"):
        flags.append("function_required")
    return "|".join(flags)


def report(context, endpoint=None, requested=(), effects=None, model="none", function="unknown"):
    signs = directions(context)
    cards = catalogue()
    selected = set(s.strip().upper() for s in requested)
    if effects is not None and not selected and model != "Ndufs4_transfer":
        selected = set(effects)
    if not selected:
        selected = set(signs)
    matched = set()
    result = []
    # Excluding a goal cannot relabel its genes or hide a potential cost.
    for c in cards + [None]:
        if c:
            if context not in c["contexts"].split():
                continue
            genes = selected.intersection(c["genes"].split())
            caution = c.get("caution")
            if endpoint and c["endpoint"] not in (endpoint, "both") and c["role"] != "protect_hypothesis" and not caution:
                matched.update(genes)
                continue
        else:
            genes = selected - matched
        for g in sorted(genes):
            sign = signs.get(g)
            if c and not sign and c["role"] != "control":
                continue
            matched.add(g)
            loss, obs = (effects or {}).get(g, (None, None))
            row = dict(gene=g, context=context, direction=sign if sign is not None else "NA",
                       model=model, function=function, module="unassigned", role="unresolved", severity=0,
                       endpoint=endpoint or "both", basis="RNA", consequence="NA", rival="NA",
                       deciding_measure="Resolve cell, stage and functional direction", sources="NA")
            if c:
                # Only export fixed fields. Optional warnings belong to assessment.
                for field in ("module", "role", "severity", "endpoint", "basis", "consequence",
                              "rival", "deciding_measure", "sources"):
                    row[field] = c[field]
            row["assessment"] = interpretation(row["role"], sign, loss, obs)
            if c and c.get("caution"):
                row["assessment"] += "|" + c["caution"]
            if function == "adverse":
                row["assessment"] = "reject_functional_rescue|" + row["assessment"]
            row.update({k: obs.get(k, "NA") if obs else "NA" for k in METRICS})
            result.append(row)
    isoforms.attach(result, None, "baseline")
    return result


def main(args=None, stream=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--context", required=True, choices=CONTEXTS)
    cli.add_argument("--endpoint", choices=("seizures", "development"))
    cli.add_argument("--genes", nargs="+", default=[])
    data = cli.add_mutually_exclusive_group()
    data.add_argument("--matrix", type=Path, help="Four-arm means with full control universe")
    data.add_argument("--shift-matrix", type=Path, help="Drug shifts with full control universe, needs --selection")
    data.add_argument("--means", type=Path, help="Four-arm research group means only")
    data.add_argument("--shifts", type=Path, help="Two aggregate columns: gene and drug_shift")
    cli.add_argument("--model", choices=("wwox", "transfer", "reference"), help="Required with input file")
    cli.add_argument("--function", choices=("unknown", "adverse"), default="unknown",
                     help="Adverse functional finding under the same exposure overrides RNA")
    data.add_argument("--four-ap", action="store_true", help="Adverse, non-WWOX slice control in ctx")
    data.add_argument("--pioglitazone", action="store_true", help="Ndufs4 transfer example in ctx or hip")
    mc.add_options(cli)
    isoforms.add_options(cli)
    opt = cli.parse_args(args)
    four, shifts_file = opt.means or opt.matrix, opt.shifts or opt.shift_matrix
    if bool(four or shifts_file) != bool(opt.model) or (four and opt.model == "reference"):
        cli.error("Label input using --model. Reference-only data require shifts")
    if opt.four_ap and opt.context != "ctx":
        cli.error("Use ctx for the neocortical adverse control")
    if opt.pioglitazone and opt.context not in ("ctx", "hip"):
        cli.error("The built-in transfer covers ctx and hip only")
    if opt.function != "unknown" and not (four or shifts_file):
        cli.error("Attach function only to an explicitly supplied exposure")
    effects = None
    anchors = directions(opt.context)
    universe = None
    if opt.matrix or opt.shift_matrix:
        if opt.background:
            cli.error("A full matrix already supplies its background")
        fields = ("gene", *INPUT[2:]) if opt.matrix else ("gene", "drug_shift")
        universe = mc.read_values(four or shifts_file, fields)
        effects = {}
        for gene in sorted(anchors.keys() & universe.keys()):
            arms = universe[gene]
            if opt.matrix:
                loss = anchors[gene]
                effects[gene] = (loss, dict(reference_level=arms[0], **compare(loss, *arms)))
            else:
                effects[gene] = (None, {"drug_shift": arms[0]})
        if not effects:
            cli.error("No WWOX panel genes in the matrix")
    elif opt.four_ap:
        effects = challenge()
        opt.function = "adverse"
        opt.model = "four_ap_reference"
    elif opt.pioglitazone:
        effects = transfer(opt.context)
    elif opt.means:
        effects = means(opt.means)
    elif opt.shifts:
        effects = shifts(opt.shifts)
    model = "Ndufs4_transfer" if opt.pioglitazone else opt.model or "none"
    # Complete matrices also report missing panel genes unless a display subset was requested.
    requested = opt.genes or (anchors.keys() if universe is not None else ())
    rows = report(opt.context, opt.endpoint, requested, effects, model, opt.function)
    if not rows:
        cli.error("No applicable record for that endpoint. Try without --endpoint")
    if opt.background and not (four or shifts_file):
        cli.error("Use --means or --shifts for matching. Built-in examples lack the full assay.")
    if opt.isoforms and (opt.pioglitazone or opt.four_ap or (shifts_file and opt.model != "reference")):
        cli.error("Use a matched four-arm assay, untreated WWOX baseline or reference-only shifts")
    mode = "four" if four else "reference" if shifts_file else "baseline"
    isoforms.attach(rows, opt.isoforms, mode, context=opt.context, model=opt.model or "wwox",
                    levels=arm_levels(effects) if opt.isoforms and effects else None)
    matches = controls(opt, effects, anchors, projection=bool(shifts_file), universe=universe)
    for row in rows:
        status = "no_exposure_data"
        if row["drug_shift"] != "NA":
            status = "needs_background" if row["baseline"] != "NA" else "needs_disease_baseline_and_background"
        row.update(matches.get(row["gene"], mc.empty(status)))
    mc.write_rows(rows, stream or sys.stdout)


if __name__ == "__main__":
    main()
