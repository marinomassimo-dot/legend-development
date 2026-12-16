"""Test an RNA surrogate against a known difference between treatment schedules."""

import csv
import gzip
import re
import tarfile
import sys
from pathlib import Path
from collections import defaultdict

import numpy as np
from plates import selection, names
from project import normalized, assess, write, compare
from inputs import metadata, aggregate
from extension import three

GENES = "EGR1 ARC NPTX2 GAMT ARFGEF1 DLG4 RELN GRM3 NXPH1 CHRM3 NRXN2 EPHB1".split()


def tsc2(files, src, out, refs):
    path = src / "GSE286949_series_matrix.txt.gz"
    meta = metadata(path)
    with gzip.open(path, "rt") as fp:
        libraries, labels = [
            r[1:] for r in csv.reader(fp, delimiter="\t") if r and r[0] == "!Sample_description"
        ]
    assert len(meta) == len(set(labels)) == 96
    with gzip.open(src / "GSE286949_expression_counts.csv.gz", "rt") as fp:
        rd = csv.reader(fp)
        wells = next(rd)
        assert sorted(wells) == sorted(labels)
        table = list(rd)
    lookup = names(src)
    counts = aggregate([lookup.get(r[0].split(".")[0]) for r in table], [r[1:] for r in table])
    p = defaultdict(list)
    for rec, label, lib in zip(meta, labels, libraries, strict=True):
        batch, genotype, *detail = lib.split("_")[1:]
        assert rec["genotype"] == {"WT": "TSC2+/+", "HET": "TSC2+/-", "NULL": "TSC2-/-"}[genotype]
        used = False
        if genotype in ("WT", "NULL") and len(detail) == 2 and detail[0] in ("Chronic", "Acute"):
            start = {"Chronic": "D10", "Acute": "D30"}[detail[0]]
            drug = {"VC": "DMSO", "RAPA": "Rapamycin 20nM"}[detail[1]]
            assert rec["treatment"] == start + " " + drug, (label, lib, rec["treatment"])
            arm = (2 if genotype == "NULL" else 0) + int(detail[1] == "RAPA")
            p[batch, start, arm].append(wells.index(label))
            used = True
        out["blocks"].append(
            dict(
                well=label,
                block=batch,
                genotype=genotype,
                treatment=rec["treatment"],
                eligible_arm=int(used),
                sum_mapped=sum(v[wells.index(label)] for v in counts.values()),
            )
        )
    starts = ["D10", "D30"]
    complete = {
        t: {b for b, u, a in p if u == t and all((b, t, k) in p for k in range(4))} for t in starts
    }
    common = sorted(set.intersection(*complete.values()))
    assert len(common) == 2
    for t in starts:
        for lab, units in [("shared", common), ("complete", sorted(complete[t]))]:
            # Normalize each library, then average the log expression per date and arm.
            cols = [[p[b, t, a] for b in units] for a in range(4)]
            idx, x = normalized(counts, "counts", [sum(groups, []) for groups in cols])
            y = np.stack([x[:, ii].mean(axis=1) for groups in cols for ii in groups], axis=1)
            arms = np.arange(y.shape[1]).reshape(4, -1).tolist()
            tag = dict(
                study="GSE286949",
                drug="rapamycin",
                cell="TSC2_NGN2",
                time=t,
                control=lab,
                context="org",
                norm="counts",
            )
            assess(idx, y, arms, "org", refs, tag, out, paired=True)
            if lab == "shared":
                for g in GENES:
                    if g not in idx:
                        continue
                    v = y[idx[g]].reshape(4, -1)
                    for b, effect in zip(units + ["mean"], [*v.T, v.mean(1)], strict=True):
                        gap = refs[g].gap if g in refs else "NA"
                        metrics = compare(0, *effect)
                        out["timing"].append(
                            dict(
                                gene=g,
                                wwox_gap=gap,
                                block=b,
                                start=t,
                                **{
                                    k: metrics[k]
                                    for k in (
                                        "baseline",
                                        "drug_shift",
                                        "reference_shift",
                                        "distance_gain",
                                        "interaction",
                                    )
                                },
                            )
                        )
    for g in GENES:
        obs = {(r["block"], r["start"]): r for r in out["timing"] if r["gene"] == g}
        if len(obs) != 6:
            continue
        for b in common + ["mean"]:
            e, l = [obs[b, t] for t in starts]
            delta = e["interaction"] - l["interaction"]
            gain = e["distance_gain"] - l["distance_gain"]
            shared = bool(
                e["wwox_gap"] != "NA" and max(e["wwox_gap"], e["baseline"], l["baseline"]) <= -0.25
            )
            passed = (
                shared
                and min(delta, gain, e["interaction"], e["distance_gain"]) > 0
                and e["reference_shift"] >= -0.15
            )
            out["timing_diff"].append(
                dict(
                    gene=g,
                    block=b,
                    wwox_gap=e["wwox_gap"],
                    early_gap=e["baseline"],
                    late_gap=l["baseline"],
                    early_gain=e["distance_gain"],
                    late_gain=l["distance_gain"],
                    early_drift=e["reference_shift"],
                    late_drift=l["reference_shift"],
                    early_minus_late_interaction=delta,
                    early_minus_late_gain=gain,
                    shared_start=int(shared),
                    directional_check=int(passed),
                )
            )


