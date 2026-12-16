"""Energy, acetate and IDO1. Keep each species, exposure background and line separate."""

from collections import Counter, defaultdict
from pathlib import Path
import csv
import gzip
import re
import sys
import tarfile

import numpy as np

from stages import public, align, matrix
from plates import names, selection
from transfer import symbols, wwox
from project import normalized, assess, disease, gc, write, summarize_matrix
from extension import three

IDO = "IDO1 TDO2 KMO KYNU AHR CYP1A1 CYP1B1 ARNT SLC2A1 SLC16A1 SLC16A3 SLC16A7 LDHA LDHB PDK1 HIF1A".split()


def read_ido(src, out):
    info = public(src, 245823)
    by_gsm = {r["geo_accession"]: i for i, r in enumerate(info)}
    symbols = names(src)
    counts = defaultdict(lambda: np.zeros(len(info)))
    used = set()
    with tarfile.open(src / "GSE245823_RAW.tar") as arch:
        for entry in arch:
            i = by_gsm[entry.name.split("_")[0]]
            assert i not in used and entry.name in info[i]["supplementary_file_1"]
            used.add(i)
            with gzip.open(arch.extractfile(entry), "rt") as f:
                assert next(f).split("\t")[5] == "TPM"
                for ln in f:
                    label = ln.split("\t", 1)[0].split(".")[0]
                    if label in symbols:
                        counts[symbols[label]][i] += float(ln.rsplit("\t", 2)[-2])
    assert len(used) == 120
    np.savez(out / "ido.npz", genes=np.array(list(counts)), data=np.stack(list(counts.values())))


def add_ido_baseline(files, src, records):
    for name, check, data, arms, sex in wwox(files, src):
        if check != "original":
            continue
        for g in IDO:
            r = dict(model=name, gene=g, n="/".join(map(str, map(len, arms))))
            info = dict(mean_a="NA", mean_b="NA", gap="NA", lo="NA", hi="NA", coverage="absent")
            if g in data:
                a, b = [data[g][ii] for ii in arms]
                groups = [np.log2(1 + v)[None, :] for v in (a, b)]
                gap = summarize_matrix(groups)["shift"][0]
                info.update(
                    mean_a=a.mean(),
                    mean_b=b.mean(),
                    gap=gap[0],
                    lo=min(gap[1:]),
                    hi=max(gap[1:]),
                    coverage="detected" if min(a.mean(), b.mean()) >= 1 else "low",
                )
            records["untreated_ido"].append(r | info)


def ido(src, folder, records):
    info = public(src, 245823)
    ds = np.load(folder / "ido.npz")
    mat, genes = ds["data"], ds["genes"].tolist()
    lines = sorted(set(r["cell line"] for r in info))
    assert len(lines) == 10
    for cell in ["Astrocytes", "Neurons"]:
        for batch in ["all", "1", "2"]:
            entries = []
            for j, line in enumerate(lines):
                eligible = [
                    i
                    for i, m in enumerate(info)
                    if m["cell line"] == line
                    and m["cell type"] == cell
                    and (batch == "all" or m["rnaseq batch"] == batch)
                ]
                for label in ("VEH", "IDO1i"):
                    ids = [i for i in eligible if info[i]["treatment"] == label]
                    if len(ids) < 2:
                        assert batch != "all"
                        continue
                    assert len({info[i]["replicate"] for i in ids}) == len(ids)
                    entries.append((j, info[ids[0]]["diagnosis"], label, ids))
            arms = [
                [i for i, (j, diag, tr, ids) in enumerate(entries) if diag == d and tr == t]
                for d in ["CN", "AD"]
                for t in ["VEH", "IDO1i"]
            ]
            pairs = [[entries[i][0] for i in group] for group in arms]
            assert pairs[0] == pairs[1] and pairs[2] == pairs[3]
            pooled = np.stack(
                [np.log2(1 + mat[:, ids]).mean(1) for _, _, _, ids in entries], axis=1
            )
            raw = np.stack([mat[:, ids].mean(1) for _, _, _, ids in entries], axis=1)
            good = (raw[:, arms[0]].mean(1) >= 1) & (raw[:, arms[2]].mean(1) >= 1)
            for g in IDO + ["ARC", "EGR1", "NPTX2", "GAPDH", "GAMT", "ATP1A2", "SLC1A2"]:
                k = dict(cell=cell, batch=batch, gene=g, n_ref=len(arms[0]), n_other=len(arms[2]))
                r = dict(
                    coverage="absent",
                    ref="NA",
                    model="NA",
                    gap="NA",
                    shift="NA",
                    drift="NA",
                    interaction="NA",
                    gain="NA",
                )
                if g in genes:
                    i = genes.index(g)
                    a, b, c, d = [pooled[i, ii].mean() for ii in arms]
                    r.update(
                        coverage="detected" if good[i] else "low",
                        ref=a,
                        model=c,
                        gap=c - a,
                        shift=d - c,
                        drift=b - a,
                        interaction=d - c - b + a,
                        gain=abs(c - a) - abs(d - a),
                    )
                records["ido"].append(k | r)
            if batch == "all":
                assert list(map(len, arms)) == [6, 6, 4, 4]
                idx = {g: i for i, g in enumerate(np.array(genes)[good].tolist())}
                yield (
                    "GSE245823",
                    "PF-06840003",
                    cell,
                    "4h reunion",
                    "VEH",
                    "org",
                    "TPM",
                    idx,
                    pooled[good],
                    arms,
                    pairs,
                )


