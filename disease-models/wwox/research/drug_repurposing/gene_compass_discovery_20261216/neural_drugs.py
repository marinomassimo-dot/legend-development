"""Follow-up of seizure and cell-specific perturbations. Separate comparator and timing challenges."""

import csv
import gzip
import re
import sys
import tarfile
from collections import defaultdict
from pathlib import Path

import numpy as np
from plates import names, selection
from project import normalized, assess, write, disease
from inputs import metadata, aggregate
from extension import three
from transfer import symbols

MONITOR = (
    "ARC EGR1 ARFGEF1 ATP1A2 NPTX2 NPY GAMT KCNC1 SLC32A1 GAD1 HMOX1 NQO1 SLC7A11 NFE2L2".split()
)


def q808(src, out):
    with gzip.open(src / "Rattus_norvegicus.gene_info.gz", "rt") as fp:
        names = {r[1]: r[2] for r in csv.reader(fp, delimiter="\t") if len(r) > 2}
    bundle = {}
    for sid, n in [(189785, 8), (193580, 14), (202301, 3)]:
        meta = metadata(src / f"GSE{sid}_series_matrix.txt.gz")
        with tarfile.open(src / f"GSE{sid}_RAW.tar") as arch:
            assert len(meta) == n
            data = []
            for record in meta:
                entry = next(e for e in arch if e.name.startswith(record["geo_accession"] + "_"))
                d = defaultdict(float)
                enc = (
                    "utf-16" if record["geo_accession"] in ("GSM6108187", "GSM6108188") else "utf-8"
                )
                with gzip.open(arch.extractfile(entry), "rt", encoding=enc) as fp:
                    rd = csv.reader(fp, delimiter="\t")
                    head = next(rd)
                    pos = 2 if head[1] == "gene_id" else 1
                    rowcount = 0
                    for row in rd:
                        rowcount += 1
                        match = re.search(r"GeneID:(\d+)", row[0])
                        if match and match[1] in names:
                            d[names[match[1]].upper()] += float(row[pos])
                out["q808_coverage"].append(
                    dict(
                        series=sid,
                        gsm=record["geo_accession"],
                        rows=rowcount,
                        mapped=len(d),
                        fingerprint=int(len(d) > 10000),
                    )
                )
                if len(d) > 10000:
                    data.append(d)
            if sid == 202301:
                assert len(data) == 1
                meta = [meta[1]]
            else:
                assert len(data) == n
            genes = sorted(set.intersection(*(set(d) for d in data)))
            assert len(genes) > 10000
            bundle[sid] = ({g: np.array([d[g] for d in data]) for g in genes}, meta)
    for a, b in [(189785, 193580), (202301, 193580), (202301, 189785)]:
        x, y = bundle[a], bundle[b]
        common = sorted(x[0].keys() & y[0].keys())
        A, B = [np.stack([z[0][g] for g in common]) for z in [x, y]]
        for k, r in enumerate(x[1]):
            u = np.log2(1 + A[:, k])
            corrs = np.corrcoef(u, np.log2(1 + B).T)[0, 1:]
            j = np.argmax(corrs)
            out["fingerprints"].append(
                dict(
                    source=a,
                    comparison=b,
                    sample=r["geo_accession"],
                    closest=y[1][j]["geo_accession"],
                    common=len(common),
                    correlation=corrs[j],
                    other_best=sorted(corrs)[-2],
                    agree=int(np.isclose(A[:, k], B[:, j], rtol=1e-5, atol=1e-6).sum()),
                )
            )
    data, meta = bundle[193580]
    arms = [[i for i, r in enumerate(meta) if z in r["title"]] for z in ["control", "PTZ", "Q808"]]
    assert list(map(len, arms)) == [4, 5, 5]
    three(
        "GSE193580",
        "PTZ",
        "Q808",
        [dict(batch="not_reported")] * 14,
        arms,
        data,
        "FPKM",
        out,
        context="hip",
    )


