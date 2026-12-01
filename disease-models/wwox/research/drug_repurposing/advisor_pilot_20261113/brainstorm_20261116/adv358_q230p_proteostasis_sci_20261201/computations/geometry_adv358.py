#!/usr/bin/env python3
"""ADV-358 geometry checks on the held AlphaFold file (monomer v2.0 header; UniProt Q9NZC7).

Uses the repository's own residue_context.py functions (parse_pdb, shrake_rupley).
Reads only held files; no network. Output: JSON to stdout.
Usage: python3 -I geometry_adv358.py <repo_analysis_dir>
"""
import importlib.util
import json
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
rel = {}
name3 = {}
for r in res_list:
    m = resid == r
    n = resname[m][0]
    name3[r] = n
    rel[r] = float(areas[m].sum() / rc.MAX_ASA[n])

out = {"n_residues": len(res_list)}
for r in (137, 230, 252, 282):
    out[f"rel_{name3[r]}{r}"] = round(rel[r], 4)

sdr = [r for r in res_list if 100 <= r <= 414]
out["sdr_100_414_n"] = len(sdr)
for thr in (0.0, 0.005, 0.01, 0.02):
    out[f"n_rel_le_{thr}"] = sum(1 for r in sdr if rel[r] <= thr + 1e-12)
zeros = [r for r in sdr if rel[r] <= 1e-12]
out["residues_rel_eq_0"] = [f"{name3[r]}{r}" for r in zeros]
# percentile as the report defines it (share of SDR residues with accessibility below Q230's)
out["share_sdr_residues_strictly_below_Q230"] = round(sum(1 for r in sdr if rel[r] < rel[230]) / len(sdr), 4)
out["rank_by_rel_order_Q230_tie_group"] = [1 + sum(1 for r in sdr if rel[r] < rel[230]), sum(1 for r in sdr if rel[r] <= rel[230])]

# WW1 (16-49) to SDR (125-414) closest heavy-atom distance; WW2 (57-90)
def mind(a_lo, a_hi, b_lo, b_hi):
    A = coords[(resid >= a_lo) & (resid <= a_hi)]
    B = coords[(resid >= b_lo) & (resid <= b_hi)]
    d = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)
    i, j = np.unravel_index(d.argmin(), d.shape)
    return round(float(d.min()), 2)

out["min_heavy_atom_dist_WW1_16_49_to_125_414"] = mind(16, 49, 125, 414)
out["min_heavy_atom_dist_WW1_16_49_to_100_414"] = mind(16, 49, 100, 414)
out["min_heavy_atom_dist_WW2_57_90_to_125_414"] = mind(57, 90, 125, 414)
out["min_heavy_atom_dist_WW1_to_WW2"] = mind(16, 49, 57, 90)
mask_link = (resid >= 91) & (resid <= 124)
out["mean_pLDDT_linker_91_124"] = round(float(bfac[mask_link].mean()), 1)
out["mean_pLDDT_100_414"] = round(float(bfac[(resid >= 100)].mean()), 1)
out["mean_pLDDT_125_414"] = round(float(bfac[(resid >= 125)].mean()), 1)

# contact-number definitions around Gln230
def contacts_side_chain(r, cutoff):
    m = resid == r
    sc = m & ~np.isin(atomname, ["N", "C", "O", "CA"])
    A = coords[sc]
    if len(A) == 0:  # glycine: use CA as the only side-chain-like atom
        A = coords[m & (atomname == "CA")]
    other = coords[~m]
    d = np.linalg.norm(A[:, None, :] - other[None, :, :], axis=2)
    return int(((d.min(axis=0)) < cutoff).sum())

def within_cb(r, cutoff):
    m = resid == r
    an = "CA" if name3[r] == "GLY" else "CB"
    c = coords[m & (atomname == an)][0]
    d = np.linalg.norm(coords - c, axis=1)
    return int(((d < cutoff) & (resid != r)).sum())

defs = {
    "sidechain_4.5A_other_residue_atoms": lambda r: contacts_side_chain(r, 4.5),
    "heavy_atoms_within_8A_of_CB": lambda r: within_cb(r, 8.0),
    "heavy_atoms_within_10A_of_CB": lambda r: within_cb(r, 10.0),
}
for dn, fn in defs.items():
    vals = {r: fn(r) for r in sdr}
    v = vals[230]
    out[f"contact_{dn}_Q230"] = v
    out[f"contact_{dn}_Q230_percentile_in_SDR"] = round(100 * sum(1 for x in vals.values() if x < v) / len(vals), 1)
    if dn.startswith("sidechain"):
        out["residues_with_sidechain_4.5A_count_27"] = [f"{name3[r]}{r}" for r in sdr if vals[r] == 27][:10]

# distances Q230 to catalytic Tyr293 (OH) and to NAD motif residues
def atom(r, an):
    m = (resid == r) & (atomname == an)
    return coords[m][0]

out["Q230_OE1_to_T221_OG1"] = round(float(np.linalg.norm(atom(230, "OE1") - atom(221, "OG1"))), 2)
out["Q230_NE2_to_D223_OD2"] = round(float(np.linalg.norm(atom(230, "NE2") - atom(223, "OD2"))), 2)
out["Q230_CA_to_Y293_OH"] = round(float(np.linalg.norm(atom(230, "CA") - atom(293, "OH"))), 2)
sc230 = coords[(resid == 230) & ~np.isin(atomname, ["N", "C", "O", "CA"])]
oh = atom(293, "OH")
out["Q230_nearest_sidechain_atom_to_Y293_OH"] = round(float(np.linalg.norm(sc230 - oh, axis=1).min()), 2)
motif = coords[(resid >= 131) & (resid <= 137)]
out["Q230_CA_to_motif_131_137_nearest_atom"] = round(float(np.linalg.norm(motif - atom(230, "CA"), axis=1).min()), 2)
out["Q230_sidechain_to_motif_131_137_nearest_atom"] = round(float(np.linalg.norm(motif[:, None, :] - sc230[None, :, :], axis=2).min()), 2)
out["P282_nearest_atom_to_Y287"] = round(float(np.linalg.norm(coords[(resid == 282)][:, None, :] - coords[(resid == 287)][None, :, :], axis=2).min()), 2)

# ThermoMPNN held table: X->P at each position
import csv
rows = list(csv.DictReader(open(base / "data" / "WWOX_ThermoMPNN_saturation.csv")))
pro = [(int(r["position"]) + 1, r["wildtype"], float(r["ddG_pred"])) for r in rows if r["mutation"] == "P"]
pro_nonP = [x for x in pro if x[1] != "P"]
pro_nonP.sort(key=lambda x: -x[2])
rank = [i + 1 for i, x in enumerate(pro_nonP) if x[0] == 230]
out["thermompnn_Xto_P_n_positions"] = len(pro_nonP)
out["thermompnn_Q230P_ddG_pred"] = [x[2] for x in pro_nonP if x[0] == 230]
out["thermompnn_Q230P_rank_among_nonP_positions_by_ddG_desc"] = rank
out["thermompnn_sign_convention_note"] = "held table; the sign convention of ddG_pred is not asserted here; rank computed in both directions"
asc = sorted(pro_nonP, key=lambda x: x[2])
out["thermompnn_Q230P_rank_ascending"] = [i + 1 for i, x in enumerate(asc) if x[0] == 230]
out["thermompnn_wildtype_check_pos230"] = [x[1] for x in pro_nonP if x[0] == 230]
print(json.dumps(out, indent=1))
