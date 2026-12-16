"""Stress-test a Gene Compass comparison using unit-level log expression.
One stratum and one compound at a time. The first design locks the matched control genes.
"""
import argparse
import csv
import math
import sys
from pathlib import Path
from statistics import median

import direction
import matched_controls as mc
from gene_compass import INPUT, compare

TWO = INPUT[2:4]
FOUR = INPUT[2:]


def design(path, required):
    """Same biological unit in two arms denotes a paired observation."""
    with open(path, newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src, delimiter="\t")
        if reader.fieldnames != ["sample", "unit", "arm"]:
            raise ValueError("Expected sample, unit, arm columns")
        rows = [tuple((r[k] or "").strip() for k in reader.fieldnames) for r in reader
                if _valid_row(r)]
    if not rows or {a for _, _, a in rows} != set(required):
        raise ValueError("Every design must cover exactly the required arms")
    if len({s for s, _, _ in rows}) != len(rows) or any(not all(r) for r in rows):
        raise ValueError("Supply unique sample labels and nonempty fields")
    if len({(u, a) for _, u, a in rows}) != len(rows):
        raise ValueError("Collapse technical repeats within each biological unit and arm")
    return rows


def _valid_row(r):
    if None in r or None in r.values():
        raise ValueError("Malformed design row")
    return True


def read_designs(paths, required):
    designs = [design(path, required) for path in paths]
    if len({frozenset(d) for d in designs}) != len(designs):
        raise ValueError("Identical designs are not sensitivity checks")
    labels = {}
    treated = None
    for d in designs:
        for s, u, a in d:
            if labels.setdefault(s, (u, a)) != (u, a):
                raise ValueError("A sample changed unit or arm between designs")
        current = {(s, u, a) for s, u, a in d if a.endswith("_drug")}
        if treated is not None and current != treated:
            raise ValueError("For reference sensitivity keep all drug samples fixed")
        treated = current
    return designs, labels


def arms_for(rows, columns, required, omit=None):
    return [[columns[s] for s, u, a in rows if a == arm and u != omit] for arm in required]


def contrast(values, arms):
    x = [sum(values[j] for j in indices)/len(indices) for indices in arms]
    if len(x) == 2:
        return {"drug_shift": x[1]-x[0]}
    return dict(reference_level=x[0], **compare(0, *x))


def detection(values, designs, threshold):
    """Report support at a specified floor in the original matrix scale for each arm.

    Designs are ordered mappings of arm name to unit indices, with one value per
    biological unit (or explicitly labelled proxy) in a given arm. Only untreated
    samples can trigger a baseline warning. Never filter on treatment response.
    """
    if not math.isfinite(threshold):
        raise ValueError("Use a finite detection floor in the input scale")
    support = []
    weak = []
    for i, groups in enumerate(designs, 1):
        for arm, indices in groups.items():
            n = len(indices)
            if not n or len(set(indices)) != n:
                raise ValueError("Expected distinct units in each nonempty arm")
            observed = sum(int(values[j] >= threshold) for j in indices)
            name = f"{i}/{arm}"
            support.append(f"{name}={observed}/{n}")
            if arm.endswith("_vehicle") and 2 * observed < n:
                weak.append(name)
    return dict(detection_floor=threshold, detection_by_arm="|".join(support),
                sparse_vehicle_arms="|".join(weak) or "-")