def libraries(src, acc, ids=None):
    columns = []
    rows = metadata(src / f"GSE{acc}_series_matrix.txt.gz")
    with tarfile.open(src / f"GSE{acc}_RAW.tar") as arch:
        for record in rows:
            entry = next(e for e in arch if e.name.startswith(record["geo_accession"] + "_"))
            y = defaultdict(float)
            with gzip.open(arch.extractfile(entry), "rt") as fp:
                for r in csv.reader(fp, delimiter="\t"):
                    if len(r) != 2 or r[0].startswith("__"):
                        continue
                    gene = ids.get(r[0].split(".")[0]) if ids else r[0].upper()
                    if gene:
                        y[gene] += float(r[1])
            columns.append(y)
    genes = sorted(set.intersection(*(set(y) for y in columns)))
    assert len(genes) > 10000, (acc, len(genes))
    return rows, {g: np.array([y[g] for y in columns]) for g in genes}


def paired(src, out, refs):
    rows, data = libraries(src, 109328)
    arms = [
        [i for i, r in enumerate(rows) if r["title"].startswith(g)] for g in ["WT", "SAL", "ROM"]
    ]
    assert list(map(len, arms)) == [3, 3, 2]
    den = sum(data.values()) / 1e6
    three(
        "GSE109328",
        "Shank3",
        "romidepsin",
        [dict(batch="not_reported")] * 8,
        arms,
        {g: v / den for g, v in data.items()},
        "CPM",
        out,
    )
    with gzip.open(src / "GSE309506_Riluzole_treatment_raw_counts.txt.gz", "rt") as fp:
        rd = csv.reader(fp, delimiter="\t")
        labels = next(rd)[1:]
        table = list(rd)
    lookup = names(src)
    data = aggregate([lookup.get(r[0].split(".")[0]) for r in table], [r[1:] for r in table])
    arms = [[labels.index(f"{m}_{i}") for i in range(1, 10)] for m in ["DMSO", "Riluzole"]]
    idx, x = normalized(data, "counts", arms)
    tag = dict(
        study="GSE309506",
        drug="riluzole",
        cell="ALS_motor",
        time="variable",
        control="paired_DMSO",
        context="org",
        norm="counts",
    )
    assess(idx, x, arms, "org", refs["org"], tag, out, paired=True)


def neurons(files, src, out, refs):
    meta, data = libraries(src, 270378, symbols(files))
    for t in ["6h", "24h"]:
        for conc in ["0.325", "0.75", "1.5", "3"]:
            arms = [
                [i for i, r in enumerate(meta) if r["title"].endswith("_" + d + "_" + t)]
                for d in ("CTR", "CBD" + conc)
            ]
            assert list(map(len, arms)) == [3, 3], (t, conc, [r["title"] for r in meta])
            idx, x = normalized(data, "counts", arms)
            tag = dict(
                study="GSE270378",
                drug="cannabidiol",
                cell="hypothalamic_" + conc + "uM",
                time=t,
                control="CTR",
                context="ctx",
                norm="counts",
            )
            assess(idx, x, arms, "ctx", refs["ctx"], tag, out)

    agents = {"CBD": "cannabidiol", "DMF": "dimethyl_fumarate", "MMF": "monomethyl_fumarate"}
    for series in (274435, 274859):
        micro = series == 274859
        for t in ["4h", "24h"]:
            for d in list(agents) + ([] if micro else ["DMSO"]):
                vehicle = "LPS" if micro else "EtOH" if d in ("CBD", "DMSO") else "DMSO"
                with gzip.open(
                    src / f"GSE{series}_DESeq2_results_{d}_vs_{vehicle}_t{t}_W_basal.tsv.gz", "rt"
                ) as fp:
                    rd = csv.DictReader(fp, delimiter="\t")
                    names = rd.fieldnames[13:-1]
                    trt = ("LPS_" if micro else "") + d
                    arms = [
                        [i for i, n in enumerate(names) if n.upper().startswith(g.upper() + "_")]
                        for g in [vehicle, trt]
                    ]
                    if micro:
                        arms[0] = [i for i, n in enumerate(names) if n.startswith(f"LPS_{t}_")]
                    assert list(map(len, arms)) == [3, 3], (series, d, names, arms)
                    valid = defaultdict(list)
                    for r in rd:
                        g = r["symbol"].upper()
                        if g not in ("", "NA", "-") and all(r[k] not in ("NA", "") for k in names):
                            valid[g].append(r)
                table = {g: rows[0] for g, rows in valid.items() if len(rows) == 1}
                data = {g: np.array([r[n] for n in names], float) for g, r in table.items()}
                idx, x = normalized(data, "normalized", arms)
                tag = dict(
                    study=f"GSE{series}",
                    drug=agents.get(d, "vehicle_control"),
                    cell="microglia" if micro else "primary_hippocampal",
                    time=t,
                    control=vehicle,
                    context="hip",
                    norm="normalized",
                )
                if d in agents:
                    assess(idx, x, arms, "hip", refs["hip"], tag, out)
                for g in MONITOR:
                    if g not in table:
                        continue
                    r = table[g]
                    shift = (
                        x[idx[g], arms[1]].mean() - x[idx[g], arms[0]].mean() if g in idx else "NA"
                    )
                    out["authors"].append(
                        tag
                        | dict(
                            gene=g,
                            lfc=r["log2FC"],
                            q=r["padj"],
                            shift=shift,
                            agree=int(shift * float(r["log2FC"]) > 0)
                            if shift != "NA" and r["log2FC"] not in ("", "NA")
                            else "NA",
                        )
                    )


