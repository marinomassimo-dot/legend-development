"""Public tissue and pooled nuclei sensitivity. Run at repo root with pinned inputs.
python3 -B disease-models/wwox/research/protection_activation_recovery/feedback.py <output-dir>
"""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "axonal_reserve_20261225"))
import astrostate
import relay
from pv_transfer import save

GENES = "ADRA2A ADRA1A ADORA1 ADORA2A HCRTR1 HCRTR2 SLC6A2 DBH TH".split()
PANELS = ["raw", "SYN1 SNAP25 SYT1 MAP2", "ALDH1L1 SOX9 HEPACAM", "GAD1 GAD2 SLC32A1"]
out = Path(sys.argv[1])
out.mkdir(exist_ok=True, parents=True)
astrostate.PANEL = sorted(set(astrostate.PANEL + GENES + "DCX SOX11 CALB1 PROX1 WFS1 GRIK4".split()))
r, paths, depth, x, arm = astrostate.read()
relay.GENES, relay.REFS = GENES, PANELS
with TemporaryDirectory(dir=out) as name:
    relay.tissue(paths, Path(name))
    (Path(name) / "relay_tissue.tsv").replace(out / "feedback_bulk.tsv")

# Descriptive overlap in the same pooled mouse libraries. No cell-level inference.
hits = {k:np.column_stack([x[g] > 0 for g in panel.split()]) for k,panel in r.CLASSES.items()}
rows = []
for k in ["exc", "inh", "astro"]:
    other = np.any([f.sum(1) >= 2 for t,f in hits.items() if k != t], axis=0)
    for minimum in [2,3]:
        keep = (hits[k].sum(1) >= minimum) & ~other & (depth >= 500)
        sides = [keep & (arm == side) for side in [0,1]]
        schemes = ["depth", "depth_identity"]
        if k == "exc":
            schemes.append("depth_identity_state")
        for scheme in schemes:
            edges = np.quantile(depth[keep], np.arange(1,10)/10)
            bins = np.searchsorted(edges, depth, side="right")
            if scheme.startswith("depth_identity"):
                bins += 10 * (hits[k] @ (2**np.arange(hits[k].shape[1])))
            if scheme == "depth_identity_state":
                bits = np.column_stack([(x["DCX"]+x["SOX11"]) > 0] +
                                       [x[g]>0 for g in ["CALB1","PROX1","WFS1","GRIK4"]])
                bins += 160 * (bits @ (2**np.arange(bits.shape[1])))
            counts = np.stack([np.bincount(bins[s], minlength=bins.max()+1) for s in sides])
            weights = counts.min(axis=0)
            for gene in GENES:
                if gene not in x:
                    continue
                total = [int(x[gene][s].sum()) for s in sides]
                means = []
                for i,s in enumerate(sides):
                    sums = np.bincount(bins[s], weights=1e6*x[gene][s]/depth[s], minlength=len(weights))
                    means.append(float(np.average(sums / np.maximum(counts[i],1), weights=weights))
                                 if weights.sum() else None)
                ratio = means[1]/means[0] if all(means) else "NA"
                rows.append([k,minimum,scheme,gene,*counts.sum(axis=1),*total,weights.sum(),
                             *["NA" if m is None else m for m in means],ratio])
save(out/"feedback_nuclei.tsv",
     "class min_markers scheme gene ctrl_n loss_n ctrl_UMI loss_UMI overlap ctrl_CPM loss_CPM fold", rows)
