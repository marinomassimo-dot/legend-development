"""Exploratory follow-up. Run python3 -B partners.py /path/to/files"""
import csv
import hashlib
from pathlib import Path
import sys

import numpy as np
from replay import HERE, inputs, analyze, tsv, ARMS
from analyze import contrast_indices, reference, load_target

PARTNERS = "Atp1a2 Slc3a2 Atp1a1 Atp1b2 Slc1a3 Glul Kcnj10 Slc38a3".split()
GENES = ["Slc1a2", "Slc7a11"] + PARTNERS


def tissue(cache):
    with (HERE.parent/"continuous_compounds/creatine/inputs.tsv").open() as f:
        hashes = {r["filename"]: r["sha256"] for r in csv.DictReader(f, delimiter="\t")}
    ref, = (cache/"reference_ensembl_r92").glob("*.fa.gz")
    assert hashlib.sha256(ref.read_bytes()).hexdigest() == hashes[ref.name]
    mapping, _ = reference(cache)
    for region, code, prefix in [("hippocampus", "GSE158681", "S_"),
                                 ("cortex", "GSE158682", "CRTX_S_")]:
        table, = (cache/"geo"/code).glob("*TPM*gz")
        assert hashlib.sha256(table.read_bytes()).hexdigest() == hashes[table.name]
        names, genes = load_target(table, GENES, mapping)
        a, b = contrast_indices(names, prefix+"Ctrl_", prefix+"KO_")
        for g in GENES:
            x = genes[g]
            z = np.log2(1+x)
            yield [region, g, len(a), len(b), *np.round([x[a].mean(), x[b].mean(),
                                                         z[b].mean()-z[a].mean()], 5)]


def nuclear(pooled):
    for gene in GENES:
        obs = []
        for arm in ARMS:
            d, g = pooled[arm]
            mask = d >= 500
            astro = (g['Aqp4'] + g['Aldh1l1']) > 0
            cpm = [1e6*g[gene][m].sum()/d[m].sum() for m in (mask, mask & astro, mask & ~astro)]
            obs.append([*cpm, d[mask & astro].sum()/d[mask].sum()])
        ctrl, ko = obs
        adjusted = ctrl[3]*ko[1] + (1-ctrl[3])*ko[2]
        yield [gene, *np.round([*ctrl, *ko, adjusted], 6)]


if __name__ == "__main__":
    cache = Path(sys.argv[1])
    groups, pooled = inputs(cache, PARTNERS)
    tsv(HERE/"tissue.tsv", "region gene n_ctrl n_ko ctrl_TPM ko_TPM delta_log2p1".split(), tissue(cache))
    tsv(HERE/"pooled.tsv", ["gene"] + [a+"_"+v for a in ARMS for v in
        ["CPM", "marker_CPM", "other_CPM", "marker_UMI_share"]] + ["ko_fixed_share_CPM"], nuclear(pooled))
    output = []
    for gene in PARTNERS:
        rows, _ = analyze(groups, gene)
        for ctrl, ko in zip(rows[::4], rows[2::4]):
            assert ctrl[4] == 'ctrl' and ko[4] == 'ko'
        for i in range(0, len(rows), 4):
            for a, b in zip(rows[i:i+2], rows[i+2:i+4]):
                assert a[:4] == b[:4] and a[5] == b[5]
                output.append([gene, *a[:4], a[5], a[7], a[9], b[9], a[11], b[11],
                               a[13], b[13], a[14], b[14]])
    tsv(HERE/"partners.tsv", ("gene selector mode quantile cut band weight ctrl_UMI ko_UMI "
        "ctrl_CPM ko_CPM ctrl_detection500_pct ko_detection500_pct ctrl_cap_CPM ko_cap_CPM").split(), output)