def inspect(gene, sign, data, columns, required, designs, matches, minimum, shift_threshold=None, peer_fraction=None):
    """Keep the original matched set even when an omission invalidates a baseline."""
    full, omitted, incomplete = [], [], []
    peers = list(matches)
    for i, rows in enumerate(designs, 1):
        for unit in [None, *sorted({u for _, u, _ in rows})]:
            groups = arms_for(rows, columns, required, unit)
            if not all(groups):
                incomplete.append(str(i)+"/"+unit)
                continue
            x = contrast(data[gene], groups)
            x["design"] = i-1
            if sign:
                if shift_threshold is not None:
                    x["shift_cut"] = float(mc.at_least(-sign*x["drug_shift"], shift_threshold))
                x["oriented"] = -sign*x.get("interaction", x["drug_shift"])
                if len(required) == 4:
                    x["signed_baseline"] = sign*x["baseline"]
                if peers:
                    others = [contrast(data[p], groups) for p in peers]
                    x["excess"] = x["oriented"] - median(
                        -sign*y.get("interaction", y["drug_shift"]) for y in others)
                    if peer_fraction is not None:
                        ahead = sum(mc.at_least(-sign*y.get("interaction",y["drug_shift"]),x["oriented"])
                                    for y in others)
                        x["ge_fraction"] = ahead/len(peers)
                        x["peer_cut"] = float(x["oriented"]>0 and mc.at_least(peer_fraction,x["ge_fraction"]))
                    if len(required) == 4:
                        x["gain_excess"] = x["distance_gain"]-median(y["distance_gain"] for y in others)
            (full if unit is None else omitted).append(x)
    result = dict(designs=len(designs), computed_omissions=len(omitted),
                  unavailable_omissions=len(incomplete), missing="|".join(incomplete) or "-")
    combined = full + omitted
    result.update(shift_threshold=shift_threshold if shift_threshold is not None else "NA",
                  peer_fraction_limit=peer_fraction if peer_fraction is not None else "NA")
    for key in ("drug_shift","oriented","signed_baseline","distance_gain","excess","gain_excess",
                "ge_fraction","shift_cut","peer_cut"):
        for prefix, cases in [("reference", full), ("sensitivity", combined)]:
            if key not in full[0]:
                lo = hi = "NA"
            else:
                lo, hi = min(r[key] for r in cases), max(r[key] for r in cases)
            result[f"{prefix}_{key}_min"] = lo
            result[f"{prefix}_{key}_max"] = hi
    flags = []
    if not sign:
        flags.append("unresolved_direction")
    if not peers:
        flags.append("no_local_comparison")
    if incomplete:
        flags.append("incomplete_omissions")
    for key in ("drug_shift","oriented","signed_baseline","distance_gain","excess","gain_excess",
                "shift_cut","peer_cut"):
        if key not in full[0]:
            continue

        def state(x):
            if key == "signed_baseline":
                return mc.at_least(x[key], minimum)
            return 0 if math.isclose(x[key],0,abs_tol=1e-12) else (1 if x[key] > 0 else -1)

        base = state(full[0])
        for kind, cases in [("reference",full[1:]), ("unit",omitted)]:
            if any(state(x) != (base if kind == "reference" else state(full[x["design"]]))
                   for x in cases):
                flags.append(kind+"_sensitive_"+key)
    return result | dict(stability_alerts="|".join(flags) or "no_sign_change")


def read_units(path, labels):
    with open(path, newline="", encoding="utf-8-sig") as src:
        header = next(csv.reader(src, delimiter="\t"), [])
    columns = {s:i for i,s in enumerate(header[1:])}
    if not header or header[0]!="gene" or "gene" in columns or len(header)-1!=len(columns) or set(columns)!=set(labels):
        raise ValueError("Expected gene followed by exactly the sample labels across designs")
    data = mc.read_values(path, tuple(header))
    return columns, data


