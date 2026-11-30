#!/usr/bin/env python3
"""ADV-353: per-class nuclear values for Nr1h2, Nr1h3 and Abcg1 (and the six genes already tabulated, as a check).

Usage: python3 -B adv353_nuclei.py --geo DIR --out FILE
Reuses the loader and class rules of ADV-351 unchanged. One pool per arm: descriptive only.
"""
import argparse
import csv
import importlib.util
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "adv351_dismech_mdt11_sci_20261129", "adv351_reproduce.py")
spec = importlib.util.spec_from_file_location("adv351", SRC)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

GENES = "Nr1h2 Nr1h3 Abcg1 Cyp46a1 Apoe Abca1 Ldlr Srebf2 Myrf".split()
CLASSES = ["excitatory", "dentate_granule", "inhibitory", "astrocyte", "OPC", "COP_NFOL", "oligodendrocyte", "microglia"]

ap = argparse.ArgumentParser()
ap.add_argument("--geo", required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()

nu = base.Nuclei(a.geo)
rows = []
for rule, lab in (("R1", nu.assign_r1()), ("R2", nu.assign_r2())):
    for cls in CLASSES:
        for g in GENES:
            x = nu.row(g)
            out = [rule, cls, g]
            vals = []
            for arm in (0, 1):
                m = (lab == cls) & (nu.arm == arm)
                vals.append((int(m.sum()), float((x[m] > 0).mean()), float(x[m].mean())))
            out += [vals[0][0], vals[1][0], f"{vals[0][1]:.3f}", f"{vals[1][1]:.3f}", f"{vals[1][1] - vals[0][1]:+.3f}",
                    f"{vals[0][2]:.4f}", f"{vals[1][2]:.4f}"]
            rows.append(out)
with open(a.out, "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow(["rule", "class", "gene", "ctrl_nuclei", "ko_nuclei", "det_ctrl", "det_ko", "det_diff",
                "mean_log1p_cp10k_ctrl", "mean_log1p_cp10k_ko"])
    w.writerows(rows)
