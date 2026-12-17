"""Produce local report tables from a replay. No network or external publication."""

from pathlib import Path
import sys
import shutil
from collections import Counter
from rollup import read, write


def row(rows, **filters):
    [answer] = [r for r in rows if all(r[k] == v for k, v in filters.items())]
    return answer


def tables(w):
    out = w / "summary"
    for item in (
        "run2/held run6/within_donor run12/axes run12/guards run12/pools run14/comparison "
        "run15/overlap run15/ceiling run15/stress run15/shared run15/coordinated "
        "run15/nuclear_gene run15/nuclear_mixture run15/nuclear_summary"
    ).split():
        dest = item.split("/")[-1]
        shutil.copyfile(w / (item + ".tsv"), out / (dest + ".tsv"))
    checks = [
        ("run1/genes", "Haloperidol", "ARC KCNC1 NPTX2"),
        ("run1/genes", "Lamivudine", "KCNC1"),
        ("run2/genes", "E6R", "MOG CMTM5 MAG PLP1 CNP MBP MYRF"),
        ("run2/tdi_genes_compass", "TDI", "ARC PVALB"),
        ("run4/genes", "stigmasterol", "CMTM5 MBP PLP1 CNP MAG MYRF ARC EGR1 NPTX2 SLC16A7"),
        ("run6b/genes", "galinex", "MOG MAG PLP1 CMTM5"),
        ("run13/genes", "dimethyl_fumarate", "ARC EGR1 NPTX2 NPY"),
        ("run13/genes", "monomethyl_fumarate", "ARC EGR1 NPTX2 NPY"),
        ("run15/genes", "2BAct", "MOG MBP PLP1 CNP MAG MYRF CMTM5"),
        ("run15/genes", "genetic_control", "MOG MBP PLP1 CNP MAG MYRF CMTM5"),
        ("run15/genes", "bryostatin-1", "CMTM5"),
    ]
    examples = []
    for src, drug, genes in checks:
        keep = [
            x
            for x in read(w, src)
            if x["drug"].lower() == drug.lower()
            and x["gene"] in genes.split()
            and x["norm"] != "center"
        ]
        assert keep, (drug, sorted({x["drug"] for x in read(w, src)}))
        examples.extend(keep)
    write(out, "examples", examples)
    write(
        out,
        "lineage",
        [r for r in read(w, "run4/lineage") if r["target"] in ["core", "MOG", "CMTM5"]],
    )
    write(
        out,
        "response",
        [
            {k: v for k, v in r.items() if not k.startswith(("cohort_", "shared4_", "late5_"))}
            for r in read(w, "run13/checks")
            if r["study"] == "GSE274435" and r["norm"] != "center"
        ],
    )
    write(
        out,
        "maturation",
        [
            r
            for r in read(w, "run10/maturation_check")
            if r["line"] in ("GENtoniK_DMSO", "iPSC", "iPSC_2", "iPSC_3")
        ],
    )
    write(
        out,
        "nbp_splits",
        [r for r in read(w, "run12/split") if r["gene"] == "SLC32A1" and r["method"] == "CPM"],
    )
    # Non-exchangeable strata. Counts are for opportunity only.
    counts = []
    for route in ["inhibition", "axonal", "plasticity"]:
        data = [r for r in read(out, "routes") if r["route"] == route]
        counts.append(
            dict(
                route=route,
                contrasts=len(data),
                **{
                    field: sum(int(r[field]) for r in data)
                    for field in [
                        "measurable",
                        "with_guards",
                        "with_matches",
                        "capacity",
                        "raw",
                        "specific",
                        "joint",
                    ]
                },
            )
        )
    write(out, "denominators", counts)
    validate(out)


def validate(out):
    inventory = list(read(out, "inventory"))
    assert len({r["study"] for r in inventory}) == 60 and len(inventory) == 164
    candidates = [
        r
        for r in inventory
        if r["category"] == "single_agent"
        and any(int(r[k]) for k in ("contrasts", "three_arm", "targeted"))
    ]
    assert len({r["drug"] for r in candidates}) == 127
    assert len({r["drug"] for r in candidates if r["label_in_218"] == "-"}) == 121
    routes = list(read(out, "routes"))
    assert len(routes) == 1029 and sum(int(r["joint"]) for r in routes) == 0
    assert Counter(r["route"] for r in routes if r["capacity"] == "1") == {"inhibition": 13}
    assert len({r["drug"] for r in routes if r["capacity"] == "1"}) == 7
    assert Counter(r["route"] for r in routes if r["raw"] == "1") == {"axonal": 3, "inhibition": 1}
    baseline = list(read(out, "overlap"))
    assert len(baseline) == 315
    assert [
        int(row(baseline, context="ctx", dropped_column="none", gene=g)["bounded"])
        for g in ("ARC", "EGR1", "MBP", "CMTM5")
    ] == [0, 2, 0, 60]
    for g, drift, mutant in [("MOG", -0.210756, 0.296264)]:
        r = row(read(out, "examples"), gene=g, drug="E6R")
        assert (
            abs(float(r["reference_shift"]) - drift) < 1e-5
            and abs(float(r["drug_shift"]) - mutant) < 1e-5
        )
    rr = row(read(out, "pools"), gene="SLC32A1", model="KA", method="CPM", pool="KA")
    assert (rr["ge"], rr["n"], rr["gain_ge"], rr["passes"]) == ("3", "121", "65", "0")
    assert row(read(out, "guards"), model="KA", method="CPM", gene="NPTX2")["reproduce"] == "9"
    assert len(list(read(out, "nbp_splits"))) == 27
    assert (
        row(read(out, "within_donor"), age="Ped", method="CPM", target="core")[
            "positive_differences"
        ]
        == "4"
    )
    assert len(list(read(out, "maturation"))) == 4
    for target in ["ARC", "EGR1", "NPTX2"]:
        r = row(read(out, "comparison"), drug="DMF", control="MMF", target=target, time="24h")
        assert float(r["author_mean"]) > 1 and float(r["paired_lower"]) > 0
    full = list(read(out, "coordinated"))
    common = list(read(out, "shared"))
    for axis in ["state", "state_minus_lineage"]:
        assert row(full, assay="cortex", axis=axis)["robust"] == "1"
        assert row(full, assay="hippocampus", axis=axis)["status"] == "incomplete_markers"
        assert (
            row(full, assay="2BAct_P19_Control Diet", axis=axis)["status"] == "incomplete_markers"
        )
        r = row(common, assay="2BAct_P19_Control Diet", axis=axis)
        assert (r["robust"], r["joint_ge"], r["allocations"]) == ("1", "3", "700")
        for label in ("E6R", "2BAct_P14_Control Diet"):
            assert row(common, assay=label, axis=axis)["robust"] == "0"
    assert all(
        r["unsupported"] != "-"
        for r in read(out, "nuclear_summary")
        if r["group"] != "all_retained"
    )
    print("Study table checks passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    tables(Path(sys.argv[1]))
