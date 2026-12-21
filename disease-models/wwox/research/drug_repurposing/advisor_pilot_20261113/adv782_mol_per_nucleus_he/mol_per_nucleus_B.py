"""ADV-782 step B (POST HOC, written after seeing step A: KO MOL carries ~6-8-fold less Plp1/Mbp/Mobp per nucleus, and ALSO less of the
immature markers Bcas1/Enpp6). Question B1: is the drop specific to MOL or lineage-wide (every class, same arm contrast)? B2: how many MOL nuclei
carry zero UMI of all three genes (joint zeros)? B3: how confidently MOL are the nuclei (normalised MOL composite, and its margin over the best
other class), per arm? Descriptive; same nucleus-bootstrap caveat as step A. Run: python3 -I mol_per_nucleus_B.py <files dir> <out dir>"""
import json, sys
from pathlib import Path
import numpy as np
src = (Path(__file__).with_name("mol_per_nucleus.py")).read_text().split("res = {\"class_sizes\"")[0]
ns = {"__file__": __file__}; exec(src, ns)
ARMS, LAB, NAMES, counts, SC, scale, RNG = (ns[k] for k in ("ARMS", "LAB", "NAMES", "counts", "SC", "scale", "RNG"))
OUT = Path(sys.argv[2]); G = ["Plp1", "Mbp", "Mobp", "Cnp"]
res = {"B1_per_class_pooled_CPM_and_log2_KO_over_ctrl": {}}
def pooled(a, cls, g):
    sel = LAB[a] == NAMES.index(cls); return 1e6 * counts(a, g)[sel].sum() / ARMS[a][4][sel].sum()
for cls in NAMES:
    res["B1_per_class_pooled_CPM_and_log2_KO_over_ctrl"][cls] = {g: {"ctrl": round(float(pooled("ctrl", cls, g)), 1), "ko": round(float(pooled("ko", cls, g)), 1),
        "log2": round(float(np.log2((pooled("ko", cls, g) + 1e-9) / (pooled("ctrl", cls, g) + 1e-9))), 2)} for g in G}
mol = {a: LAB[a] == NAMES.index("MOL") for a in ARMS}
res["B2_joint_zero_MOL_nuclei"] = {}
for a in ARMS:
    z = np.ones(int(mol[a].sum()), bool)
    for g in G[:3]: z &= counts(a, g)[mol[a]] == 0
    res["B2_joint_zero_MOL_nuclei"][a] = {"n": int(mol[a].sum()), "zero_all_three": int(z.sum()), "fraction": round(float(z.mean()), 3)}
mi = NAMES.index("MOL"); res["B3_classifier_confidence_MOL_nuclei"] = {}
for a in ARMS:
    norm = (SC[a] / scale)[mol[a]]; mc = norm[:, mi]; other = np.delete(norm, mi, 1).max(1)
    res["B3_classifier_confidence_MOL_nuclei"][a] = {"MOL_score_median": round(float(np.median(mc)), 3), "IQR": [round(float(np.percentile(mc, 25)), 3), round(float(np.percentile(mc, 75)), 3)],
        "margin_over_best_other_median": round(float(np.median(mc - other)), 3), "margin_IQR": [round(float(np.percentile(mc - other, 25)), 3), round(float(np.percentile(mc - other, 75)), 3)],
        "best_other_class_counts": {NAMES[i if i < mi else i + 1]: int(c) for i, c in zip(*np.unique(np.delete(norm, mi, 1).argmax(1), return_counts=True))}}
(OUT / "results_B.json").write_text(json.dumps(res, indent=1) + "\n"); print(json.dumps(res, indent=0))
