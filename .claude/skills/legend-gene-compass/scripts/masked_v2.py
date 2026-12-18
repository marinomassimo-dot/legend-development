"""Offline RNA reconstruction within GSE110256 using the GSE92742 landmark list.

From this directory, run with Python 3.10+ and NumPy:
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B masked_v2.py \
        /path/to/GSE110256/files /path/to/GSE92742_Broad_LINCS_gene_info.txt.gz

The first directory must contain the deposited combined counts and series matrix.
Only a gene list comes from LINCS. RNA shifts are measured and masked in the
same mouse study. Vehicles are a shared fixed reference in every fold. Results
describe recovery of RNA patterns, with no external or clinical validation.
"""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path

import numpy as np

from benchmark_v2 import DEFAULT_DATA, EFFECTS, META, SCREEN, midranks, read_table


COUNTS = "GSE110256_combined.count.txt.gz"
MATRIX = "GSE110256_series_matrix.txt.gz"
GENE_INFO = "GSE92742_Broad_LINCS_gene_info.txt.gz"
HASHES = {
    COUNTS: "60d26a3b35562c412a91c36edbc5e03bee767789859de963e99ef7283c5e07ba",
    MATRIX: "55c6585bed639a1aa5ccb0324d0be8e8a3a597c31226237eef474a057b032699",
    GENE_INFO: "741216ccc53320119b47ab006de3bcad48963c57087c9e07f50f0d6cd088711a",
}
TARGETS = "KCNC1 GAD1 SLC32A1 MBP PLP1 MAG CNP MYRF ARC EGR1".split()
EARLY = "DUSP1 EGR2 EGR3 FOS FOSB HOMER1 JUNB NPAS4 NR4A1".split()
OUTPUTS = TARGETS + EARLY
OBSERVED = {"FOS", "EGR1"}
SEED = 202612


def checked_rows(path, key, header=False):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != HASHES[key]:
        raise ValueError(f"Unexpected compressed SHA-256 for {key}")
    with gzip.open(io.BytesIO(raw), "rt", encoding="utf-8") as file:
        yield from (csv.DictReader if header else csv.reader)(file, delimiter="\t")


def sample_index(rows, ids):
    """Match count columns by exact description and verify the tag in each title."""
    fields = ("!Sample_description", "!Sample_geo_accession", "!Sample_title")
    meta = {}
    for row in rows:
        if row and row[0] in fields:
            if row[0] in meta:
                raise ValueError(f"Duplicate metadata row {row[0]}")
            meta[row[0]] = row[1:]
    if set(meta) != set(fields):
        raise ValueError("Incomplete GEO metadata")
    descriptions, gsms, titles = (meta[k] for k in fields)
    if (len(set(ids)) != len(ids) or set(ids) != set(descriptions) or
            len(descriptions) != len(ids) or len(set(gsms)) != len(ids)):
        raise ValueError("Unmatched or duplicate count columns, descriptions or accessions")
    lookup = {}
    for desc, gsm, title in zip(descriptions, gsms, titles, strict=True):
        tag = f"[{desc}]"
        if not title.endswith(tag) or not gsm.startswith("GSM") or not gsm[3:].isdigit():
            raise ValueError("Invalid sample title or GSM")
        lookup[desc] = (gsm, title.removesuffix(tag).strip())
    return [lookup[key] for key in ids]


