"""Alternative genetic models. Preserve missing arms, separate induction and baseline."""

import csv
import gzip
import re
import sys
import tarfile
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

import numpy as np

from stages import public, align, matrix
from transfer import symbols, wwox
from project import normalized, assess, disease, gc, mc, write
from extension import four


def nutlin(src, sym, records):
    """Match processed counts to the first STAR column, not to the GEO order."""
    with gzip.open(src / "GSE198403_read_count.csv.gz", "rt") as f:
        rows = csv.reader(f)
        names = next(rows)[1:]
        data = {row[0]: np.array(row[1:], int) for row in rows}
    assert len(data) == 31412 and len(names) == 12
    ref = np.stack(list(data.values()))
    meta = {m["geo_accession"]: m for m in public(src, 198403)}
    found = {}
    with tarfile.open(src / "GSE198403_RAW.tar") as arch:
        for entry in arch:
            gsm = entry.name.split("_")[0]
            m = meta[gsm]
            with gzip.open(arch.extractfile(entry), "rt") as f:
                raw = {row[0]: int(row[1]) for row in map(str.split, f) if row[0] in data}
            vec = np.array([raw[g] for g in data])
            own = np.flatnonzero((ref == vec[:, None]).all(0))
            assert len(own) == 1 and names[own[0]] not in found
            col = names[own[0]]
            found[col] = m
            records["mapping"].append(
                dict(
                    study="GSE198403",
                    geo=gsm,
                    title=m["title"],
                    processed=col,
                    identical=len(vec),
                    annotation_disagrees=int(
                        m["title"].split("_")[1]
                        != ("WT" if col.startswith("W") else "KO")
                        + ("-Nut3" if col[1] == "N" else "-Veh")
                    ),
                )
            )
    samples = [found[n] for n in names]
    x = defaultdict(float)
    for label, values in data.items():
        gene = sym.get(label)
        if gene:
            x[gene] += values
    assert not any(r["annotation_disagrees"] for r in records["mapping"])
    arms = [
        [i for i, m in enumerate(samples) if m["source_name_ch1"] == a]
        for a in ("WT-Veh", "WT-Nut3", "KO-Veh", "KO-Nut3")
    ]
    assert list(map(len, arms)) == [3] * 4
    yield "GSE198403", "Nutlin-3", "Fmr1_hippocampus", "hip", dict(x), arms, samples


def organoids(src):
    n = "GSE160146"
    names, data, _ = matrix(
        src / (n + "_RTT_drug_screening_rawCountsWithAnnotations.txt.gz"), 4, 0, str
    )
    m = align(public(src, 160146), names, lambda r: r["description"])
    for drug in ("Nefiracetam", "PHA 543613"):
        arms = [
            [i for i, r in enumerate(m) if r["agent"] == label] for label in ("untreated", drug)
        ]
        assert list(map(len, arms)) == [4, 4]
        yield n, drug, "MECP2_lines", "org", data, arms, m


def synaptic(files, src, sym, records):
    meta = public(src, 278037)
    with gzip.open(src / "GSE278037_Synaptic_genes_counts.txt.gz", "rt") as f:
        names = next(f).split()
        samples = align(meta, names, lambda m: m["title"])
        data = defaultdict(float)
        for line in f:
            gene, *cols = line.split()
            g = sym.get(gene.split(".")[0])
            if g:
                data[g] += np.array(cols, float)
    arms = [
        [i for i, m in enumerate(samples) if m["treatment"] == group]
        for group in ("Vehicle", "AM6545")
    ]
    assert list(map(len, arms)) == [5, 4]
    _, _, _, _, rim, ra = next(four(files, src))
    common = sorted(set(rim) & set(data))
    x = np.stack([rim[g] for g in common])[:, ra[2]]
    y = np.stack([data[g] for g in common])[:, arms[0]]
    r = np.corrcoef(np.log2(1 + x).T, np.log2(1 + y).T)[:5, 5:]
    for i, ai in enumerate(ra[2]):
        for j, aj in enumerate(arms[0]):
            records["shared"].append(
                dict(
                    rimonabant_col=ai + 1,
                    am6545_col=names[aj],
                    shared=len(common),
                    identical=int(np.sum(y[:, j] == x[:, i])),
                    r_log=r[i, j],
                )
            )
    yield "GSE278037", "AM6545", "Fmr1_only", "hip", dict(data), arms, samples


