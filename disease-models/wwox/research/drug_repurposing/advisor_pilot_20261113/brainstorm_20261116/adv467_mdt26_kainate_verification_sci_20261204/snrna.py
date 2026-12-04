"""ADV-467: independent coarse recomputation of GSE158684 detection fractions by neuronal class.

usage: python3 -I snrna.py FILES_ROOT OUTDIR
Own, deliberately simple rule (not the held A2 classifier, not the report's rule): each nucleus gets the class
whose marker-set mean log2(1+CPM) is highest; nuclei with total UMI < 500 are dropped (count is reported).
Outputs detection fractions (>=1 UMI) per arm and class, class composition, and the unit-of-replication facts.
"""
import gzip
import math
import sys
from pathlib import Path

import numpy as np

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
MARK = {
    "exc": "Slc17a7 Camk2a Satb2",
    "inh": "Gad1 Gad2 Slc32a1",
    "astro": "Aqp4 Aldh1l1 Slc1a2",
    "micro": "Csf1r P2ry12 Cx3cr1",
    "opc": "Pdgfra Cspg4",
    "oligo": "Mal Mog Opalin Mag Plp1 Mobp",
}
MARK = {k: v.split() for k, v in MARK.items()}
TARGET = ["Grik1", "Grik2", "Grik3", "Grik4", "Grik5", "Neto1", "Neto2", "Slc12a5", "Wwox"]
want = set(TARGET) | {g for v in MARK.values() for g in v}
res = {}
for arm in ["ctrl", "ko"]:
    pre = str(ROOT / f"geo/GSE158684/GSE158684_{arm}_filtered_")
    with gzip.open(pre + "features.tsv.gz", "rt") as f:
        idx = {}
        for i, row in enumerate(f, 1):
            sym = row.rstrip("\n").split("\t")[1]
            if sym in want:
                idx[i] = sym
    with gzip.open(pre + "matrix.mtx.gz", "rt") as f:
        dims = next(r for r in f if not r.startswith("%"))
        n = int(dims.split()[1])
        m = np.fromstring(f.read(), dtype=np.int64, sep=" ").reshape(-1, 3)
    lib = np.bincount(m[:, 1] - 1, weights=m[:, 2], minlength=n)
    keep = lib >= 500
    counts = {}
    sel = m[np.isin(m[:, 0], list(idx))]
    for i, g in idx.items():
        it = sel[sel[:, 0] == i]
        counts[g] = counts.get(g, 0) + np.bincount(it[:, 1] - 1, weights=it[:, 2], minlength=n)
    logx = {g: np.log2(1 + c * 1e6 / np.maximum(lib, 1)) for g, c in counts.items()}
    score = np.column_stack([np.mean([logx[g] for g in v if g in logx], axis=0) for v in MARK.values()])
    cls = np.array(list(MARK))[score.argmax(axis=1)]
    res[arm] = dict(n=n, kept=int(keep.sum()), cls=cls, keep=keep, counts=counts, lib=lib)
    print(arm, "nuclei in matrix", n, "kept >=500 UMI", int(keep.sum()), "median UMI", int(np.median(lib)))

rows = ["arm\tclass\tnuclei\t" + "\t".join(f"det_{g}" for g in TARGET)]
comp = ["arm\tclass\tnuclei\tfraction_of_kept"]
for arm in ["ctrl", "ko"]:
    r = res[arm]
    for c in MARK:
        sel = (r["cls"] == c) & r["keep"]
        k = int(sel.sum())
        comp.append(f"{arm}\t{c}\t{k}\t{k / r['kept']:.4f}")
        if k:
            rows.append(f"{arm}\t{c}\t{k}\t" + "\t".join(
                f"{(r['counts'][g][sel] > 0).mean():.3f}" if g in r["counts"] else "NA" for g in TARGET))
(OUT / "snrna_detection_by_class.tsv").write_text("\n".join(rows) + "\n")
(OUT / "snrna_class_composition.tsv").write_text("\n".join(comp) + "\n")
print("\n".join(rows))
print("\n".join(comp))

# oligodendrocyte-lineage composition: crude two-proportion z over NUCLEI (what the report's Fisher does)
a, b = res["ctrl"], res["ko"]
for cname in ["oligo"]:
    x1 = int(((a["cls"] == cname) & a["keep"]).sum()); n1 = a["kept"]
    x2 = int(((b["cls"] == cname) & b["keep"]).sum()); n2 = b["kept"]
    p = (x1 + x2) / (n1 + n2)
    z = (x1 / n1 - x2 / n2) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    print(f"{cname}: ctrl {x1}/{n1} = {x1/n1:.3f}, ko {x2}/{n2} = {x2/n2:.3f}, nucleus-level z = {z:.1f}; "
          f"replicate units behind each arm: 1 aggregated matrix (all barcode suffixes -1)")
