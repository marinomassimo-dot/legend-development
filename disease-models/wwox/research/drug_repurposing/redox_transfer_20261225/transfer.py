"""Public cross-check. Run from the LEGEND root. Positive group-level ratios only."""
import argparse
import csv
import gzip
import hashlib
import itertools
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
P = Path("files/deepening_downloads/gse215425")
H = Path("files/geo/GSE126075")
GENES = "AIFM2 FLAD1 GPD2 GPX4 COQ4 ACSL4".split()
NEURAL = "TUBB3 MAP2 RBFOX3 SYN1 SLC17A7".split()
hashes = []


def read(path, metadata=False):
    hashes.append((path.name, hashlib.sha256(path.read_bytes()).hexdigest()))
    with gzip.open(path, "rt") as src:
        table = csv.reader(src, delimiter="\t")
        if metadata:
            return next(row[1:] for row in table if row and row[0] == "!Sample_title")
        return list(table)


def write(name, columns, rows):
    with (HERE / name).open("w") as stream:
        tab = csv.writer(stream, delimiter="\t", lineterminator="\n")
        tab.writerow(columns.split())
        for row in rows:
            tab.writerow([round(float(x), 5) if isinstance(x, (float, np.floating)) else x for x in row])


def log_scaled(x):
    positive = x[np.all(x > 0, axis=1)]
    z = np.log2(positive)
    return np.log2(np.median(2 ** (z - z.mean(1, keepdims=True)), axis=0))


def p47t():
    names = read(P / "GSE215425_series_matrix.txt.gz", True)
    table = read(P / "GSE215425_processed_data.csv.gz")
    assert table[0][2:] == names and len(names) == 37
    symbols = [r[1].upper() for r in table[1:]]
    counts = np.array([r[2:] for r in table[1:]], dtype=float)
    result = []
    sensitivity = []
    tags = {n.split("_", 1)[1] for n in names if n.startswith("CB_")}
    assert len(tags) == 7
    for reg in ["HPC", "CTX", "PFC", "CB"]:
        selected = [i for i, n in enumerate(names) if n.startswith(reg + "_")]
        mutant = np.array(["P47T/" in names[i] for i in selected])
        male = np.array(["_M" in names[i] for i in selected])
        assert all(names[i].split("_")[-1][0] in "MF" for i in selected)
        same_tags = np.array([names[i].split("_", 1)[1] in tags for i in selected])
        assert same_tags.sum() == 7
        x = counts[:, selected]
        assert all(symbols.count(g) == 1 for g in GENES + NEURAL)
        def estimate(keep):
            y = x[:, keep]
            m, s = mutant[keep], male[keep]
            gene = y[[symbols.index(g) for g in GENES]]
            assert gene.min() > 0
            log = np.log2(gene)
            def contrast(v, group):
                if not ((group & m).any() and (group & ~m).any()):
                    return np.full(len(GENES), np.nan)
                return v[:, group & m].mean(1) - v[:, group & ~m].mean(1)
            scaled = log - log_scaled(y)
            markers = np.log2(y[[symbols.index(g) for g in NEURAL]]).mean(0)
            a, b = [contrast(scaled, subgroup) for subgroup in [s, ~s]]
            return 2 ** np.stack([(a + b) / 2, a, b, contrast(scaled, np.ones_like(s)),
                                  (contrast(log - markers, s) + contrast(log - markers, ~s)) / 2])
        full = estimate(np.ones(len(selected), dtype=bool))
        drop = np.array([estimate(np.arange(len(selected)) != j)[0] for j in range(len(selected))])
        common = estimate(same_tags)[0]
        # Conditional randomization diagnostic on library labels within title strata.
        # All gene-wise size factors are blind to genotype and fixed for a full region.
        norm = np.log2(x[[symbols.index(g) for g in GENES]]) - log_scaled(x)
        options = [list(itertools.combinations(np.where(mask)[0], int((mutant & mask).sum())))
                   for mask in (male, ~male)]
        permutations = []
        for m_ids, f_ids in itertools.product(*options):
            m = np.isin(np.arange(len(mutant)), m_ids + f_ids)
            delta = [norm[:, m & mask].mean(1) - norm[:, ~m & mask].mean(1)
                     for mask in (male, ~male)]
            permutations.append(np.mean(delta, axis=0))
        extreme = (np.abs(permutations) >= np.abs(np.log2(full[0])) - 1e-10).sum(0)
        for i, g in enumerate(GENES):
            sensitivity.append([reg, g, common[i], extreme[i], len(permutations)])
            ok = np.isfinite(drop[:, i])
            result.append([reg, g, (~mutant).sum(), mutant.sum(), *full[:, i],
                           drop[ok, i].min(), drop[ok, i].max(), ok.sum()])
    write("sensitivity.tsv", "region gene shared_tags extreme assignments", sensitivity)
    write("p47t.tsv", "region gene reference mutant balanced male female pooled neuronal_balanced omit_low omit_high valid_omissions", result)


def h9():
    t = read(H / "GSE126075_TPMexpression_all_genes_all_samples_merged.txt.gz")
    assert t[0][1:] == ["hNSC", "Neurons", "hNSC_WWOX_del", "Neurons_WWOX_del"]
    names = [r[0] for r in t[1:]]
    a = np.array([r[1:] for r in t[1:]], dtype=float)
    result = []
    for j, stage in enumerate(["progenitors", "neurons"]):
        x = a[:, [j, j + 2]]
        scale = np.median((x[:, 1] / np.where(x[:, 0] > 0, x[:, 0], 1))[np.all(x > 0, axis=1)])
        ref = [g for g in "SYN1 SNAP25 SYT1 MAP2".split() if names.count(g) == 1 and x[names.index(g)].min() > 0]
        assert len(ref) == 4
        marker_ratios = [x[names.index(g), 1] / x[names.index(g), 0] for g in ref]
        for g in GENES:
            if names.count(g) != 1 or x[names.index(g)].min() <= 0:
                result.append([stage, g, "unresolved", "NA", "NA", "NA", "NA"])
                continue
            ratio = x[names.index(g), 1] / x[names.index(g), 0]
            z = ratio / np.array(marker_ratios)
            result.append([stage, g, ratio, ratio / scale, np.exp(np.log(z).mean()), z.min(), z.max()])
    write("h9.tsv", "stage gene raw median_centred marker_centred marker_min marker_max", result)


if __name__ == "__main__":
    argparse.ArgumentParser(
        description="Read GSE215425 and GSE126075 under files/ from the working directory. "
                    "Write regional and human RNA sensitivity tables beside this script.",
        epilog="See README.md and inputs.tsv for public sources, paths and checksums."
    ).parse_args()
    p47t()
    h9()
    write("inputs.tsv", "file sha256", hashes)
