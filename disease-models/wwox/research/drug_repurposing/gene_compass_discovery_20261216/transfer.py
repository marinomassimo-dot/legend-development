"""Triangulate the transfer to interferon-related RNA without pooling the disease models."""

import csv
import gzip
import re
import sys
import tarfile
from collections import defaultdict
from pathlib import Path

import numpy as np

from inputs import metadata, aggregate
from nuclei import tdi_rows
from project import (
    write,
    checked,
    gc,
    disease,
    normalized,
    assess,
    summarize_matrix,
    matched,
    compare,
    mc,
)

IFN = "ISG15 IFIT1 IFIT3 OASL2 MX1 IRF7 STAT1 USP18 RSAD2 IFI44".split()
GLIA = "AIF1 CX3CR1 CSF1R P2RY12 TYROBP C1QA".split()
GENES = IFN + GLIA + ["CGAS", "STING1", "CXCL10", "IFNAR1", "IFNAR2", "TBK1", "IKBKE"]
ALIAS = {"MB21D1": "CGAS", "TMEM173": "STING1"}
NA = "NA"


def symbols(files):
    out = {}
    with gzip.open(checked(1, files / "reference_ensembl_r92"), "rt") as f:
        for line in f:
            if line.startswith(">") and (m := re.search(r"gene_symbol:(\S+)", line)):
                out[line[1:].split(".")[0]] = m[1].upper()
                if gene := re.search(r" gene:(ENSMUSG[0-9]+)", line):
                    out[gene[1]] = m[1].upper()
    return out


def map_alias(data):
    for old, new in ALIAS.items():
        if old in data:
            if new in data:
                raise ValueError(f"Resolve both names before comparing {old} {new}")
            data[new] = data.pop(old)
    return data


def wwox(files, src):
    sym = symbols(files)
    defs = [
        ("organoid", 0, "cwt", "cko"),
        ("cortex", 1, "CRTX_S_Ctrl_", "CRTX_S_KO_"),
        ("hippocampus", 2, "S_Ctrl_", "S_KO_"),
        ("nestin", 2, "N_Ctrl_", "N_KO_"),
        ("null", 2, "WT_", "KO_"),
    ]
    for label, k, a, b in defs:
        geo = ["GSE156243", "GSE158682", "GSE158681"][k]
        with gzip.open(checked(k + 2, files / "geo" / geo), "rt") as f:
            rd = csv.reader(f, delimiter="\t")
            off = 3 if k else 1
            header = next(rd)[off:]
            x = defaultdict(float)
            for row in rd:
                g = sym.get(row[0].split(".")[0]) if k else row[0].upper()
                if g:
                    x[g] += np.asarray(row[off:], float)
        if k == 0:
            den = sum(x.values()) / 1e6
            x = {g: v / den for g, v in x.items()}
        yield (
            label,
            "original",
            map_alias(x),
            [[i for i, n in enumerate(header) if n.startswith(z)] for z in [a, b]],
            None,
        )
    with gzip.open(src / "GSE215425_processed_data.csv.gz", "rt") as f:
        rd = csv.reader(f, delimiter="\t")
        header = next(rd)[2:]
        rows = list(rd)
    x = map_alias(aggregate([r[1] for r in rows], [r[2:] for r in rows]))
    den = sum(x.values()) / 1e6
    x = {g: v / den for g, v in x.items()}
    for region in ["HPC", "PFC", "CTX", "CB"]:
        arms = [
            [i for i, name in enumerate(header) if name.startswith(region + "_" + genotype)]
            for genotype in ["WT", "P47T"]
        ]
        sex = [n.rsplit("_", 1)[1][0] for n in header]
        yield "P47T_" + region, "original", x, arms, None
        yield "P47T_" + region, "equal_sex", x, arms, sex
        if region != "CB":
            yield (
                "P47T_" + region,
                "omit_M6_F8",
                x,
                [arms[0], [i for i in arms[1] if not header[i].endswith(("_M6", "_F8"))]],
                None,
            )


