"""Recheck decisions with the shared skill. Fixed panels per stratum."""

import csv
import io
import sys
from pathlib import Path

import numpy as np

from inputs import fpkm, ts
from project import write, normalized, contrasts, disease, MONITOR
from transfer import hdac
from nuclei import tdi_rows
from inputs import aggregate
import stability


def challenge(name, meta, data, designs, drugs, selection, folder, regions, scale):
    folder.mkdir(exist_ok=True, parents=True)
    first = designs[0]
    idx, x = normalized(data, scale, first)
    all_samples = sorted({i for arms in designs for a in arms for i in a})
    labels = {i: meta[i]["geo_accession"] for i in all_samples}
    required = stability.FOUR if len(first) == 4 else stability.TWO
    genes = [
        g
        for g, i in idx.items()
        if (g in selection or len(first) == 4) and np.isfinite(x[i, all_samples]).all()
    ]
    with (folder / "log.tsv").open("w") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["gene", *labels.values()])
        for g in genes:
            writer.writerow([g, *x[idx[g], all_samples]])
    args = ["--units", str(folder / "log.tsv"), "--context", regions]
    for j, arms in enumerate(designs):
        rows = [
            dict(sample=labels[i], unit=labels[i], arm=a)
            for a, ii in zip(required, arms)
            for i in ii
        ]
        write(folder, "design" + str(j), rows)
        args.extend(["--design", str(folder / ("design" + str(j) + ".tsv"))])
    if len(first) == 2:
        write(
            folder,
            "disease",
            [
                dict(
                    gene=g,
                    reference_vehicle=selection[g].level,
                    mutant_vehicle=selection[g].level + selection[g].gap,
                )
                for g in genes
            ],
        )
        args.extend(["--selection", str(folder / "disease.tsv"), "--model", "reference"])
    else:
        args.extend(["--model", "transfer"])
    stream = io.StringIO()
    stability.main(
        args
        + ["--shift-threshold", "0.25", "--peer-fraction", "0.10", "--genes", *sorted(MONITOR)],
        stream,
    )
    cols = "gene role match_status bounded_n drug_shift interaction distance_gain bounded_oriented_ge bounded_joint_ge".split()
    out = []
    for row in csv.DictReader(stream.getvalue().splitlines(), delimiter="\t"):
        out.append(
            dict(study=name, drug=drugs, region=regions)
            | {k: row[k] for k in cols}
            | {
                k: v
                for k, v in row.items()
                if k.startswith("sensitivity_")
                or k.startswith("reference_drug_")
                or k.startswith("reference_ge_fraction")
                or k in ("stability_alerts", "computed_omissions", "unavailable_omissions")
            }
        )
    return out


def run(files, folder, out, work):
    out.mkdir(exist_ok=True, parents=True)
    sel = disease(files, 1)
    results = []
    meta, data = fpkm(folder, 117174)
    controls = []
    for drug, cell, _, ctrl, arms in contrasts("PFC", meta):
        if ctrl == "SALI":
            controls = [arms]
        else:
            controls.append(arms)
            results.extend(
                challenge("GSE117174", meta, data, controls, drug, sel, work / drug, "ctx", "FPKM")
            )
    ref = [[controls[0][0], controls[1][0]]]
    results.extend(
        challenge(
            "GSE117174", meta, data, ref, "saline_II_vs_I", sel, work / "saline", "ctx", "FPKM"
        )
    )
    meta, data = ts(folder)
    for drug, cell, _, ctrl, arms in contrasts("Ts65Dn", meta):
        if ctrl != "water":
            continue
        results.extend(
            challenge(
                "GSE252135",
                meta,
                data,
                [arms],
                drug,
                sel,
                work / cell,
                "ctx" if cell == "Cortex" else "hip",
                "counts",
            )
        )
    meta, arms, data = hdac(files, folder)
    results.extend(
        challenge("GSE211774", meta, data, [arms], "E6R", sel, work / "E6R", "ctx", "counts")
    )
    meta = tdi_rows(folder)
    arms = [
        [i for i, r in enumerate(meta) if r["group"] == arm] for arm in ["W0", "W1", "M0", "M1"]
    ]
    vals = []
    for m in meta:
        with np.load(folder / "pb" / (m["geo_accession"] + ".npz"), allow_pickle=False) as z:
            genes = z["symbols"].tolist()
            vals.append(z["all"])
    data = aggregate(genes, np.stack(vals, axis=1))
    results.extend(
        challenge("GSE334405", meta, data, [arms], "TDI", sel, work / "TDI", "hip", "counts")
    )
    write(out, "stability", results)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
