"""ReNcell VM, 24 hours. Screen at the well level, never infer replication across people."""

import csv
import gzip
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

import numpy as np

from stages import public
from project import assess, write, mc
from transfer import wwox


def names(src):
    lookup = {}
    with gzip.open(src / "Homo_sapiens.GRCh38.112.gtf.gz", "rt") as f:
        for ln in f:
            if "\tgene\t" in ln and 'gene_name "' in ln:
                lookup[ln.split('gene_id "')[1].split('"')[0]] = (
                    ln.split('gene_name "')[1].split('"')[0].upper()
                )
    return lookup


def read(src, folder):
    folder.mkdir(exist_ok=True, parents=True)
    symbols = names(src)
    m = public(src, 164788)
    lookup = {a["title"].split()[0]: a for a in m}
    assert len(lookup) == len(m) == 764
    for mode in ("deduplicated", "normalized"):
        table = {}
        ids = {}
        total = Counter()
        by_well = Counter()
        with gzip.open(src / f"GSE164788_{mode}_counts.csv.gz", "rt") as f:
            raw = mode == "deduplicated"
            rd = csv.reader(f, delimiter="\t" if raw else ",")
            print(next(rd), flush=True)
            for a, b, v in rd:
                sample, g = (a, symbols.get(b.split(".")[0])) if raw else (b, a.upper())
                j = ids.setdefault(sample, len(ids))
                count = float(v)
                total[sample] += count
                by_well[sample] += 1
                if not g or g in ("NA", "-") or "," in g or ";" in g:
                    continue
                if g not in table:
                    table[g] = np.zeros(len(m) + 10)
                table[g][j] += count
        unmatched = sorted(set(ids) ^ set(lookup))
        print(
            mode,
            len(ids),
            len(table),
            len(unmatched),
            unmatched[:5],
            min(total.values()),
            min(by_well.values()),
            max(by_well.values()),
            flush=True,
        )
        assert (len(ids), len(unmatched)) == ((772, 8) if raw else (681, 85))
        np.savez(
            folder / (mode + ".npz"),
            genes=np.array(list(table)),
            values=np.stack(list(table.values()))[:, : len(ids)],
            ids=np.array(list(ids)),
            total=np.array(list(total.values())),
        )


def all_sources(src, folder):
    meta = {a["title"].split()[0]: a for a in public(src, 164788)}
    raw, normalized = [np.load(folder / (mode + ".npz")) for mode in ("deduplicated", "normalized")]
    columns = [{name: i for i, name in enumerate(v["ids"])} for v in (raw, normalized)]
    depth = dict(zip(raw["ids"], raw["total"]))
    samples = sorted(set(meta) & set(columns[0]) & set(columns[1]))
    samples = [s for s in samples if depth[s] >= 30000]
    print("shared eligible", len(samples), "of", len(meta), flush=True)
    matrices = []
    for mode, v, col in zip(["CPM", "normalized"], (raw, normalized), columns):
        ii = [col[s] for s in samples]
        data = v["values"][:, ii]
        if mode == "CPM":
            data *= 1e6 / v["total"][ii]
        assert np.isfinite(data).all() and (data >= 0).all()
        matrices.append((mode, v["genes"].tolist(), data))
    return meta, samples, depth, matrices


def selection(files, src):
    org = next(wwox(files, src))
    refs = {}
    for g, v in org[2].items():
        a, b = [v[ii] for ii in org[3]]
        if min(a.mean(), b.mean()) >= 1:
            refs[g] = mc.Baseline.from_means(np.log2(1 + a).mean(), np.log2(1 + b).mean())
    return refs


def design(meta, samples, depth):
    all_indices = {s: i for i, s in enumerate(samples)}
    groups = defaultdict(list)
    for name, m in meta.items():
        p = name.split("_")[0]
        if "drug_treatment" not in m:
            continue
        d = m["drug_treatment"]
        u = m.get("drug_concentration_um", "-")
        groups[p, d, u].append(name)
    for (p, d, u), all_names in sorted(groups.items()):
        if d == "dmso":
            continue
        indices = lambda group: [all_indices[s] for s in group if s in all_indices]
        keep = indices(all_names)
        dmso = indices(groups[p, "dmso", "-"])
        status = "assess" if min(len(keep), len(dmso)) >= 2 else "insufficient"
        defs = dict(
            plate=p,
            drug=d,
            nominal_uM=u,
            assigned=len(all_names),
            retained=len(keep),
            vehicles=len(dmso),
            well_ids=" ".join(samples[i] for i in keep) or "-",
            vehicle_ids=" ".join(samples[i] for i in dmso),
            status=status,
        )
        if keep:
            border = lambda name: name[5] in "AP" or name[6:] in ("01", "24")
            defs.update(
                relative_depth=median(depth[samples[i]] for i in keep)
                / median(depth[samples[i]] for i in dmso),
                edge_fraction=np.mean([border(samples[i]) for i in keep]),
                vehicle_edge=np.mean([border(samples[i]) for i in dmso]),
            )
        else:
            defs.update(relative_depth="NA", edge_fraction="NA", vehicle_edge="NA")
        yield defs, [dmso, keep]


def run(files, src, out, folder, mode):
    out.mkdir(exist_ok=True, parents=True)
    records = defaultdict(list)
    if mode == "prepare":
        read(src, folder)
        return
    meta, samples, depth, matrices = all_sources(src, folder)
    for label in sorted(set(meta) | set(depth)):
        drug = meta.get(label, {}).get("drug_treatment", "-")
        status = (
            "metadata_absent"
            if label not in meta
            else "below_floor"
            if depth.get(label, 0) < 30000
            else "counts_missing"
            if label not in samples
            else "external_challenge"
            if drug == "-"
            else "vehicle"
            if drug == "dmso"
            else "exposure"
        )
        records["wells"].append(
            dict(well=label, drug=drug, depth=depth.get(label, "NA"), status=status)
        )
    groups = list(design(meta, samples, depth))
    records["groups"] = [row for row, arms in groups]
    if mode == "audit":
        for name, rows in records.items():
            write(out, name, rows)
        return
    refs = selection(files, src)
    for method, genes, values in matrices:
        if method != mode and not (mode == "center" and method == "normalized"):
            continue
        for plate in ("dge1", "dge2"):
            which = [
                (row, arms)
                for row, arms in groups
                if row["plate"] == plate and row["status"] == "assess"
            ]
            vehicle = which[0][1][0]
            good = values[:, vehicle].mean(1) >= 1
            idx = {g: i for i, g in enumerate(np.array(genes)[good].tolist())}
            x = np.log2(1 + values[good])
            if mode == "center":
                x -= np.median(x, axis=0)
            for i, (r, arms) in enumerate(which):
                assert arms[0] == vehicle
                if i % 20 == 0:
                    print(mode, plate, i, len(which), flush=True)
                key = dict(
                    study="GSE164788",
                    drug=r["drug"],
                    cell="ReNcell_VM",
                    time="24h",
                    control=plate,
                    context="org",
                    norm=mode,
                    nominal_uM=r["nominal_uM"],
                )
                assess(idx, x, arms, "org", refs, key, records)
    for name in ["routes", "genes", "checks"]:
        assert records[name]
        write(out, mode + "_" + name, records[name])


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:5]), sys.argv[5])