def diazepam(src, out, refs):
    symbols = {}
    with (src / "GPL20775.tsv").open() as fp:
        next(fp)
        for line in fp:
            row = line.split("\t", 10)
            options = {
                s.split(" // ")[1].strip().upper() for s in row[9].split(" /// ") if " // " in s
            }
            if len(options) == 1 and not options & {"", "---", "NA"}:
                symbols[row[0]] = options.pop()
    path = src / "GSE76700-GPL20775_series_matrix.txt.gz"
    meta = metadata(path)
    with gzip.open(path, "rt") as fp:
        rd = csv.reader(fp, delimiter="\t")
        header = next(r[1:] for r in rd if r and r[0] == "ID_REF")
        assert header == [r["geo_accession"] for r in meta]
        raw = defaultdict(list)
        for row in rd:
            if row and row[0] in symbols:
                raw[symbols[row[0]]].append(np.array(row[1:], float))
    assert len(raw) > 10000
    labels = sorted(raw)
    idx = {g: i for i, g in enumerate(labels)}
    v = np.stack([np.median(raw[g], axis=0) for g in labels])
    for region, ctx in [("cerebral cortex", "ctx"), ("hippocampus", "hip")]:
        arms = [
            [i for i, r in enumerate(meta) if r["tissue region"] == region and r["agent"] == name]
            for name in ("control", "DZP")
        ]
        assert list(map(len, arms)) == [3, 3]
        tag = dict(
            study="GSE76700",
            drug="diazepam",
            cell=region,
            time="10d",
            control="intralipid",
            context=ctx,
            norm="RMA",
        )
        assess(idx, v, arms, ctx, refs[ctx], tag, out)
        for g in MONITOR:
            if g in idx:
                effects = [x[arms[1]].mean() - x[arms[0]].mean() for x in raw[g]]
                out["probes"].append(
                    tag | dict(gene=g, n=len(effects), low=min(effects), high=max(effects))
                )


def run(files, src, folder):
    folder.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    refs = {"hip": disease(files, 2), "ctx": disease(files, 1), "org": selection(files, src)}
    for func, args in [
        (q808, (src, records)),
        (paired, (src, records, refs)),
        (neurons, (files, src, records, refs)),
        (diazepam, (src, records, refs)),
    ]:
        print(func.__name__, flush=True)
        func(*args)
        for k, r in records.items():
            write(folder, k, r)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
