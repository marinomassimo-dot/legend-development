"""Summarize contrasts without promoting partial signals or counting wells as donors."""

import csv
import re
import sys
from pathlib import Path
from collections import defaultdict, Counter

from project import DRUG, write, ROUTES
import stability
from technical import PANEL

RUNS = ["run1", "run2", "run3", "run4", "run5", "run6b", "run7", "run9"]
GEO = {
    "PFC": "GSE117174",
    "OPC": "GSE63804",
    "Ts65Dn": "GSE252135",
    "DOI": "GSE286904",
    "Psilocybin": "GSE286904",
}
LABELS = {
    "VPA": "valproate",
    "ALCAR": "acetyl-L-carnitine",
    "TDI": "TDI-6570",
    "azd-1480": "azd1480",
    "(+)-jq1": "JQ1",
    "pf-06463922": "lorlatinib",
}


def read(base, name):
    with (base / (name + ".tsv")).open() as fp:
        yield from csv.DictReader(fp, delimiter="\t")


def label(x):
    return LABELS.get(x, x).lower()


def key(x):
    return re.sub("[^0-9a-z]", "", label(x.split("·")[0]))


def check_specificity(work, results):
    # Independent calculation at sample level against the Gene Compass CLI functions.
    maps = {(r["assay"], r["target"], r["axis"]): r for r in read(work, "run6/markers")}
    num = 0
    for r in read(work, "run4/lineage"):
        tag = r["model"] + ("_" + r["time"] if r["mode"] == "reference" else "")
        z = maps[tag, r["target"], "state" if r["anchor"] == "late" else r["anchor"]]
        for k, output in (
            ("shift", "drug_shift"),
            ("lo", "drug_shift_lo"),
            ("hi", "drug_shift_hi"),
            ("gain", "distance_gain"),
            ("gap", "baseline"),
            ("interaction", "interaction"),
        ):
            if r[k] == "NA":
                continue
            if r["mode"] == "wwox":
                output = output.replace("drug_shift", "baseline")
            assert abs(float(r[k]) - float(z[output])) < 2e-6, (r, z, k)
            num += 1
    print("Lineage values checked", num)
    rows = list(read(work, "calibration/placebo_pairs"))
    assert {
        (
            r["compound"],
            r["contrast"],
            int(r["total"]),
            int(r["opposition"]),
            int(r["nptx_preserved"]),
        )
        for r in rows
        if r["primary"] == "1"
    } == {
        ("entinostat", "vehicle", 4620, 9, 5),
        ("pf-06463922", "vehicle", 9240, 1064, 410),
        ("entinostat", "observed", 462, 247, 0),
        ("pf-06463922", "observed", 924, 431, 0),
    }
    write(results, "placebo", [r for r in rows if r["primary"] == "1" or r["gene"] == "any"])


def screen_plate(work, results):
    def index(r):
        return r["control"], r["drug"], r["nominal_uM"]

    modes = ["normalized", "CPM", "center"]
    guards = {}
    shifts = defaultdict(dict)
    for mode in modes:
        for r in read(work, "run8/" + mode + "_checks"):
            guards[mode, index(r)] = r
        for r in read(work, "run8/" + mode + "_genes"):
            if (
                r["gene"] in PANEL
                and r["durable_sign"] == "1"
                and abs(float(r["drug_shift"])) >= 0.25
            ):
                shifts[index(r), r["gene"]][mode] = r["drug_shift"]
    paired = []
    for (group, g), change in sorted(shifts.items()):
        if len(change) != 3:
            continue
        row = dict(plate=group[0], drug=group[1], nominal_uM=group[2], gene=g)
        for mode in modes:
            guard = guards[mode, group]
            row[mode] = change[mode]
            for k in ("NPTX2", "warnings", "uncovered"):
                row[k + "_" + mode] = guard[k]
        paired.append(row)
    freq = Counter((r["drug"], r["gene"]) for r in paired)
    for r in paired:
        r["recurrent"] = int(freq[r["drug"], r["gene"]] >= 2)
        r["no_alert"] = int(all(r["warnings_" + m] == "-" for m in modes))
    write(results, "partial", paired)
    assert len(paired) == 20 and len(freq) == 18 and sum(r["no_alert"] for r in paired) == 0
    assert {pair for pair, n in freq.items() if n >= 2} == {
        ("entinostat", "GAMT"),
        ("pf-06463922", "ARFGEF1"),
    }