def cortical_shifts(source):
    effects, effects_hash = read_table(DEFAULT_DATA / "effects.tsv", EFFECTS)
    screen, screen_hash = read_table(DEFAULT_DATA / "screen.tsv", SCREEN, route="plasticity")
    counts = checked_rows(source / COUNTS, COUNTS)
    ids = next(counts)[8:]
    labels = sample_index(checked_rows(source / MATRIX, MATRIX), ids)
    vehicles = [j for j, (_, name) in enumerate(labels) if name.startswith("Vehicle-")]
    index = {gsm: j for j, (gsm, _) in enumerate(labels) if j not in vehicles}
    if (len(vehicles) != 9 or len(index) != 218 or index.keys() != effects.keys()
            or index.keys() != screen.keys()):
        raise ValueError("Unexpected vehicle count or mismatched GSM sets")
    accessions = sorted(index)
    active = [index[key] for key in accessions]
    for key in accessions:
        if (labels[index[key]][1] != effects[key]["compound"] or
                any(screen[key][k] != effects[key][k] for k in META)):
            raise ValueError(f"Exposure identity mismatch at {key}")

    # Reproduce the deposited case-folded symbol aggregation before normalization.
    grouped = defaultdict(float)
    for row in counts:
        grouped[row[3].strip().upper()] += np.asarray(row[8:], dtype=float)
    symbols = sorted(grouped)
    x = np.stack([grouped[g] for g in symbols])
    cpm = x * 1e6 / x.sum(axis=0)
    med = dict(zip(symbols, np.median(cpm[:, vehicles], axis=1), strict=True))
    y = np.log2(1 + cpm)
    shifts = y[:, active] - np.median(y[:, vehicles], axis=1)[:, None]
    by_gene = dict(zip(symbols, shifts, strict=True))
    stored_genes = sorted(set(effects[accessions[0]]) - META)
    if len(stored_genes) != 107 or not set(stored_genes + OUTPUTS).issubset(by_gene):
        raise ValueError("Unexpected gene coverage")
    expected = np.asarray([[effects[key][g] for g in stored_genes] for key in accessions], float)
    replayed = np.column_stack([by_gene[g] for g in stored_genes])
    error = float(np.max(np.abs(replayed - expected)))
    if not error <= 0.000000500001:
        raise ValueError("Reconstructed shifts disagree with deposited effects")
    other = np.mean([by_gene[g] for g in EARLY], axis=0)
    if not np.allclose(other, [float(screen[k]["other_IEG"]) for k in accessions],
                       atol=0.000000500001, rtol=0):
        raise ValueError("Reconstructed early-response mean disagrees with screen")
    _, _, hits = endpoints(by_gene)
    expected_hits = {i for i, key in enumerate(accessions) if screen[key]["through_core"] == "1"}
    if hits != expected_hits or len(hits) != 13:
        raise ValueError("Reconstructed plasticity core disagrees with screen")

    controls = {labels[i][0]: dict(zip(symbols, y[:, i] - np.median(
        y[:, [j for j in vehicles if j != i]], axis=1), strict=True)) for i in vehicles}
    audit = dict(sha256={COUNTS: HASHES[COUNTS], MATRIX: HASHES[MATRIX],
                         "effects.tsv": effects_hash, "screen.tsv": screen_hash},
                 sample_description_matches=len(ids), vehicle_count=len(vehicles),
                 exposure_matches=len(active), effects_checked=int(expected.size),
                 max_abs_effect_error=error, core_hits=len(hits))
    blocks = np.array([ids[i].split(".")[1] for i in active])
    return by_gene, med, accessions, controls, blocks, audit


def load_inputs(source, gene_info):
    by_gene, med, accessions, controls, blocks, audit = cortical_shifts(source)
    lm = {row["pr_gene_symbol"] for row in checked_rows(gene_info, GENE_INFO, header=True)
          if row["pr_is_lm"] == "1"}
    features = sorted(g for g in lm if med.get(g, 0) >= 1)
    if set(features) & set(OUTPUTS) != OBSERVED:
        raise ValueError("Unexpected measured target set")
    audit["sha256"][GENE_INFO] = HASHES[GENE_INFO]
    audit.update(landmark_count=len(lm), matched_symbols=len(lm & set(by_gene)),
                 measured_features=len(features), observed_targets=sorted(OBSERVED),
                 hidden_targets=sorted(set(OUTPUTS) - OBSERVED))
    return by_gene, med, features, blocks, audit


def folds(blocks):
    """Keep contiguous accession order distinct from actual technical prefixes."""
    order = np.arange(len(blocks))
    shuffled = np.random.default_rng(SEED).permutation(order)
    return {
        "gsm5": np.array_split(order, 5),
        "prefix": [np.flatnonzero(blocks == k) for k in sorted(set(blocks))],
        "shuffle5": np.array_split(shuffled, 5),
    }


def ridge(x, y, split, penalty=1.0):
    """Fit separate intercepts and scales within training folds using dual ridge."""
    if not np.array_equal(np.sort(np.concatenate(split)), np.arange(len(x))):
        raise ValueError("Folds must partition every exposure exactly once")
    pred = np.empty_like(y, dtype=float)
    for test in split:
        train = np.setdiff1d(np.arange(len(x)), test)
        x0 = x[train]
        z = (x - x0.mean(axis=0)) / np.maximum(x0.std(axis=0), 0.05)
        center = y[train].mean(axis=0)
        kernel = z @ z[train].T / x.shape[1]
        alpha = np.linalg.solve(kernel[train] + np.eye(len(train)) * penalty, y[train] - center)
        pred[test] = center + kernel[test] @ alpha
    return pred


def endpoints(values):
    minimum = np.minimum(values["ARC"], values["EGR1"])
    margin = minimum - np.mean([values[g] for g in EARLY], axis=0)
    hits = set(np.flatnonzero((minimum >= .25) & (margin >= .15)))
    return minimum, margin, hits


def top(scores, k):
    return set(np.flatnonzero(scores >= np.sort(scores)[-k]))


