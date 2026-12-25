"""Reanalyse public WWOX datasets using two adjacent LEGEND readers.

Run from the root of LEGEND with the files in the two published input lists.
Output is aggregate only. No input downloads or writes to the original studies.
"""
import argparse
import csv
import gzip
import hashlib
import itertools
import importlib.util
from pathlib import Path
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent
PANEL = """AIFM2 ALDH7A1 PRKAA1 PRKAA2 CYB5R3 NQO1 GPD2 DHODH GPX4 SIRT3 IDH2 NADK2
SLC25A51 SOD2 RFK FLAD1 MPC1 IDH1 ME1 PGD NADK MDH1 GPD1 GSR TXNRD1 GSS GCLC GCLM SLC7A11
NMT1 NMT2 CYB5R1 POR PECAM1 CLDN5 KDR""".split()
MITO = "CS MDH2 SDHA TOMM20 VDAC1".split()


def reader(path, name):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.GENES = PANEL + MITO
    return m


def records(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def regional(m, tmp):
    for row in records(m.HERE / "inputs.tsv"):
        if row["file"].startswith("GSE215425"):
            with (m.P / row["file"]).open("rb") as f:
                if hashlib.file_digest(f, "sha256").hexdigest() != row["sha256"]:
                    raise ValueError("Check GSE215425 input")
    m.HERE = tmp
    m.p47t()


def termini(paths, base):
    """Match the first 23 amino acids of Q9DCN2-1 in cDNA, independent of start choice."""
    cdna = {}
    with gzip.open(next(p for p in paths if p.name.endswith(".fa.gz")), "rt") as stream:
        active = None
        for line in stream:
            if line.startswith(">"):
                active = line[1:].split()[0] if "gene_symbol:Cyb5r3 " in line else None
                if active:
                    cdna[active] = ""
            elif active:
                cdna[active] += line.strip()
    table = dict(zip(itertools.product("TCAG", repeat=3),
                     "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"))
    motif = "MGAQLSTLSHVVLSPVWFIYSLF"
    matches = []
    for key, x in cdna.items():
        aa = ["".join(table[tuple(x[i:i+3])] for i in range(f, len(x)-2, 3)) for f in range(3)]
        if any(motif in peptide for peptide in aa):
            matches.append(key)
    assert len(cdna) == 3 and matches == ["ENSMUST00000018186.15"]
    rows = []
    for study, c, m in [("GSE158681", "S_Ctrl_", "S_KO_"),
                        ("GSE158681-nestin", "N_Ctrl_", "N_KO_"),
                        ("GSE158681-null", "WT_", "KO_"),
                        ("GSE158682", "CRTX_S_Ctrl_", "CRTX_S_KO_")]:
        with gzip.open(next(p for p in paths if p.name.startswith(study.split("-")[0])), "rt") as f:
            src = csv.reader(f, delimiter="\t")
            names = next(src)[3:]
            selected = [i for i, n in enumerate(names) if n.startswith((c, m))]
            ctrl = np.array([names[i].startswith(c) for i in selected])
            t = {r[0]: np.array([float(r[i+3]) for i in selected]) for r in src if r[0] in cdna}
            assert set(t) == set(cdna)
        total = sum(t.values())
        diff = total[~ctrl].mean() - total[ctrl].mean()
        for k, v in sorted(t.items()):
            rows.append([study, k, int(k in matches), v[ctrl].mean(), v[~ctrl].mean(),
                         v[ctrl].mean()/total[ctrl].mean(), v[~ctrl].mean()/total[~ctrl].mean(),
                         (v[~ctrl].mean()-v[ctrl].mean())/diff, *base.ratios(v, ctrl, ~ctrl)])
    base.write("termini.tsv", "series transcript matches_prefix mean_ctrl mean_loss fraction_ctrl "
               "fraction_loss share_of_difference geometric omit_min omit_max", rows)


def vascular(paths, base):
    """Descriptive diagnostic only. No independence or genotype inference across nuclei."""
    vascular_markers = "PECAM1 CLDN5 KDR ESAM FLT1 SLCO1C1 VWF TEK".split()
    panel = "CYB5R1 CYB5R3 ALDH7A1 AIFM2 SIRT3".split()
    neuronal = [p.split() for p in base.CLASSES.values()]
    wanted = list(dict.fromkeys(vascular_markers + panel + sum(neuronal, [])))
    rows = []
    for arm in ["ctrl", "ko"]:
        def source(tag):
            return gzip.open(next(p for p in paths if f"_{arm}_filtered_{tag}" in p.name), "rt")
        with source("features") as s:
            names = [x.split("\t")[1].upper() for x in s]
        with source("matrix") as s:
            ng, n, nz = map(int, next(t for t in s if not t.startswith("%")).split())
            i, j, y = np.fromstring(s.read(), dtype=np.int32, sep=" ").reshape(-1, 3).T
        assert ng == len(names) and nz == len(y) and all(names.count(g) == 1 for g in wanted)
        depth = np.bincount(j-1, weights=y, minlength=n)
        lookup = np.full(ng, -1)
        lookup[[names.index(g) for g in wanted]] = np.arange(len(wanted))
        k = lookup[i-1]
        z = k >= 0
        counts = np.zeros((n, len(wanted)))
        np.add.at(counts, (j[z]-1, k[z]), y[z])
        def hits(genes):
            return (counts[:, [wanted.index(g) for g in genes]] > 0).sum(1)
        mixed = np.any([hits(group) >= 2 for group in neuronal], axis=0)
        for k_min in [2, 3]:
            candidate = (hits(vascular_markers) >= k_min) & ~mixed
            for key, sel in [("enriched", candidate), ("rest", ~candidate)]:
                idx = (depth >= 500) & sel
                for gene in panel:
                    x = counts[idx, wanted.index(gene)]
                    rows.append([arm, k_min, key, gene, int(idx.sum()), int(depth[idx].sum()),
                                 int((x > 0).sum()), int(x.sum())])
    base.write("vascular.tsv", "arm minimum group gene nuclei total_umi detected_nuclei gene_umi", rows)


def main():
    argparse.ArgumentParser(description=__doc__).parse_args()
    base = reader("redox_lipid_recovery_20261225/replay.py", "deletions")
    other = reader("redox_transfer_20261225/transfer.py", "regions")
    paths = base.check_inputs()
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        base.HERE = tmp
        base.bulk(paths)
        base.nuclei(paths)
        regional(other, tmp)
        blocks = {}
        for file, labels, value in [
            ("bulk", ["series", "scope"], "centred"),
            ("p47t", ["region"], "balanced"),
            ("nuclei", ["group", "match"], "ratio"),
        ]:
            for r in records(tmp / (file + ".tsv")):
                key = (file, "/".join(r[k] for k in labels))
                blocks.setdefault(key, {})[r["gene"]] = r[value]
        rows = []
        for (src, group), ratios in blocks.items():
            ref = np.array([float(ratios[g]) for g in MITO])
            if not np.all(np.isfinite(ref) & (ref > 0)):
                continue
            for g in "SIRT3 IDH2 NADK2 SLC25A51 SOD2 GPD2 MPC1".split():
                if ratios[g] == "NA":
                    continue
                q = float(ratios[g]) / ref
                rows.append([src, group, g, float(ratios[g]), np.exp(np.log(q).mean()) if q.min() > 0 else "NA",
                             q.min(), q.max()])
        base.HERE = HERE
        vascular(paths, base)
        termini(paths, base)
        base.write("reference.tsv", "input group gene ratio relative_to_panel min_single max_single", rows)
        for f in ["bulk", "deletion", "nuclei", "p47t", "sensitivity", "biotypes"]:
            (HERE / (f + ".tsv")).write_bytes((tmp / (f + ".tsv")).read_bytes())


if __name__ == "__main__":
    main()
