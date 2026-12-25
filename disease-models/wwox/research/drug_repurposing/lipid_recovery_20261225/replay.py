"""Recompute the aggregate research tables from pinned GEO and Ensembl files.

Run with Python 3.12 and NumPy from a directory containing files/. Outputs sit
beside this script. No network access, single-cell exports or model fitting.
"""
import csv
import gzip
import hashlib
from pathlib import Path
import re
from collections import defaultdict

import numpy as np

HERE = Path(__file__).resolve().parent
GENES = "COQ4 AIFM2 GPX4 GPD2 FLAD1 DHODH ACSL4 GSS GCLC GCLM SLC7A11 MPC1 SLC16A7 GAMT".split()
REFERENCE = "TUBB3 MAP2 RBFOX3 SYN1 SLC17A7".split()
CLASSES = {
    "exc": "SLC17A7 CAMK2A SATB2 RBFOX3",
    "inh": "GAD1 GAD2 SLC32A1",
    "astro": "AQP4 ALDH1L1 SLC1A3 GLUL",
    "oligo": "SOX10 OLIG2 MOG PLP1",
}
STATE = "DCX SOX11 CALB1 PROX1 WFS1 GRIK4"


def write(name, columns, rows):
    with (HERE / name).open("w") as out:
        table = csv.writer(out, delimiter="\t", lineterminator="\n")
        table.writerow(columns.split())
        for row in rows:
            table.writerow([round(float(x), 6) if isinstance(x, (float, np.floating)) else x for x in row])


def check_inputs():
    paths = []
    with (HERE / "inputs.tsv").open() as stream:
        for record in csv.DictReader(stream, delimiter="\t"):
            path = Path(record["input"])
            with path.open("rb") as f:
                if hashlib.file_digest(f, "sha256").hexdigest() != record["sha256"]:
                    raise ValueError(f"Different input version: {path.name}")
            paths.append(path)
    return paths


def ratios(values, ctrl, ko):
    """Geometric ratio, then limits after omitting one library, no offset."""
    if np.min(values[ctrl | ko]) <= 0:
        return ["NA"] * 3
    logs = np.log2(values)
    def ratio(keep):
        return 2 ** (logs[ko & keep].mean() - logs[ctrl & keep].mean())
    loo = [ratio(np.arange(len(values)) != i) for i in np.flatnonzero(ctrl | ko)]
    return [ratio(ctrl | ko), min(loo), max(loo)]


def bulk(paths):
    ref = {}
    with gzip.open(next(p for p in paths if p.name.endswith(".fa.gz")), "rt") as src:
        for line in src:
            if line.startswith(">"):
                symbol = re.search(r"gene_symbol:(\S+)", line)
                if symbol:
                    ref[line[1:].split(".")[0]] = (
                        symbol[1].upper(), re.search(r"transcript_biotype:(\S+)", line)[1])
    rows, parts, sensitivity = [], [], []
    coding_ratios, baseline, upper = {}, {}, {}
    for study, control, mutant, sizes in [
        ("GSE158681", "S_Ctrl_", "S_KO_", (2, 3)),
        ("GSE158681-nestin", "N_Ctrl_", "N_KO_", (2, 2)),
        ("GSE158681-null", "WT_", "KO_", (3, 2)),
        ("GSE158682", "CRTX_S_Ctrl_", "CRTX_S_KO_", (4, 3)),
        ("GSE156243", "cwt", "cko", (2, 4)),
    ]:
        human = study == "GSE156243"
        first = 1 if human else 3
        with gzip.open(next(p for p in paths if p.name.startswith(study.split("-")[0])), "rt") as stream:
            table = csv.reader(stream, delimiter="\t")
            names = next(table)[first:]
            keep = [i for i, n in enumerate(names) if n.startswith((control, mutant))]
            ctrl = np.array([names[i].startswith(control) for i in keep])
            ko = ~ctrl
            assert (ctrl.sum(), ko.sum()) == sizes
            values = defaultdict(lambda: np.zeros(len(keep)))
            total = np.zeros(len(keep))
            for r in table:
                gene, kind = (r[0], "gene") if human else ref.get(r[0].split(".")[0], ("", ""))
                x = np.array([float(r[first + i]) for i in keep])
                total += x
                if gene:
                    values[gene, kind] += x
        if human:
            for x in values.values():
                x *= 1e6 / total
        for scope in (["all"] if human else ["all", "coding"]):
            matrix = defaultdict(lambda: np.zeros(len(keep)))
            for (g, k), x in values.items():
                if scope == "all" or k == "protein_coding":
                    matrix[g] += x
                if scope == "all" and not human and g in GENES:
                    parts.append([study, g, k, x[ctrl].mean(), x[ko].mean()])
            positive = np.array([x for x in matrix.values() if x.min() > 0])
            sf = np.median(positive / np.exp(np.log(positive).mean(axis=1, keepdims=True)), axis=0)
            if scope == "coding":
                # Refit the entire reference on omission, including its positive gene set.
                def estimate(keep):
                    block = {g: x[keep] for g, x in matrix.items() if x[keep].min() > 0}
                    log = np.log2(list(block.values()))
                    norm = log - log.mean(1, keepdims=True)
                    log -= np.log2(np.median(2 ** norm, axis=0))
                    fc = 2 ** (log[:, ko[keep]].mean(1) - log[:, ctrl[keep]].mean(1))
                    return dict(zip(block, fc))
                coding_ratios[study] = estimate(ctrl | ko)
                deleted = [estimate(np.arange(len(keep)) != i) for i in range(len(keep))]
                baseline[study] = {g: x[ctrl].mean() for g, x in matrix.items()}
                upper[study] = {g: max(d[g] for d in deleted) for g in coding_ratios[study]}
                for g in GENES:
                    if g in coding_ratios[study]:
                        by_omission = [d[g] for d in deleted]
                        sensitivity.append([study, g, coding_ratios[study][g], min(by_omission), max(by_omission)])
            markers = np.exp(np.log([matrix[g] for g in REFERENCE]).mean(axis=0))
            for gene in GENES:
                x = matrix[gene]
                rows.append([study, gene, scope, x[ctrl].mean(), x[ko].mean(), *ratios(x, ctrl, ko),
                             ratios(x / sf, ctrl, ko)[0], ratios(x / markers, ctrl, ko)[0]])
        # The same control can occur in multiple pairs. This is a direction count only.
        if human:
            for pair in ["SLC7A11 GCLM", "GAMT SLC16A7"]:
                a = np.array([matrix[g] for g in pair.split()])
                print(pair, int((a[:, ko, None] < a[:, None, ctrl]).all(0).sum()), "of 8")
    write("deletion.tsv", "series gene coding_centred omit_min_refit omit_max_refit", sensitivity)
    studies = [s for s in coding_ratios if s.startswith("GSE158681")]
    shared = set.intersection(*(set(coding_ratios[s]) for s in studies))
    stable = [g for g in shared if all(coding_ratios[s][g] < 1 for s in studies)]
    print("Three hippocampal arms, all coding ratios below one", len(stable), "of", len(shared))
    backgrounds = []
    for panel in [studies, list(coding_ratios)]:
        common = set.intersection(*(set(upper[s]) for s in panel)) - {"AIFM2"}
        close = {g for g in common if all(
            0.5 <= baseline[s][g] / baseline[s]["AIFM2"] <= 2 for s in panel)}
        for name, pool in [("all", common), ("near_AIFM2", close)]:
            any_lower = sum(all(coding_ratios[s][g] < 1 for s in panel) for g in pool)
            robust = sum(all(upper[s][g] < 1 for s in panel) for g in pool)
            backgrounds.append([len(panel), name, len(pool), any_lower, robust])
    write("background.tsv", "contrasts reference genes lower_each lower_after_each_omission", backgrounds)
    write("bulk.tsv", "series gene scope control_mean loss_mean geometric omit_min omit_max centred neuronal", rows)
    write("biotypes.tsv", "series gene biotype control_mean_tpm loss_mean_tpm", sorted(parts))