def acetate(src, records):
    with gzip.open(src / "GSE225983_Acetate_Abx_VOOM_matrix.txt.gz", "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        samples = align(public(src, 225983), next(rd), lambda r: r["title"])
        rows = list(rd)
    genes = [r[0].upper() for r in rows]
    frequency = Counter(genes)
    x = np.array([r[1:] for r in rows], float)
    for start, drug in [("control", "acetate"), ("abx", "abx_and_acetate")]:
        arms = [
            [i for i, r in enumerate(samples) if r["genotype"] == g and r["treatment"] == t]
            for g in ("WT", "KO")
            for t in (start, drug)
        ]
        good = (
            (x[:, arms[0]].mean(1) >= 0)
            & (x[:, arms[2]].mean(1) >= 0)
            & np.array([frequency[g] == 1 for g in genes])
        )
        idx = {g: i for i, g in enumerate(np.array(genes)[good].tolist())}
        sex = {}
        for s in ("m", "f"):
            ii = [[i for i in group if samples[i]["Sex"] == s] for group in arms]
            assert min(map(len, ii)) > 0
            sex[s] = [x[good][:, a].mean(1) for a in ii]
        for g in sorted(set(idx) & set(gc.directions("ctx"))):
            i = idx[g]
            for label, vals in list(sex.items()) + [
                ("balanced", np.mean(list(sex.values()), axis=0))
            ]:
                a, b, c, d = [z[i] for z in vals]
                records["acetate"].append(
                    dict(
                        control=start,
                        gene=g,
                        weighting=label,
                        gap=c - a,
                        shift=d - c,
                        drift=b - a,
                        interaction=d - c - b + a,
                        gain=abs(c - a) - abs(d - a),
                    )
                )
        yield (
            "GSE225983",
            "acetate",
            "mPFC",
            "study",
            start,
            "ctx",
            "voom",
            idx,
            x[good],
            arms,
            False,
        )


def choline(files, src, records):
    sym = symbols(files)
    previous = set()
    for acc in (246245, 296095):
        with gzip.open(next(src.glob(f"GSE{acc}*ount*gz")), "rt") as f:
            names = [z.strip('"') for z in next(f).split()]
            meta = align(public(src, acc), names, lambda r: r["description"].split()[-1])
            data = defaultdict(float)
            for ln in f:
                label, *values = ln.split()
                g = sym.get(label.strip('"').split(".")[0])
                if g:
                    data[g] += np.array(values, float)
        overlap = len(previous & set(names))
        previous.update(names)
        arms = [
            [
                i
                for i, m in enumerate(meta)
                if (m["genotype"] == "2N") == normal and m["treatment"] == tr
            ]
            for normal in [True, False]
            for tr in ["ChN", "ChP"]
        ]
        assert sum(map(len, arms)) == len(meta)
        idx, x = normalized(data, "counts", arms)
        for b in sorted(set(m.get("batch", "unknown") for m in meta)):
            groups = (
                arms
                if b == "unknown"
                else [[i for i in ii if meta[i]["batch"] != b] for ii in arms]
            )
            for g in sorted(set(idx) & set(gc.directions("ctx"))):
                a, bb, c, d = [x[idx[g], ii].mean() for ii in groups]
                records["diet_batch"].append(
                    dict(
                        study=f"GSE{acc}",
                        omitted=b,
                        n="/".join(map(str, map(len, groups))),
                        previous_labels_shared=overlap,
                        gene=g,
                        gap=c - a,
                        shift=d - c,
                        drift=bb - a,
                        interaction=d - c - bb + a,
                        gain=abs(c - a) - abs(d - a),
                    )
                )
        yield (
            f"GSE{acc}",
            "choline",
            "BFCN",
            "maternal",
            "ChN",
            "ctx",
            "counts",
            idx,
            x,
            arms,
            False,
        )


def divergent(src, records):
    """No concomitant treated control in the rat stress experiment."""
    lookup = {}
    with gzip.open(src / "Rattus_norvegicus.Rnor_6.0.96.gtf.gz", "rt") as f:
        for ln in f:
            if "\tgene\t" in ln and 'gene_name "' in ln:
                lookup[ln.split('gene_id "')[1].split('"')[0]] = (
                    ln.split('gene_name "')[1].split('"')[0].upper()
                )
    names, data, _ = matrix(src / "GSE109445_All_processed_data.txt.gz", 1, 0, lookup.get)
    samples = align(public(src, 109445), names, lambda r: r["title"])
    for drug, label in [("albiflorin", "Alb"), ("fluoxetine", "Flx")]:
        arms = [
            [i for i, n in enumerate(names) if n.startswith(x)]
            for x in ("Ctrl-Sal", "CUMS-Sal", "CUMS-" + label)
        ]
        assert list(map(len, arms)) == [3, 3, 3]
        three(
            "GSE109445",
            "CUMS",
            drug,
            [dict(batch="not_reported") for m in samples],
            arms,
            data,
            "FPKM",
            records,
            context="hip",
        )


def neuron(src, records):
    for platform, system, cell, ctx in [
        (17021, "SAMP8", "SAMP8 hippocampus", "hip"),
        (18694, "PrimaryNeuron", "rat neurons", "ctx"),
    ]:
        with gzip.open(src / f"GSE101112_{system}_FPKM.txt.gz", "rt") as f:
            rd = csv.reader(f, delimiter="\t")
            names = next(rd)[8:]
            m = align(
                public(src, f"101112-GPL{platform}"),
                [system + "_" + re.sub(r"^DD\d+_", "", name) for name in names],
                lambda a: a["title"],
            )
            table = defaultdict(list)
            for row in rd:
                g = row[7].split("|")[0].upper()
                if g and g != "-":
                    table[g].append(np.array(row[8:], float))
        data = {g: v[0] for g, v in table.items() if len(v) == 1}
        for drug, code in [("J147", "J147"), ("CMS121", "121")]:
            prefix = "old" if ctx == "hip" else "treatment"
            ctl = "old" if ctx == "hip" else "control"
            arms = [
                [i for i, a in enumerate(m) if a["title"].startswith(system + "_" + label + "_rep")]
                for label in (ctl, prefix + code)
            ]
            assert list(map(len, arms)) == ([6] * 2 if ctx == "hip" else [3] * 2)
            idx, x = normalized(data, "FPKM", arms)
            yield (
                "GSE101112",
                drug,
                cell,
                "4mo" if ctx == "hip" else "24h",
                "same_age",
                ctx,
                "FPKM",
                idx,
                x,
                arms,
                False,
            )


def run(files, src, out, cache):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    refs = {"ctx": disease(files, 1), "hip": disease(files, 2), "org": selection(files, src)}
    if not (cache / "ido.npz").exists():
        cache.mkdir(exist_ok=True, parents=True)
        read_ido(src, cache)
    add_ido_baseline(files, src, records)
    divergent(src, records)
    for generator in (
        acetate(src, records),
        neuron(src, records),
        choline(files, src, records),
        ido(src, cache, records),
    ):
        for study, drug, cell, time, control, context, scale, idx, x, arms, paired in generator:
            print(study, drug, cell, control, flush=True)
            key = dict(
                study=study, drug=drug, cell=cell, time=time, control=control, context=context
            )
            records["designs"].append(
                key
                | dict(
                    units="/".join(map(str, map(len, arms))), paired=int(bool(paired)), assay=scale
                )
            )
            for norm, y in [(scale, x), ("center", x - np.median(x, axis=0))]:
                assess(
                    idx,
                    y,
                    arms,
                    context,
                    refs[context],
                    key | dict(norm=norm),
                    records,
                    paired=paired,
                )
    for name, rows in records.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
