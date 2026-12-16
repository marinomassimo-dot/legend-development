"""New compounds and repeat comparisons in lineage, inflammatory and neuronal contexts."""

import csv
import gzip
import sys
import tarfile
from collections import defaultdict
from pathlib import Path

import numpy as np

from stages import public, align, matrix
from transfer import symbols, wwox
from project import normalized, assess, disease, mc, write
from extension import three
from glia import axes


def fasudil(files, src, records):
    sym = symbols(files)
    names, data, _ = matrix(src / "GSE329788_gene_counts.txt.gz", 1, 0, sym.get)
    info = public(src, 329788)
    lookup = {
        a["title"]
        .replace("-Mus musculus-", "-")
        .replace("PLP-23Q", "23Q")
        .replace("Veh-PLP150Q", "Veh")
        .replace("Fas-PLP 150Q", "Fas"): a
        for a in info
    }
    rows = [lookup[k] for k in names]
    arms = [
        [i for i, n in enumerate(names) if n.startswith(group)] for group in ("23Q", "Veh", "Fas")
    ]
    assert list(map(len, arms)) == [4] * 3
    assert all(r["batch"] == n.split("-")[-1] for n, r in zip(names, rows))
    den = sum(data.values()) / 1e6
    cpm = {g: a / den for g, a in data.items()}
    for level in ("CPM", "center"):
        values = cpm
        if level == "center":
            y = np.stack(list(cpm.values()))
            eligible = (y[:, arms[0]].mean(1) >= 1) & (y[:, arms[1]].mean(1) >= 1)
            offset = np.median(np.log2(1 + y[eligible]), axis=0)
            values = {
                g: (1 + v) * 2 ** (offset.max() - offset) - 1
                for g, v in cpm.items()
                if min(v[arms[0]].mean(), v[arms[1]].mean()) >= 1
            }
        three("GSE329788", "PLP-150Q", "fasudil", rows, arms, values, level, records, block=True)
    for i, scope in [(0, "baseline"), (1, "reference")]:
        selected = arms[i : i + 2]
        idx, x = normalized(
            data, "counts", [selected[0], [], selected[1], []] if i == 0 else selected
        )
        axes(
            "fasudil_" + ("baseline" if i == 0 else "mutant_shift"),
            idx,
            x,
            selected,
            scope,
            records,
            blocks=[m["batch"] for m in rows],
        )


def galinex(src):
    lookup = {}
    with gzip.open(src / "Rattus_norvegicus.mRatBN7.2.112.gtf.gz", "rt") as f:
        for ln in f:
            if "\tgene\t" in ln and 'gene_name "' in ln:
                lookup[ln.split('gene_id "')[1].split('"')[0]] = (
                    ln.split('gene_name "')[1].split('"')[0].upper()
                )
    samples = public(src, 331058)
    index = {r["geo_accession"]: i for i, r in enumerate(samples)}
    counts = defaultdict(lambda: np.zeros(len(samples)))
    seen = set()
    with tarfile.open(src / "GSE331058_RAW.tar") as arch:
        for entry in arch:
            i = index[entry.name.split("_")[0]]
            assert i not in seen and entry.name in samples[i]["supplementary_file_1"]
            seen.add(i)
            with gzip.open(arch.extractfile(entry), "rt") as f:
                next(f)
                assert next(f).startswith("Geneid")
                for line in f:
                    label = line.split("\t", 1)[0].split(".")[0]
                    if label in lookup:
                        counts[lookup[label]][i] += int(line.rsplit("\t", 1)[1])
    arms = [
        [i for i, m in enumerate(samples) if m["treatment"] == k]
        for k in ("none", "Galinex", "Cytokines", "Cytokines + Galinex")
    ]
    assert len(seen) == 12 and list(map(len, arms)) == [3] * 4
    yield (
        "GSE331058",
        "galinex",
        "rat OPC",
        "24h",
        "DMSO",
        "ctx",
        "counts",
        dict(counts),
        samples,
        arms,
    )


def exposures(src):
    yield from galinex(src)
    counts = defaultdict(float)
    with gzip.open(src / "GSE172497_all_compare.txt.gz", "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        header = next(rd)
        assert header[18] == "gene_name"
        names = header[1:7]
        for r in rd:
            if r[18] not in ("", "-", "--"):
                counts[r[18].upper()] += np.array(r[1:7], float)
    samples = align(
        public(src, 172497),
        names,
        lambda r: (
            r["title"].replace("OPCs-", "").replace("ZJU-37", "ZJU37").replace("-rep", "_")
            + "_count"
        ),
    )
    assert all(n.startswith("DMSO") for n in names[:3])
    yield (
        "GSE172497",
        "ZJU-37",
        "rat OPC",
        "36h",
        "DMSO",
        "ctx",
        "counts",
        dict(counts),
        samples,
        [[0, 1, 2], [3, 4, 5]],
    )
    tpm = defaultdict(float)
    with gzip.open(src / "GSE308370_TV0260_gene_expression.txt.gz", "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        header = next(rd)
        assert header[24] == "Gene Name" and all(v.endswith(".TPM") for v in header[1:10])
        names = [z[:-4] for z in header[1:10]]
        for r in rd:
            if r[24] not in ("", "-", "--"):
                tpm[r[24].upper()] += np.array(r[1:10], float)
    samples = align(public(src, 308370), names, lambda r: r["description"])
    for drug in ("TR065", "TR033"):
        arms = [[i for i, m in enumerate(samples) if m["treatment"] == k] for k in ("DMSO", drug)]
        assert list(map(len, arms)) == [3] * 2
        yield (
            "GSE308370",
            drug,
            "human neural",
            "not_assigned",
            "DMSO",
            "org",
            "TPM",
            dict(tpm),
            samples,
            arms,
        )


def run(files, src, out):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    fasudil(files, src, records)
    org = next(wwox(files, src))
    refs = {"ctx": disease(files, 1), "org": {}}
    for g, v in org[2].items():
        a, b = [v[ii] for ii in org[3]]
        if min(a.mean(), b.mean()) >= 1:
            refs["org"][g] = mc.Baseline.from_means(np.log2(1 + a).mean(), np.log2(1 + b).mean())
    for study, drug, cell, time, control, context, scale, data, samples, arms in exposures(src):
        key = dict(study=study, drug=drug, cell=cell, time=time, control=control, context=context)
        idx, x = normalized(data, scale, arms)
        for role, indices in zip(
            ["V", "D", "CTK", "CTK_D"] if len(arms) == 4 else ["V", "D"], arms
        ):
            records["units"].append(
                key
                | dict(
                    arm=role,
                    n=len(indices),
                    geo=" ".join(samples[i]["geo_accession"] for i in indices),
                )
            )
        for norm, y in [(scale, x), ("center", x - np.median(x, axis=0))]:
            assess(idx, y, arms, context, refs[context], key | dict(norm=norm), records)
        axes(drug, idx, x, arms, "four" if len(arms) == 4 else "reference", records)
    for name, rows in records.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