def public_baseline(name, check, data, arms, sex, records):
    """Fixed membership under omissions. Sex-standardized only while both strata remain."""
    key = dict(model=name, check=check, ref=len(arms[0]), mut=len(arms[1]))

    def mean(vals, ii):
        if sex is None:
            return vals[ii].mean()
        by_sex = [[i for i in ii if sex[i] == s] for s in ("M", "F")]
        if not all(by_sex):
            return np.nan
        return np.mean([vals[group].mean() for group in by_sex])

    rates, shifts = {}, {}
    for g in GENES:
        if g not in data:
            records["baseline"].append(
                key | dict(gene=g, abundance=NA, low_arm=NA, change=NA, lo=NA, hi=NA)
            )
            continue
        x = data[g]
        y = np.log2(1 + x)

        def delta(drop):
            a, b = [[i for i in arm if i != drop] for arm in arms]
            return mean(y, b) - mean(y, a)

        rates[g] = x[sum(arms, [])].mean()
        vals = np.asarray([delta(i) for i in [None] + sum(arms, [])])
        shifts[g] = vals
        records["baseline"].append(
            key
            | dict(
                gene=g,
                abundance=rates[g],
                low_arm=min(mean(x, arm) for arm in arms),
                change=vals[0],
                lo=np.nanmin(vals[1:]),
                hi=np.nanmax(vals[1:]),
            )
        )
    for floor in [1, 0.1]:
        take = lambda genes: [shifts[g] for g in genes if rates.get(g, 0) >= floor]
        isi, glia = take(IFN), take(GLIA)
        summary = dict(ifn=NA, lo=NA, hi=NA, glia=NA, minus_glia=NA, valid_omissions=0, support=0)
        if isi:
            s = np.median(isi, axis=0)
            valid = int(np.isfinite(s[1:]).sum())
            summary.update(
                ifn=s[0],
                lo=np.nanmin(s[1:]),
                hi=np.nanmax(s[1:]),
                valid_omissions=valid,
                support=int(
                    len(isi) >= 5 and s[0] >= 0.25 and valid == len(s) - 1 and min(s[1:]) > 0
                ),
            )
        if glia:
            m = np.median(glia, axis=0)
            summary.update(glia=m[0], minus_glia=s[0] - m[0] if isi else NA)
        records["baseline_summary"].append(
            key | dict(floor=floor, n_ifn=len(isi), n_glia=len(glia)) | summary
        )


def hdac(files, src):
    r = metadata(src / "GSE211774_series_matrix.txt.gz")
    index = {m["geo_accession"]: i for i, m in enumerate(r)}
    sym = symbols(files)
    counts = defaultdict(lambda: np.zeros(len(r)))
    seen = set()
    with tarfile.open(src / "GSE211774_RAW.tar") as arch:
        for entry in arch:
            if not entry.name.endswith(".gz"):
                continue
            idx = index[entry.name.split("_")[0]]
            assert idx not in seen and entry.name in r[idx]["supplementary_file_1"]
            seen.add(idx)
            with gzip.open(arch.extractfile(entry), "rt") as f:
                next(f)
                assert next(f).startswith("Geneid")
                for line in f:
                    label = line.split("\t", 1)[0].split(".")[0]
                    if label in sym:
                        counts[sym[label]][idx] += int(line.rsplit("\t", 1)[1])
    arms = [
        [i for i, m in enumerate(r) if m["title"].startswith(f"mouse-{drug}-{gt}-")]
        for gt in ["WT", "Hdac2KO"]
        for drug in ["Veh", "E6R"]
    ]
    assert len(seen) == sum(map(len, arms)) == len(r) and min(map(len, arms)) >= 5
    return r, arms, dict(counts)


def tdi(src, cache):
    meta = tdi_rows(src)
    arms = [
        [i for i, r in enumerate(meta) if r["group"] == arm] for arm in ["W0", "W1", "M0", "M1"]
    ]
    assert list(map(len, arms)) == [4] * 4
    with (cache / "pseudobulk.tsv").open() as f:
        qc = list(csv.DictReader(f, delimiter="\t"))
    assert len(qc) == 16 * 13
    cols = defaultdict(list)
    for m in meta:
        with np.load(cache / (m["geo_accession"] + ".npz"), allow_pickle=False) as z:
            names = z["symbols"].tolist()
            for group in z.files:
                if group == "symbols":
                    continue
                cols[group].append(z[group])
            if len(cols["all"]) == 1:
                labels = names
            assert names == labels
    for group, values in cols.items():
        minimum = min(int(r["assigned"]) for r in qc if r["subset"] == group)
        if minimum < 30:
            print("sparse class", group, minimum, flush=True)
            continue
        yield group, meta, arms, map_alias(aggregate(labels, np.stack(values, axis=1)))