def tsc1(src, out, refs):
    with gzip.open(src / "GSE239412_raw_counts.txt.gz", "rt") as fp:
        rd = csv.reader(fp, delimiter="\t")
        labels = next(rd)[1:]
        raw = list(rd)
    data = aggregate([r[0] for r in raw], [r[1:] for r in raw])
    for part in ["Total", "Poly"]:
        arms = [
            [labels.index(f"{m}_{d}_rep{i}_{part}") for i in [1, 2, 3]]
            for m in ["WT", "TSC1null"]
            for d in ["DMSO", "Rapamycin"]
        ]
        idx, x = normalized(data, "counts", arms)
        tag = dict(
            study="GSE239412",
            drug="rapamycin",
            cell="TSC1_NPC_" + part,
            time="2h",
            control="DMSO",
            context="org",
            norm="counts",
        )
        assess(idx, x, arms, "org", refs, tag, out)


def benchmarks(src, out, callback=None):
    def three_arm(geo, model, drug, arms, data, method):
        if callback:
            return callback(geo, model, drug, arms, data, method)
        count = next(iter(data.values())).size
        print(geo, model, drug, [len(a) for a in arms], len(data), flush=True)
        three(
            geo,
            model,
            drug,
            [dict(batch="not_reported")] * count,
            arms,
            data,
            method,
            out,
            context="ctx" if model.endswith("_cx") else "hip",
        )

    # Three-arm external genetic rescue, no independent treatment of reference.
    meta = metadata(src / "GSE171191_series_matrix.txt.gz")
    with gzip.open(src / "GSE171191_normalized_counts.tsv.gz", "rt") as fp:
        rd = csv.reader(fp, delimiter="\t")
        labels = next(rd)[2:]
        raw = list(rd)
    data = aggregate([r[0] for r in raw], [r[2:] for r in raw])
    assert len(labels) == 23 and len(meta) == 24
    missing = {r["title"].split()[0] for r in meta} - set(labels)
    assert missing == {"19C_S19"}, missing
    for region in ("cx", "hip"):
        arms = [
            [
                labels.index(r["title"].split()[0])
                for r in meta
                if r["title"].split()[-1] == gen + "_" + region and r["title"].split()[0] in labels
            ]
            for gen in ("wt", "het", "rec")
        ]
        assert list(map(len, arms)) == [4, 4, 3 if region == "cx" else 4]
        three_arm("GSE171191", "Scn1a_" + region, "genetic_control", arms, data, "deposited")

    meta = metadata(src / "GSE277743_series_matrix.txt.gz")
    with gzip.open(src / "GSE277743_process_data.xls.gz", "rt") as fp:
        rd = csv.reader(fp, delimiter="\t")
        header = next(rd)
        raw = list(rd)
    for prefix in ("tpm", "read_count", "fpkm"):
        cols = [header.index(r["description"].replace("fpkm", prefix)) for r in meta]
        assert [header[i].split("_")[-1][:-1] for i in cols] == ["s"] * 3 + ["k"] * 3 + ["kn"] * 3
        data = aggregate([r[2] for r in raw], [[r[i] for i in cols] for r in raw])
        method = prefix.upper()
        if prefix == "read_count":
            den = sum(data.values()) / 1e6
            data = {g: v / den for g, v in data.items()}
            method = "CPM"
        three_arm(
            "GSE277743",
            "KA",
            "butylphthalide",
            [list(range(a, a + 3)) for a in (0, 3, 6)],
            data,
            method,
        )

    meta = metadata(src / "GSE189785_series_matrix.txt.gz")
    with gzip.open(src / "Rattus_norvegicus.gene_info.gz", "rt") as info:
        symbols = {r[1]: r[2].upper() for r in csv.reader(info, delimiter="\t") if len(r) > 2}
    libraries = []
    with tarfile.open(src / "GSE189785_RAW.tar") as arch:
        for r in meta:
            entry = next(z for z in arch if z.name.startswith(r["geo_accession"] + "_"))
            d = defaultdict(float)
            with gzip.open(arch.extractfile(entry), "rt") as fp:
                rd = csv.reader(fp, delimiter="\t")
                assert next(rd)[1] == r["title"]
                for row in rd:
                    gene = re.search(r"GeneID:(\d+)", row[0])
                    if gene and gene[1] in symbols:
                        d[symbols[gene[1]]] += float(row[1])
            libraries.append(d)
    genes = sorted(set.intersection(*(set(d) for d in libraries)))
    assert len(genes) > 10000
    data = {g: np.array([d[g] for d in libraries]) for g in genes}
    three_arm("GSE189785", "PTZ", "Q808", [[0, 1, 2], [3, 4, 5], [6, 7]], data, "FPKM")


def run(files, src, folder):
    folder.mkdir(exist_ok=True, parents=True)
    out = defaultdict(list)
    refs = selection(files, src)
    tsc2(files, src, out, refs)
    tsc1(src, out, refs)
    benchmarks(src, out)
    for key, rows in out.items():
        write(folder, key, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