def audit(opt):
    projection = opt.model == "reference"
    required = TWO if projection else FOUR
    if opt.shift_threshold is not None and not (0 < opt.shift_threshold < math.inf):
        raise ValueError("Use a finite positive shift threshold")
    if opt.peer_fraction is not None and not 0 <= opt.peer_fraction <= 1:
        raise ValueError("Peer fraction must lie in [0,1]")
    if projection and not opt.selection:
        raise ValueError("Reference-only shifts need a disease baseline in --selection")
    if min(opt.min_controls,opt.neighbors)<1 or not all(math.isfinite(v) and v>0
                for v in (opt.min_gap,opt.level_window,opt.gap_window)):
        raise ValueError("Use finite positive matching parameters")
    designs, labels = read_designs(opt.design, required)
    columns, data = read_units(opt.units, labels)
    anchors = direction.directions(opt.context)
    grouped = [dict(zip(required, arms_for(d, columns, required))) for d in designs]
    primary = arms_for(designs[0],columns,required)
    observed = {g:contrast(vals,primary) for g,vals in data.items()}
    if opt.selection:
        starts = {g:mc.Baseline.from_means(*v) for g,v in mc.read_values(
            opt.selection, ("gene", "reference_vehicle", "mutant_vehicle")).items()}
        if not data.keys() <= starts.keys():
            raise ValueError("Missing selection baseline for measured genes")
    else:
        starts = {g:mc.Baseline(x["reference_level"],x["baseline"]) for g,x in observed.items()}
    controls = {g:x for g,x in observed.items() if g not in anchors}
    effects = {g:(anchors[g],observed[g]) for g in anchors.keys() & observed.keys()}
    if not effects:
        raise ValueError("No measured panel genes")
    selected = set(g.upper() for g in opt.genes) if opt.genes else set(anchors)
    if not selected <= anchors.keys():
        raise ValueError("Unknown panel gene in the requested context")
    rows = direction.report(opt.context, None, selected, effects, opt.model, opt.function)
    pairs, saved = [], {}
    for row in rows:
        g = row["gene"]
        if g not in saved:
            if g in effects:
                audit_pairs = []
                comp = mc.match(g,anchors[g],observed[g],starts,controls,opt,audit_pairs)
                peers = [p["control"] for p in audit_pairs if p["within"]]
                diag = inspect(g,anchors[g],data,columns,required,designs,peers,opt.min_gap,
                               opt.shift_threshold,opt.peer_fraction)
                if opt.detection_floor is not None:
                    diag.update(detection(data[g], grouped, opt.detection_floor))
                    if diag["sparse_vehicle_arms"] != "-":
                        diag["stability_alerts"] += "|sparse_vehicle"
                pairs.extend(audit_pairs)
            else:
                comp = mc.empty("no_exposure_data")
                diag = {"stability_alerts":"no_exposure_data"}
            saved[g] = comp | diag
        row.update(saved[g])
        if g in effects:
            row["assessment"] = row["assessment"].replace("aggregate_only", "see_unit_sensitivity")
    if opt.pairs_out:
        with open(opt.pairs_out, "x", newline="") as stream:
            mc.write_rows(pairs,stream,mc.PAIR_FIELDS)
    return rows


def main(args=None, stream=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--context", required=True, choices=direction.CONTEXTS)
    cli.add_argument("--model", required=True, choices=("reference","wwox","transfer"))
    cli.add_argument("--units", required=True, type=Path)
    cli.add_argument("--design", required=True, type=Path, action="append",
                     help="Sample mapping. Repeat only for alternate vehicle sets.")
    cli.add_argument("--detection-floor", type=float,
                     help="Report units reaching this value on the same scale as --units")
    cli.add_argument("--genes", nargs="+", default=[])
    cli.add_argument("--function", choices=("unknown","adverse"), default="unknown")
    cli.add_argument("--shift-threshold", type=float, help="Predeclared opposing drug shift magnitude")
    cli.add_argument("--peer-fraction", type=float, help="Predeclared maximum fraction at least as opposed")
    mc.add_options(cli)
    opt = cli.parse_args(args)
    if opt.background:
        cli.error("Supply all eligible background genes in --units")
    rows = audit(opt)
    fields = list(dict.fromkeys(k for row in rows for k in row))
    writer = csv.DictWriter(stream or sys.stdout, fieldnames=fields, delimiter="\t",
                            restval="NA", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__=="__main__":
    main()
