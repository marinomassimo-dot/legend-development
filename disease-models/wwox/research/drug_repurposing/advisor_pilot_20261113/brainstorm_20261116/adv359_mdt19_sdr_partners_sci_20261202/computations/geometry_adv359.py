#!/usr/bin/env python3
"""ADV-359 geometry and sequence checks on the held AlphaFold file (monomer; UniProt Q9NZC7).

Reuses the repository's residue_context.py (parse_pdb, shrake_rupley, MAX_ASA). Reads held files only; no network.
Usage: python3 -I geometry_adv359.py <repo_analysis_dir>
"""
import importlib.util
import json
import random
import re
import sys
from pathlib import Path

import numpy as np

base = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("rc", base / "scripts" / "residue_context.py")
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)

coords, elems, resid, resname, atomname, bfac = rc.parse_pdb(str(base / "data" / "WWOX_Q9NZC7_AlphaFold.pdb"))
areas = rc.shrake_rupley(coords, elems, 500)
res_list = sorted(set(resid.tolist()))
rel, name3, sasa = {}, {}, {}
for r in res_list:
    m = resid == r
    name3[r] = resname[m][0]
    sasa[r] = float(areas[m].sum())
    rel[r] = sasa[r] / rc.MAX_ASA[name3[r]]
three = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
         "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
seq = "".join(three[name3[r]] for r in res_list)
out = {"n_residues": len(res_list), "sequence": seq}


def atoms_of(lo, hi, side_only=False):
    m = (resid >= lo) & (resid <= hi)
    if side_only:
        m &= ~np.isin(atomname, ["N", "CA", "C", "O"])
    return coords[m]


def mind(A, B):
    d = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)
    return round(float(d.min()), 2)


segs = {"GID_388_407": (388, 407), "GID_388_412": (388, 412), "L296_320": (296, 320), "report_L234_248": (234, 248)}
sites = {"G137": 137, "Q230": 230}
# 1. per-residue burial and pLDDT of the mapped segments
for k, (lo, hi) in segs.items():
    out[f"{k}_seq"] = seq[lo - 1:hi]
    out[f"{k}_rel"] = {f"{seq[r-1]}{r}": round(rel[r], 3) for r in range(lo, hi + 1)}
    out[f"{k}_mean_pLDDT"] = round(float(bfac[(resid >= lo) & (resid <= hi)].mean()), 1)
    out[f"{k}_n_exposed_gt_0.25"] = sum(1 for r in range(lo, hi + 1) if rel[r] > 0.25)
    out[f"{k}_n_residues"] = hi - lo + 1
out["L404_rel"] = round(rel[404], 3)
out["L311_rel"] = round(rel[311], 3)

# 2. distances from the two sites to each segment (any atom / side-chain atoms of the site)
for sname, s in sites.items():
    for k, (lo, hi) in segs.items():
        out[f"dist_{sname}_any_atom_to_{k}"] = mind(atoms_of(s, s), atoms_of(lo, hi))
        out[f"dist_{sname}_CA_to_{k}"] = mind(coords[(resid == s) & (atomname == "CA")], atoms_of(lo, hi))
# residues of each segment within 8 A (any atom) of Q230 / G137 (any atom)
for sname, s in sites.items():
    S = atoms_of(s, s)
    for k, (lo, hi) in segs.items():
        near = []
        for r in range(lo, hi + 1):
            if mind(S, atoms_of(r, r)) <= 8.0:
                near.append(f"{seq[r-1]}{r}")
        out[f"residues_of_{k}_within_8A_of_{sname}"] = near

# 3. the report's coupled exposed surface definition: residues with any atom within 8 A of the variant residue that have RSA>0.25
for sname, s in sites.items():
    S = atoms_of(s, s)
    coupled = [r for r in res_list if abs(r - s) > 1 and mind(S, atoms_of(r, r)) <= 8.0 and rel[r] > 0.25 and 110 <= r <= 414]
    out[f"coupled_exposed_{sname}"] = {
        "residues": [f"{seq[r-1]}{r}" for r in coupled],
        "n": len(coupled),
        "sum_sasa_A2": round(sum(sasa[r] for r in coupled), 1),
        "overlap_GID_388_407": [f"{seq[r-1]}{r}" for r in coupled if 388 <= r <= 407],
        "overlap_L296_320": [f"{seq[r-1]}{r}" for r in coupled if 296 <= r <= 320],
        "overlap_report_L234_248": [f"{seq[r-1]}{r}" for r in coupled if 234 <= r <= 248],
    }
sdr_total = sum(sasa[r] for r in res_list if 110 <= r <= 414)
out["total_SDR_110_414_sasa_A2_sampled"] = round(sdr_total, 1)

# 4. exposed surface of the mapped segments (area) and share of SDR surface
for k, (lo, hi) in segs.items():
    out[f"{k}_sasa_A2"] = round(sum(sasa[r] for r in range(lo, hi + 1)), 1)