def tdi_check(group, arms, counts, records, wwox_ifn):
    # Both baseline arms must supply a meaningful control universe.
    den = sum(counts.values()) / 1e6
    for floor in (1, 0.1):
        active = {
            g: x / den
            for g, x in counts.items()
            if min((x[ii] / den[ii]).mean() for ii in arms[::2]) >= floor
        }
        idx = {g: i for i, g in enumerate(active)}
        mat = np.log2(1 + np.stack(list(active.values())))
        y = summarize_matrix([mat[:, ii] for ii in arms])
        meta = dict(subset=group, floor=floor)
        select = {g: mc.Baseline(mat[i, arms[0]].mean(), y["gap"][i, 0]) for g, i in idx.items()}

        def score(g):
            return compare(1, *(mat[idx[g], ii].mean() for ii in arms))

        exclude = set(GENES) | set(gc.directions("hip"))
        controls = {
            g: score(g)
            for g, i in idx.items()
            if g not in exclude and y["gap"][i, 0] >= 0.25 - 1e-12
        }
        for g in GENES:
            seq = score(g) if g in idx else {}
            m, extra = (
                matched(idx[g], g, 1, seq, select, controls, y, idx, True)
                if g in idx
                else (mc.empty("low_or_missing"), {})
            )
            records["tdi_genes"].append(
                meta
                | dict(gene=g, wwox_hip=wwox_ifn.get(g, NA))
                | {
                    k: seq.get(k, NA)
                    for k in (
                        "baseline",
                        "drug_shift",
                        "reference_shift",
                        "interaction",
                        "distance_gain",
                    )
                }
                | {
                    k: m[k]
                    for k in (
                        "match_status",
                        "bounded_n",
                        "bounded_joint_ge",
                        "bounded_gain_median",
                        "bounded_oriented_median",
                        "nearest_n",
                        "nearest_joint_ge",
                    )
                }
                | {k: extra.get(k, NA) for k in ("min_gap", "min_gain", "omit_min", "min_excess")}
            )
        keep = [idx[g] for g in IFN if g in idx]
        glia = [idx[g] for g in GLIA if g in idx]
        diag = dict(
            baseline=NA,
            drug_shift=NA,
            wt_drift=NA,
            interaction=NA,
            gain=NA,
            min_gap=NA,
            max_shift=NA,
            max_interaction=NA,
            min_gain=NA,
            glia_gap=NA,
            glia_shift=NA,
            genes="-",
            pattern=0,
        )
        if keep:
            b, s, w, i, gain = [
                np.median(y[name][keep], axis=0)
                for name in ("gap", "shift", "drift", "interaction", "gain")
            ]
            diag.update(
                baseline=b[0],
                drug_shift=s[0],
                wt_drift=w[0],
                interaction=i[0],
                gain=gain[0],
                min_gap=min(b[1:]),
                max_shift=max(s[1:]),
                max_interaction=max(i[1:]),
                min_gain=min(gain[1:]),
                genes=" ".join(g for g in IFN if g in idx),
                pattern=int(
                    len(keep) >= 5
                    and b[0] >= 0.25
                    and min(b) > 0
                    and s[0] <= -0.15
                    and max(s) < 0
                    and max(i) < 0
                    and min(gain) > 0
                ),
            )
        if glia:
            diag.update(
                glia_gap=np.median(y["gap"][glia, 0]), glia_shift=np.median(y["shift"][glia, 0])
            )
        records["tdi_summary"].append(meta | dict(n=len(keep), ng=len(glia)) | diag)


def run(files, src, out, stage):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    if stage == "baselines":
        for args in wwox(files, src):
            public_baseline(*args, records)
        meta, arms, data = hdac(files, src)
        key = dict(
            study="GSE211774",
            drug="E6R",
            cell="frontal",
            time="10d",
            control="vehicle",
            context="ctx",
        )
        idx, x = normalized(data, "counts", arms)
        disease_ctx = disease(files, 1)
        for norm, y in [("counts", x), ("center", x - np.median(x, axis=0))]:
            assess(idx, y, arms, "ctx", disease_ctx, key | dict(norm=norm), records)
        print("E6R", list(map(len, arms)), flush=True)
    elif stage == "tdi":
        with (out / "baseline.tsv").open() as f:
            wwox_ifn = {
                r["gene"]: r["change"]
                for r in csv.DictReader(f, delimiter="\t")
                if r["model"] == "hippocampus"
            }
        for group, meta, arms, counts in tdi(src, src / "pb"):
            tdi_check(group, arms, counts, records, wwox_ifn)
            print(group, flush=True)
            if group == "all":
                selection = disease(files, 2)
                idx, x = normalized(counts, "counts", arms)
                for norm, y in [("counts", x), ("center", x - np.median(x, axis=0))]:
                    assess(
                        idx,
                        y,
                        arms,
                        "hip",
                        selection,
                        dict(
                            study="GSE334405",
                            drug="TDI",
                            cell="hippocampus",
                            time="juvenile",
                            control="Ctrl",
                            context="hip",
                            norm=norm,
                        ),
                        records,
                    )
        for name in ("checks", "genes", "routes"):
            records["tdi_" + name + "_compass"] = records.pop(name)
    else:
        raise ValueError("Choose baselines or tdi")
    for name, rows in records.items():
        write(out, name, rows)


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:4]), sys.argv[4])