def report(truth, predicted):
    """Global, out-of-fold recovery with tied midranks and inclusive cutoffs."""
    target_top = top(truth, 10)
    r1, r2 = midranks(truth), midranks(predicted)
    rho = None
    if len(set(r1)) > 1 and len(set(r2)) > 1:
        rho = round(float(np.corrcoef(r1, r2)[0, 1]), 6)
    return dict(spearman=rho, true_top_n=len(target_top), predicted_top_n=len(top(predicted, 10)),
                top10_overlap=len(target_top & top(predicted, 10)),
                top10_in_30=len(target_top & top(predicted, 30)),
                top10_in_50=len(target_top & top(predicted, 50)))


def matched_panels(med, features, draws):
    """Match the entire predictor panel by 2-log2-unit vehicle abundance bins."""
    def bucket(g):
        return int(np.floor(np.log2(med[g]) / 2))
    excluded = set(features) | set(OUTPUTS)
    pools = defaultdict(list)
    for g in sorted(med):
        if g not in excluded and med[g] >= 1:
            pools[bucket(g)].append(g)
    need = Counter(bucket(g) for g in features if g not in OBSERVED)
    if any(len(pools[k]) < n for k, n in need.items()):
        raise ValueError("Insufficient abundance-matched control genes")
    rng = np.random.default_rng(SEED)
    for _ in range(draws):
        panel = [g for g in features if g in OBSERVED]
        for k, n in need.items():
            panel.extend(rng.choice(pools[k], n, replace=False).tolist())
        yield panel


def validate(source, gene_info, draws=25):
    if draws < 1:
        raise ValueError("At least one comparison panel is required")
    values, med, features, blocks, audit = load_inputs(source, gene_info)
    hidden = [g for g in OUTPUTS if g not in OBSERVED]
    y = np.column_stack([values[g] for g in hidden])
    raw, margin, hits = endpoints(values)
    splits = folds(blocks)

    def simulate(panel, split, penalty):
        if len(panel) != len(set(panel)) or set(panel) & set(OUTPUTS) != OBSERVED:
            raise ValueError("Duplicate feature or masked target leakage")
        x = np.column_stack([values[g] for g in panel])
        pred = ridge(x, y, split, penalty)
        z = {**{g: values[g] for g in OBSERVED}, **dict(zip(hidden, pred.T, strict=True))}
        estimated, selective, calls = endpoints(z)
        return dict(minimum=report(raw, estimated), margin=report(margin, selective),
                    predicted_core=len(calls), core_recovered=len(calls & hits))

    runs = {}
    panels = list(matched_panels(med, features, draws))
    for mode, split in splits.items():
        fitted = simulate(features, split, 1.0)
        result = dict(test_sizes=[len(i) for i in split], landmark=fitted,
                      alternate_penalties={str(p): simulate(features, split, p) for p in (0.1, 10.0)})
        controls = [simulate(panel, split, 1.0) for panel in panels]
        result["matched_controls"] = {}
        for score in ("minimum", "margin"):
            overlap = [c[score]["top10_overlap"] for c in controls]
            result["matched_controls"][score] = dict(
                top10_overlap=overlap, median_overlap=float(np.median(overlap)),
                at_least_landmark=sum(i >= fitted[score]["top10_overlap"] for i in overlap),
                median_spearman=round(float(np.median([c[score]["spearman"] for c in controls])), 6))
        runs[mode] = result

    return dict(audit=audit, seed=SEED, draws=draws, numpy=np.__version__,
                target="min(ARC,EGR1), then subtract the mean of nine other early-response genes",
                design=("Shared nine-vehicle reference. Five contiguous GSM folds, leave-one-technical-"
                        "prefix-out and five shuffled folds. Predictions pooled across held-out rows. "
                        "Top sets include all boundary ties. Ridge penalty 1 with 0.1 and 10 sensitivity."),
                controls=("Retain EGR1 and FOS. Replace other features without replacement by genes in "
                          "the same floor(log2(median vehicle CPM)/2) bin. Reuse panels across folds. "
                          "Counts meeting the landmark overlap are descriptive."),
                limit=("Within-study RNA reconstruction by uppercase symbol matching, without orthology verification. Technical identifiers "
                       "are proxies. No external validation, genotype response or efficacy outcome."),
                margin_baselines={"EGR1": report(margin, values["EGR1"]),
                                  "EGR1_minus_FOS": report(margin, values["EGR1"] - values["FOS"])},
                runs=runs)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path, help="Local GSE110256 counts and series-matrix directory")
    parser.add_argument("gene_info", type=Path, help="Local GSE92742 landmark annotation gzip file")
    parser.add_argument("--draws", type=int, default=25)
    args = parser.parse_args()
    try:
        result = validate(args.source, args.gene_info, args.draws)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
