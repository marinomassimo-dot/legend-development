"""Exploratory untreated Wwox RNA sensitivity. Pass the lab's data cache directory."""
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ganaxolone_20261123"))
from analyze import assigned_nuclei, load_target, reference, tsv

GENES = "Slc1a1 Slc7a11 Gclc Gclm Gss Slc25a39 Coq4 Coq2 Coq7 Coq9 Gpx4".split()
PANELS = {
    "neuron4": "Snap25 Syt1 Rbfox3 Eno2",
    "neuron8": "Rbfox3 Map2 Stmn2 Tubb3 Nefl Nefm Elavl3 Elavl4",
    "synaptic": "Cplx1 Dlg4 Gria1 Gria2 Rab3a Snap25 Stx1a Syn1 Syn2 Syp Syt1 Vamp2",
    "astro4": "Aldh1l1 Glul Aqp4 Slc1a3",
    "astro_lineage": "Aldh1l1 Sox9 Gfap S100b",
    "astro_maturation": "Glul Gjb6 Aldoc Aqp4 Slc1a3",
    "mito": "Cs Tomm20 Vdac1 Timm23 Hspd1",
    "respiratory": "Sdha Uqcrc1 Cox4i1 Ndufs1 Atp5a1",
}
MARKERS = {"exc": "Slc17a7 Camk2a Satb2", "inh": "Gad1 Gad2 Slc32a1",
           "astro": "Aqp4 Aldh1l1 Slc1a2"}


def check(files):
    table = HERE.parent / "continuous_compounds/creatine/inputs.tsv"
    with table.open() as f:
        for record in csv.DictReader(f, delimiter="\t"):
            name = record["filename"]
            if name.startswith(("GSE158681", "GSE158684")):
                path = files / "geo" / name.split("_")[0] / name
            elif name.startswith("Mus_musculus"):
                path = files / "reference_ensembl_r92" / name
            else:
                continue
            assert hashlib.sha256(path.read_bytes()).hexdigest() == record["sha256"]


def bulk(files):
    path, = (files / "geo/GSE158681").glob("*TPM_Table.txt.gz")
    genes = set(GENES + " ".join(PANELS.values()).split())
    labels, counts = load_target(path, genes, reference(files)[0])
    arms = [np.array([j for j, lab in enumerate(labels) if lab.startswith(s)])
            for s in ("S_Ctrl_", "S_KO_")]
    assert list(map(len, arms)) == [2, 3]
    log = {g: np.log2(1 + x) for g, x in counts.items()}

    def delta(x, skip=None):
        a, b = [x[idx[idx != skip]] if skip is not None else x[idx] for idx in arms]
        return b.mean() - a.mean()

    rows = []
    for gene in GENES:
        for name, panel in PANELS.items():
            relevant = ("astro",) if gene == "Slc7a11" else ("neuron", "synaptic")
            if gene.startswith(("Coq", "Slc25")):
                relevant = ("mito", "respiratory")
            if not name.startswith(relevant):
                continue
            keep = [g for g in panel.split() if g in log and
                    min(counts[g][ix].mean() for ix in arms) >= 1]
            assert len(keep) >= len(panel.split()) / 2
            for method in (np.median, np.mean):
                def subtract(drop):
                    return log[gene] - method([log[g] for g in keep if g != drop], axis=0)
                relative = subtract(None)
                omit = [delta(relative, i) for i in np.concatenate(arms)]
                joint = [delta(subtract(g), i) for g in keep for i in np.concatenate(arms)]
                results = [delta(log[gene]), delta(relative), min(omit), max(omit),
                           min(joint), max(joint)]
                rows.append([gene, name, method.__name__, *np.round(results, 6), ",".join(keep)])
    tsv(HERE / "panels.tsv", ("gene panel center raw relative omit_library_min "
        "omit_library_max joint_min joint_max included").split(), rows)


def nuclei(files):
    # Keep the existing assignments fixed. An exclusion is a sensitivity test.
    extra = GENES + ["Sox10", "Olig2", "Cx3cr1"]
    groups = {(a, c): (d, g) for a, c, d, g in assigned_nuclei(files, [], [], extra)
              if c in MARKERS}
    rows = []
    for cell, markers in MARKERS.items():
        others = [g for c, s in MARKERS.items() if c != cell for g in s.split()]
        for mode in ("all", "restricted"):
            pools = []
            for arm in ("ctrl", "ko"):
                depth, g = groups[arm, cell]
                score = sum(g[x] > 0 for x in markers.split())
                mask = depth >= 500
                if mode == "restricted":
                    mask &= score >= 2
                    for x in others + ["Sox10", "Olig2", "Cx3cr1"]:
                        mask &= g[x] == 0
                strata = np.floor(np.log2(depth[mask] / 500)).astype(int) * 10 + score[mask]
                pools.append((depth[mask], {x: g[x][mask] for x in GENES}, strata))
            common = sorted(set(pools[0][2]) & set(pools[1][2]))
            weights = [min(int((p[2] == s).sum()) for p in pools) for s in common]
            assert sum(weights) > 0
            for arm, (depth, g, strata) in zip(("ctrl", "ko"), pools):
                for gene, counts in g.items():
                    cpm = 1e6 * counts / depth
                    standardized = np.average([cpm[strata == s].mean() for s in common],
                                              weights=weights)
                    rows.append([cell, mode, arm, gene, len(depth), int(depth.sum()),
                                 int(counts.sum()), int((counts > 0).sum()), sum(weights),
                                 *np.round([1e6*counts.sum()/depth.sum(), cpm.mean(),
                                            standardized], 6)])
    tsv(HERE / "classes.tsv", ("class selection arm gene nuclei total_UMI gene_UMI "
        "detected common_weight pooled_CPM mean_CPM matched_CPM").split(), rows)


if __name__ == "__main__":
    cache = Path(sys.argv[1])
    check(cache)
    bulk(cache)
    nuclei(cache)