def nuclei(paths):
    wanted = GENES + (" ".join(CLASSES.values()) + " " + STATE).split()
    def load(arm):
        def source(suffix):
            return gzip.open(next(p for p in paths if f"_{arm}_filtered_{suffix}" in p.name), "rt")
        with source("features") as src:
            names = [s.split("\t")[1].strip().upper() for s in src]
        with source("matrix") as src:
            ng, n, nz = map(int, next(t for t in src if not t.startswith("%")).split())
            i, j, y = np.fromstring(src.read(), dtype=np.int32, sep=" ").reshape(-1, 3).T
        assert ng == len(names) and nz == len(y) and all(names.count(g) == 1 for g in wanted)
        depth = np.bincount(j - 1, weights=y, minlength=n)
        lookup = np.full(ng, -1)
        lookup[[names.index(g) for g in wanted]] = np.arange(len(wanted))
        idx = lookup[i - 1]
        use = idx >= 0
        counts = np.zeros((n, len(wanted)))
        np.add.at(counts, (j[use] - 1, idx[use]), y[use])
        return depth, counts

    d0, v0 = load("ctrl")
    d1, v1 = load("ko")
    depth, counts = np.r_[d0, d1], np.vstack([v0, v1])
    loss = np.arange(len(depth)) >= len(d0)
    def hits(panel):
        return counts[:, [wanted.index(g) for g in panel.split()]] > 0
    markers = {k: hits(v) for k, v in CLASSES.items()}
    unique = np.sum([a.sum(1) >= 2 for a in markers.values()], axis=0) == 1
    rows = []
    for cell, m in markers.items():
        for mode in ["pattern", "strict", "depth"] + (["state"] if cell == "exc" else []):
            select = (depth >= 500) & unique & (m.sum(1) >= (3 if mode == "strict" else 2))
            bins = np.searchsorted(np.quantile(depth[select], [.2, .4, .6, .8]), depth, side="right")
            strata = bins * 16
            if mode != "depth":
                strata += m @ (2 ** np.arange(m.shape[1]))
            if mode == "state":
                z = hits(STATE)
                extra = np.column_stack([z[:, :2].any(axis=1), z[:, 2:]])
                strata = strata * 32 + extra @ (2 ** np.arange(5))
            arms = [np.flatnonzero(select & flag) for flag in (~loss, loss)]
            sizes = [np.bincount(strata[i], minlength=2560) for i in arms]
            common = np.minimum(*sizes)
            assert common.sum() > 0
            stats = []
            for i, freq in zip(arms, sizes):
                j = i[common[strata[i]] > 0]
                weights = common[strata[j]] / freq[strata[j]] / common.sum()
                assert np.isclose(weights.sum(), 1)
                stats.append((counts[j].sum(0), weights @ (counts[j] / depth[j, None]) * 1e6,
                              weights @ (counts[j] > 0) * 100))
            for pos, gene in enumerate(GENES):
                a, b = [v[1][pos] for v in stats]
                support = [int(v[0][pos]) for v in stats]
                rows.append([cell, mode, gene, common.sum(), *support, a, b,
                             b / a if a else "NA", *[v[2][pos] for v in stats], int(min(support) < 20)])
    write("nuclei.tsv", "group match gene overlap umi_ctrl umi_ko cpm_ctrl cpm_ko ratio pct_ctrl pct_ko sparse", rows)


if __name__ == "__main__":
    public_files = check_inputs()
    bulk(public_files)
    nuclei(public_files)