def run(work):
    results = work / "summary"
    results.mkdir(exist_ok=True)
    check_specificity(work, results)
    screen_plate(work, results)
    prior = {
        key(r["compound"]): r["compound"] for r in read(DRUG, "arc_egr1_screen_20261214/exposures")
    }
    continuous = {
        key(d.name): d.name for d in (DRUG / "continuous_compounds").iterdir() if d.is_dir()
    }
    counts = defaultdict(Counter)
    routes = []

    def track(geo, drug, category):
        counts[geo, label(drug)][category] += 1

    def process(run, prefix=""):
        def idx(r):
            return tuple(
                r[k] for k in ("study", "drug", "cell", "time", "control", "context", "norm")
            ) + (r.get("nominal_uM", "-"),)

        suffix = "_compass" if prefix == "tdi_" else ""
        flags = {idx(r): r for r in read(work, run + "/" + prefix + "checks" + suffix)}
        genes = defaultdict(dict)
        for rec in read(work, run + "/" + prefix + "genes" + suffix):
            if rec["norm"] == "center":
                continue
            genes[idx(rec)][rec["gene"]] = dict(
                direction=int(rec["wwox"]),
                measured=rec["drug_shift"] != "NA",
                baseline=float(rec["baseline"]) if rec["baseline"] != "NA" else None,
                match_status=rec["match_status"],
            )
        seen = Counter()
        for r in read(work, run + "/" + prefix + "routes" + suffix):
            if r["norm"] == "center":
                continue
            guard = flags[idx(r)]
            seen[idx(r)] += 1
            core, support = ROUTES[r["route"]]
            audit = stability.route_capacity(
                core.split(),
                support.split(),
                genes[idx(r)],
                [] if guard["uncovered"] == "-" else guard["uncovered"].split(),
            )
            assert audit["measurable"] == int(r["assessable"]), r
            r.update(audit)
            r["study"] = GEO.get(r["study"], r["study"])
            r["nominal_uM"] = r.get("nominal_uM", "-")
            for k in ["warnings", "uncovered"]:
                r[k] = guard[k]
            routes.append(r)
            track(r["study"], r["drug"], "route_rows")
            if r["assessable"] == "1":
                track(r["study"], r["drug"], "core_ready")
                if r["uncovered"] == "-":
                    track(r["study"], r["drug"], "core_guards_ready")
            for field in ("raw", "specific", "joint", "capacity", "with_matches"):
                if int(r[field]):
                    track(r["study"], r["drug"], field)
        assert set(seen.values()) == {3}, (run, seen.most_common(3))

    for run in RUNS + ["run10", "run11", "run13", "run15"]:
        process(run)
    process("run2", "tdi_")
    process("run8", "normalized_")
    write(results, "routes", routes)
    assert all(r["joint"] == "0" for r in routes)
    for r in read(work, "run8/groups"):
        if r["status"] != "assess":
            track("GSE164788", r["drug"], "too_few_wells")
    for run in ["run3", "run6b", "run7", "run9", "run11", "run13"]:
        for r in read(work, run + "/young_checks"):
            if r["method"] in ("raw", "CPM", "FPKM", "deposited") and not (
                r["series"] == "GSE277743" and r["method"] != "CPM"
            ):
                track(r["series"], r["compound"], "three_arm")
    track("GSE202301", "Q808", "incomplete")
    track("GSE172544", "GENtoniK", "targeted")
    for geo in ["GSE247159", "GSE282369"]:
        track(geo, "metformin", "targeted")
    for geo in ["GSE109055", "GSE135999"]:
        track(geo, "nicotinamide_riboside", "targeted")
    track("GSE117511", "JQ1", "targeted")
    track("GSE328496", "vorinostat", "targeted")
    reduced = []
    for (study, drug), fields in sorted(counts.items()):
        assert re.fullmatch("GSE[0-9]+", study)
        assert fields["route_rows"] % 3 == 0
        category = "single_agent"
        if drug == "genetic_control":
            category = "genetic"
        if drug in ("verapamil+curcumin", "ketogenic_diet", "gentonik"):
            category = "mixture_or_diet"
        if drug in ("fccp", "rotenone", "staurosporine aglycone", "mg-132", "bortezomib"):
            category = "sentinel"
        reduced.append(
            dict(
                study=study,
                drug=drug,
                category=category,
                label_in_218=prior.get(key(drug), "-"),
                directory_match=continuous.get(key(drug), "-"),
                contrasts=fields["route_rows"] // 3,
                **{
                    k: fields[k]
                    for k in (
                        "route_rows",
                        "core_ready",
                        "core_guards_ready",
                        "with_matches",
                        "capacity",
                        "raw",
                        "specific",
                        "joint",
                        "too_few_wells",
                        "three_arm",
                        "targeted",
                        "incomplete",
                    )
                },
            )
        )
    write(results, "inventory", reduced)
    print("GEO", len(set(r["study"] for r in reduced)), len(reduced), "study-label pairs")
    for cat in ("single_agent", "sentinel", "mixture_or_diet", "genetic"):
        sels = [r for r in reduced if r["category"] == cat]
        all_labels = {r["drug"] for r in sels}
        eligible = {r["drug"] for r in sels if r["contrasts"] or r["targeted"] or r["three_arm"]}
        print(
            cat,
            len(all_labels),
            len(eligible),
            sorted(all_labels - eligible),
            {r["label_in_218"] for r in sels if r["label_in_218"] != "-"},
        )
    for plate in [True, False]:
        selected = [r for r in reduced if (r["study"] == "GSE164788") == plate]
        print(
            "plate" if plate else "other",
            {k: sum(r[k] for r in selected) for k in reduced[0] if isinstance(reduced[0][k], int)},
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]))
