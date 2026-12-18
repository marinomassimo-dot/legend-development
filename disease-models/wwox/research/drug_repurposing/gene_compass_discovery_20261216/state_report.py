"""Report every indexed contrast, including unobservable state tests."""

from collections import Counter
import sys
from pathlib import Path
from rollup import read, write, RUNS, GEO
from stage_metrics import PANELS

KEYS = ["study", "drug", "cell", "time", "control", "context", "nominal_uM"]


def index(r):
    return tuple(GEO.get(r[k], r[k]) if k == "study" else r.get(k, "-") for k in KEYS)


def collect(w):
    paths = [k + "/checks" for k in RUNS + ["run10", "run11", "run13", "run15"]]
    paths += ["run2/tdi_checks_compass", "run8/normalized_checks", "run8/center_checks"]
    for path in paths:
        yield from read(w, path)


def run(w):
    base = {}
    check = {}
    for r in collect(w):
        record = check if r["norm"] == "center" else base
        key = index(r)
        assert key not in record, key
        record[key] = r
    coverage = Counter(index(r) for r in read(w, "summary/routes"))
    assert (
        len(base) == 343
        and set(check) <= set(base) == set(coverage)
        and set(coverage.values()) == {3}
    )
    out = []
    for k, r in sorted(base.items()):
        core = dict(zip(KEYS, k)) | {
            s: r[s] for s in ("norm", "cohort_type", "cohort_sizes", "warnings", "uncovered")
        }
        alt = check.get(k, {})
        for panel in PANELS:
            prefix = panel + "_"
            info = {i[len(prefix) :]: v for i, v in r.items() if i.startswith(prefix)}
            status = alt.get(prefix + "pattern", "not_run")
            flags = alt.get("warnings", "NA")
            missing = alt.get("uncovered", "NA")
            supported = (
                info["pattern"] == "both"
                and status in ["both", "not_run"]
                and r["warnings"] == r["uncovered"] == "-"
                and (not alt or flags == missing == "-")
            )
            out.append(
                core
                | dict(
                    panel=panel,
                    **info,
                    centered=status,
                    alt_flags=flags,
                    alt_missing=missing,
                    pattern_no_flags=int(supported),
                )
            )
    for panel in PANELS:
        records = [r for r in out if r["panel"] == panel]
        print(
            panel,
            len(records),
            dict(Counter(r["pattern"] for r in records)),
            sum(r["pattern_no_flags"] for r in records),
        )
    for name, n in (("late5", 17), ("shared4", 41)):
        available = [r for r in out if r["panel"] == name and r["pattern"] != "unavailable"]
        assert len(available) == n
        assert not any(r["pattern_no_flags"] for r in available)
    assert sorted((r["study"], r["drug"], r["time"]) for r in out if r["pattern"] == "both") == [
        ("GSE277705", "2BAct", "P19"),
        ("GSE277705", "genetic_control", "P19"),
    ]
    write(w / "summary", "state_screen", out)
    # Verify the repeated cases against the independently implemented study-level preparation.
    tests = 0
    for label, filename in [("late5", "coordinated"), ("shared4", "shared")]:
        data = list(read(w, "run15/" + filename))
        for r in out:
            if r["panel"] != label:
                continue
            if r["study"] == "GSE211774":
                name = "E6R"
            elif r["study"] in ["GSE134460", "GSE134467"]:
                name = r["drug"] + "_" + r["time"]
            elif r["study"] in ["GSE277705", "GSE280579"]:
                name = "_".join(r[x] for x in ("drug", "time", "control"))
            else:
                continue
            for prefix, axis in [("raw", "state"), ("relative", "state_minus_lineage")]:
                [record] = [v for v in data if v["assay"] == name and v["axis"] == axis]
                for field in (
                    "status",
                    "missing",
                    "drug_shift",
                    "drug_shift_lo",
                    "drug_shift_hi",
                    "baseline",
                    "baseline_hi",
                    "reference_shift",
                    "interaction",
                    "interaction_lo",
                    "distance_gain",
                    "distance_gain_lo",
                ):
                    assert str(record[field]) == str(r[prefix + "_" + field]), (
                        name,
                        field,
                        record[field],
                        r[prefix + "_" + field],
                    )
                    tests += 1
    assert tests == 576, tests
    print("Selected stage fields verified", tests)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