# 5. segment distances to cofactor loop (131-137) and WW2, and to the C terminus
out["dist_GID388_407_to_loop131_137"] = mind(atoms_of(388, 407), atoms_of(131, 137))
out["dist_GID388_407_to_WW2_57_90"] = mind(atoms_of(388, 407), atoms_of(57, 90))
out["dist_GID388_407_to_Y293_K297"] = mind(atoms_of(388, 407), np.vstack([atoms_of(293, 293), atoms_of(297, 297)]))
out["dist_L404_to_Q230"] = mind(atoms_of(404, 404), atoms_of(230, 230))
out["dist_L404_to_G137"] = mind(atoms_of(404, 404), atoms_of(137, 137))

# 6. burial ties in the SDR (report: Gln230 the single most buried, 0th percentile)
sdr = [r for r in res_list if 100 <= r <= 414]
zeros = [r for r in sdr if rel[r] <= 1e-12]
out["SDR_100_414_n"] = len(sdr)
out["SDR_n_rel_eq_0"] = len(zeros)
out["G137_rel"] = round(rel[137], 4)
out["Q230_rel"] = round(rel[230], 4)

# 7. glycines: count and virtual CB clash (idealised geometry from N, CA, C), same construction for every glycine
gly = [r for r in res_list if name3[r] == "GLY"]
out["n_glycines"] = len(gly)


def virtual_cb(r):
    N = coords[(resid == r) & (atomname == "N")][0]
    CA = coords[(resid == r) & (atomname == "CA")][0]
    C = coords[(resid == r) & (atomname == "C")][0]
    b = CA - N
    c = C - CA
    a = np.cross(b, c)
    return -0.58273431 * a + 0.56802827 * b - 0.54067466 * c + CA


cb_stats = []
for r in gly:
    cb = virtual_cb(r)
    m = np.abs(resid - r) > 1  # exclude i-1, i, i+1
    d = np.linalg.norm(coords[m] - cb, axis=1)
    cb_stats.append((r, float(d.min()), int((d < 4.5).sum()), int((d < 6.0).sum())))
cb_stats.sort(key=lambda t: (-t[2], t[1]))
out["gly_by_crowding_n_lt_4.5A_desc"] = [(f"G{r}", round(mn, 2), n45, n60) for r, mn, n45, n60 in cb_stats[:6]]
rank = [i + 1 for i, t in enumerate(cb_stats) if t[0] == 137][0]
out["G137_rank_by_atoms_lt_4.5A"] = rank
out["G137_virtual_CB_min_dist"] = round([t for t in cb_stats if t[0] == 137][0][1], 2)
rank_min = 1 + sum(1 for t in cb_stats if t[1] < [x for x in cb_stats if x[0] == 137][0][1])
out["G137_rank_by_min_dist_asc"] = rank_min

# 8. sequence scans: [LP]PxY in WWOX; PY-like (PPxY, PxxY near Y287); Axin-like GID consensus F/L-xxx-L/I/V-x-R-L-E scan with shuffle control
out["LPxY_in_WWOX"] = [(m.start() + 1, m.group()) for m in re.finditer(r"(?=([LP]P.Y))", seq)] if False else [(m.start(1) + 1, m.group(1)) for m in re.finditer(r"(?=([LP]P.Y))", seq)]
out["window_Y287"] = seq[276:296]
out["PPxY_or_PY_strict"] = [(m.start(1) + 1, m.group(1)) for m in re.finditer(r"(?=(PP.Y|P.{0,2}Y))", seq) if m.start(1) + 1 in range(270, 300)]


def gid_score(w):
    # 7 positions of the report-style degenerate scan: F/L, x, x, x, L/I/V, x, R, L, E -> score matches at F/L(0), L/I/V(4), R(6), L(7), E(8)
    pat = [("FL", 0), ("LIV", 4), ("R", 6), ("L", 7), ("E", 8)]
    return sum(1 for aa, i in pat if w[i] in aa)


def best_windows(s, n=9):
    sc = [(gid_score(s[i:i + n]), i + 1) for i in range(len(s) - n + 1)]
    mx = max(x[0] for x in sc)
    return mx, [i for v, i in sc if v == mx]


mx, pos = best_windows(seq)
out["GID_5pos_scan_best_in_WWOX"] = {"score_of_5": mx, "n_positions": len(pos), "positions": pos[:12]}
random.seed(359)
shuf = []
for _ in range(1000):
    l = list(seq)
    random.shuffle(l)
    shuf.append(best_windows("".join(l))[0])
out["GID_5pos_scan_shuffle_best_dist"] = {str(k): shuf.count(k) for k in sorted(set(shuf))}
out["GID_scores_at_known_segments"] = {k: [(i, gid_score(seq[i - 1:i + 8])) for i in range(lo, hi - 7)] for k, (lo, hi) in {"388_412": (388, 412), "296_320": (296, 320), "234_248": (234, 248)}.items()}
print(json.dumps(out, indent=1))
