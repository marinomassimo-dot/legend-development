"""Count inhibitory nuclei and Pvalb in GSE158684 under two rules (read-only; one pool per arm; no test).

usage: python3 -I recompute_inhibitory_rules.py <dir with GSE158684_*_filtered_* files> <out.tsv>
Rule STRICT (RP-019 addendum 2026-11-20): Gad1+Gad2+Slc32a1 UMI >= 2 and Slc17a7+Camk2a+Satb2 UMI = 0.
Rule A2 (ganaxolone_20261123/analyze.py assigned_nuclei): library >= 500, class score = mean log2(1+CPM) of
the class markers, divided by the 99th percentile over both arms, argmax class, floor 0.2.
"""
import gzip
import sys
from pathlib import Path

import numpy as np

src = Path(sys.argv[1])
out = Path(sys.argv[2])
EXC = ["Slc17a7", "Camk2a", "Satb2"]
INH = ["Gad1", "Gad2", "Slc32a1"]
OTHER = ["Aqp4 Aldh1l1 Slc1a2", "Cx3cr1 P2ry12 Csf1r", "Pdgfra Cspg4 Cspg5 Pcdh15", "Gpr17 Neu4 Bmp4 Vcan",
         "Tcf7l2 Itpr2 Enpp6 Bcas1 Tmem2 Fyn Casr", "Mal Mog Opalin Serinc5 Mag", "Klk6 Apod Pmp22 Slc5a11 Ermn Hapln2"]
groups = [EXC, INH] + [g.split() for g in OTHER]
wanted = {g for grp in groups for g in grp} | {"Pvalb", "Sst"}

arms = {}
for arm in ("ctrl", "ko"):
    prefix = str(src / f"GSE158684_{arm}_filtered_")
    with gzip.open(prefix + "features.tsv.gz", "rt") as f:
        idx = {i: r.split("\t")[1] for i, r in enumerate(f, 1) if r.split("\t")[1] in wanted}
    with gzip.open(prefix + "matrix.mtx.gz", "rt") as f:
        dims = next(r for r in f if not r.startswith("%"))
        n = int(dims.split()[1])
        m = np.fromstring(f.read(), dtype=np.int64, sep=" ").reshape(-1, 3)
    lib = np.bincount(m[:, 1] - 1, weights=m[:, 2], minlength=n)
    sel = m[np.isin(m[:, 0], list(idx))]
    genes = {}
    for i, g in idx.items():
        it = sel[sel[:, 0] == i]
        genes[g] = genes.get(g, 0) + np.bincount(it[:, 1] - 1, weights=it[:, 2], minlength=n)
    arms[arm] = (n, lib, genes)

# A2 scores need the 99th percentile over both arms (kept nuclei only)
scores = {}
for arm, (n, lib, genes) in arms.items():
    keep = lib >= 500
    expr = {g: np.log2(1 + v[keep] * 1e6 / lib[keep]) for g, v in genes.items()}
    scores[arm] = (keep, np.column_stack([np.mean([expr[g] for g in grp], axis=0) for grp in groups]))
scale = np.percentile(np.concatenate([s for _, s in scores.values()]), 99, axis=0)

rows = [["arm", "rule", "universe", "inhibitory_nuclei", "Pvalb_positive", "Pvalb_UMI", "inh_with_excit_UMI"]]
for arm, (n, lib, genes) in arms.items():
    exc = sum(genes[g] for g in EXC)
    inh = sum(genes[g] for g in INH)
    pv = genes["Pvalb"]
    for uname, umask in (("all_barcodes", np.ones(n, bool)), ("library>=500", lib >= 500)):
        s = (inh >= 2) & (exc == 0) & umask
        rows.append([arm, "STRICT", uname, int(s.sum()), int((pv[s] > 0).sum()), int(pv[s].sum()), 0])
    keep, sc = scores[arm]
    norm = sc / scale
    a2 = (norm.argmax(1) == 1) & (norm.max(1) >= 0.2)
    a2full = np.zeros(n, bool)
    a2full[np.where(keep)[0][a2]] = True
    rows.append([arm, "A2", "library>=500", int(a2full.sum()), int((pv[a2full] > 0).sum()), int(pv[a2full].sum()),
                 int((exc[a2full] > 0).sum())])
    rows.append([arm, "universe", "all_barcodes", n, "", "", ""])
    rows.append([arm, "universe", "library>=500", int((lib >= 500).sum()), "", "", ""])
out.write_text("\n".join("\t".join(str(x) for x in r) for r in rows) + "\n")
print(out.read_text())