def paired_assay(idx, x, m, arms, drug, records):
    lines = sorted({m[i]["genotype"] for i in sum(arms, [])})
    assert len(lines) == 2
    ids = [[[i for i in arm if m[i]["genotype"] == line] for line in lines] for arm in arms]
    assert all(len(group) == 2 for group in sum(ids, []))
    pooled = np.stack([x[:, group].mean(1) for group in sum(ids, [])], axis=1)
    delta = pooled[:, 2:] - pooled[:, :2]
    for g in sorted(set(idx) & set(gc.directions("org"))):
        a, b = delta[idx[g]]
        records["lines"].append(dict(drug=drug, gene=g, line1=a, line2=b, same_sign=int(a * b > 0)))
    return pooled, [[0, 1], [2, 3]]


def jq(src, records):
    """Single measurement per arm. No gene-wise statistical inference."""
    path = src / "GSE117511_RPKM_table_JQ1KCl.xlsx"
    with zipfile.ZipFile(path) as book:
        strings = [
            "".join(el.itertext()) for el in ET.fromstring(book.read("xl/sharedStrings.xml"))
        ]
        groups = defaultdict(list)
        with book.open("xl/worksheets/sheet1.xml") as raw:
            buf = b""
            while chunk := raw.read(1024 * 1024):
                *rows, buf = (buf + chunk).split(b"</row>")
                for row in rows:
                    cells = dict(re.findall(rb'<c r="([A-Z]+)\d+"[^>]*><v>([^<>]+)</v>', row))
                    cols = [bytes([i]) for i in range(68, 76)]
                    if b'<row r="1"' in row:
                        names = [strings[int(cells[c])].replace(" ", "") for c in cols]
                        assert names == [
                            g + "KCl" + k + "JQ1" + d
                            for g in ["WT", "R133C"]
                            for d in ["-", "+"]
                            for k in ["-", "+"]
                        ]
                    elif b"B" in cells and set(cols) <= set(cells):
                        gene = strings[int(cells[b"B"])].upper()
                        groups[gene].append(np.array([float(cells[c]) for c in cols]))
    samples = align(
        public(src, 117511)[-8:], names, lambda m: m["title"].split(" ", 1)[1].replace(" ", "")
    )
    assert len(samples) == 8
    for g in sorted(set(groups) & set(gc.directions("org"))):
        a = np.array(groups[g])
        for method, row in [
            ("median", np.median(a, axis=0)),
            ("highest_mean", a[a.mean(1).argmax()]),
        ]:
            wt, wte, wtj, wtje, m, me, mj, mje = np.log2(1 + row)
            ref, ref_drug, mut, mut_drug = wte - wt, wtje - wtj, me - m, mje - mj
            records["induction"].append(
                dict(
                    gene=g,
                    transcripts=len(a),
                    summary=method,
                    min_rest=min(row[0], row[4]),
                    rest_gap=m - wt,
                    mut_rest_shift=mj - m,
                    WT_rest_shift=wtj - wt,
                    WT_delta=ref,
                    WT_JQ1_delta=ref_drug,
                    mut_delta=mut,
                    mut_JQ1_delta=mut_drug,
                    gain_to_WT_delta=abs(mut - ref) - abs(mut_drug - ref),
                    WT_induction_drift=ref_drug - ref,
                    gain_to_WT_evoked=abs(me - wte) - abs(mje - wte),
                )
            )


def run(files, src, out):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    sym = symbols(files)
    jq(src, records)
    org = next(wwox(files, src))
    org_ref = {}
    for g, v in org[2].items():
        a, b = [v[ii] for ii in org[3]]
        if min(a.mean(), b.mean()) >= 1:
            org_ref[g] = mc.Baseline.from_means(np.log2(1 + a).mean(), np.log2(1 + b).mean())
    refs = {"org": org_ref, "hip": disease(files, 2)}
    for gen in (nutlin(src, sym, records), organoids(src), synaptic(files, src, sym, records)):
        for study, drug, label, context, data, arms, samples in gen:
            key = dict(
                study=study,
                drug=drug,
                cell=label,
                time=dict(GSE198403="6mo", GSE160146="2mo", GSE278037="subchronic")[study],
                control="untreated" if context == "org" else "vehicle",
                context=context,
            )
            idx, x = normalized(data, "counts", arms)
            for role, indices in zip(
                ["WT0", "WT1", "M0", "M1"] if len(arms) == 4 else ["M0", "M1"], arms
            ):
                records["units"].append(
                    key
                    | dict(
                        arm=role,
                        n_libraries=len(indices),
                        geo=" ".join(samples[i]["geo_accession"] for i in indices),
                    )
                )
            if context == "org":
                x, arms = paired_assay(idx, x, samples, arms, drug, records)
            for norm, y in [("counts", x), ("center", x - np.median(x, axis=0))]:
                assess(
                    idx,
                    y,
                    arms,
                    context,
                    refs[context],
                    key | dict(norm=norm),
                    records,
                    paired=context == "org",
                )
    for name, rows in records.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:]))
