"""ADV-563 POST HOC (not in the pre-registration): two checks added after the ladder was read.

usage: python3 -I posthoc_depth_and_excitatory_split.py <dir with GSE158684_*_filtered_* files> <out.tsv>
(1) Pvalb-positive fraction in each arm for three nucleus universes: all nuclei, nuclei with any GABA-gene UMI
    (Gad1, Gad2 or Slc32a1), split by presence of an excitatory-marker UMI (Slc17a7+Camk2a+Satb2).
(2) The same fractions inside pooled total-UMI terciles (edges from both arms together), for the permissive
    inhibitory definition G1 (Gad1 >= 1), G2 (Gad2 >= 1) and S1 (sum >= 1), to see whether depth explains the sign.
One pool per arm; no test.
"""
import gzip
import sys
from pathlib import Path

import numpy as np

src, out = Path(sys.argv[1]), Path(sys.argv[2])
want = {"Gad1", "Gad2", "Slc32a1", "Slc17a7", "Camk2a", "Satb2", "Pvalb", "Sst"}
A = {}
for arm in ("ctrl", "ko"):
    p = str(src / f"GSE158684_{arm}_filtered_")
    with gzip.open(p + "features.tsv.gz", "rt") as f:
        idx = {}
        for i, r in enumerate(f, 1):
            g = r.split("\t")[1]
            if g in want and g not in idx.values():
                idx[i] = g
    with gzip.open(p + "matrix.mtx.gz", "rt") as f:
        n = int(next(r for r in f if not r.startswith("%")).split()[1])
        m = np.fromstring(f.read(), dtype=np.int64, sep=" ").reshape(-1, 3)
    lib = np.bincount(m[:, 1] - 1, weights=m[:, 2], minlength=n)
    g = {nm: np.bincount(m[m[:, 0] == i][:, 1] - 1, weights=m[m[:, 0] == i][:, 2], minlength=n) for i, nm in idx.items()}
    A[arm] = (n, lib, g)

edges = np.percentile(np.concatenate([A[a][1] for a in A]), [100 / 3, 200 / 3])
rows = [["universe", "stratum", "ctrl_n", "ctrl_pv_pos", "ctrl_pv_frac", "ko_n", "ko_pv_pos", "ko_pv_frac", "ko_over_ctrl", "ctrl_sst_frac", "ko_sst_frac"]]


def add(universe, stratum, masks):
    r = [universe, stratum]
    fr = {}
    for arm in ("ctrl", "ko"):
        n, lib, g = A[arm]
        mk = masks[arm]
        k = int(mk.sum())
        pv = int((g["Pvalb"][mk] > 0).sum())
        ss = int((g["Sst"][mk] > 0).sum())
        fr[arm] = (pv / k if k else float("nan"), ss / k if k else float("nan"))
        r += [k, pv, round(pv / k, 4) if k else ""]
    r += [round(fr["ko"][0] / fr["ctrl"][0], 3) if fr["ctrl"][0] else "", round(fr["ctrl"][1], 4), round(fr["ko"][1], 4)]
    rows.append(r)


def mk(arm, kind):
    n, lib, g = A[arm]
    gaba = g["Gad1"] + g["Gad2"] + g["Slc32a1"]
    e = g["Slc17a7"] + g["Camk2a"] + g["Satb2"]
    return {"all": np.ones(n, bool), "gaba_any": gaba >= 1, "gaba_any_E0": (gaba >= 1) & (e == 0),
            "gaba_any_Epos": (gaba >= 1) & (e > 0), "no_gaba": gaba == 0,
            "G1": g["Gad1"] >= 1, "G2": g["Gad2"] >= 1, "S1": gaba >= 1}[kind]


for kind in ("all", "gaba_any", "gaba_any_E0", "gaba_any_Epos", "no_gaba"):
    add(kind, "all depths", {a: mk(a, kind) for a in A})
for kind in ("G1", "G2", "S1"):
    for lab, lo, hi in (("T1_low", -1, edges[0]), ("T2_mid", edges[0], edges[1]), ("T3_high", edges[1], 1e12)):
        add(kind, f"{lab} (pooled total-UMI tercile)", {a: mk(a, kind) & (A[a][1] > lo) & (A[a][1] <= hi) for a in A})
rows.append(["tercile_edges_total_UMI", f"{edges[0]:.0f}_and_{edges[1]:.0f}"] + [""] * 9)
out.write_text("\n".join("\t".join(str(x) for x in r) for r in rows) + "\n")
print(out.read_text())
