#!/usr/bin/env python3
"""ADV-358 follow-up geometry on the held AlphaFold file: which residues make the WW2-to-SDR approach,
and alternative definitions for the report's Gln230 distances. Held file only; no network.
Usage: python3 -I geometry2_adv358.py <repo_analysis_dir>
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

base = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("rc", base / "scripts" / "residue_context.py")
rc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rc)
coords, elems, resid, resname, atomname, bfac = rc.parse_pdb(str(base / "data" / "WWOX_Q9NZC7_AlphaFold.pdb"))


def pair_min(a_lo, a_hi, b_lo, b_hi, top=5):
    ia = np.where((resid >= a_lo) & (resid <= a_hi))[0]
    ib = np.where((resid >= b_lo) & (resid <= b_hi))[0]
    d = np.linalg.norm(coords[ia][:, None, :] - coords[ib][None, :, :], axis=2)
    order = np.dstack(np.unravel_index(np.argsort(d, axis=None), d.shape))[0][:200]
    seen, res = set(), []
    for i, j in order:
        key = (resid[ia[i]], resid[ib[j]])
        if key in seen:
            continue
        seen.add(key)
        res.append((f"{resname[ia[i]]}{resid[ia[i]]}:{atomname[ia[i]]}", f"{resname[ib[j]]}{resid[ib[j]]}:{atomname[ib[j]]}", round(float(d[i, j]), 2)))
        if len(res) >= top:
            break
    return res


print("WW2 57-90 vs 125-414:", pair_min(57, 90, 125, 414))
print("WW2 57-90 vs residues 91-124 linker:", pair_min(57, 90, 91, 124, 3))
print("WW1 16-49 vs 100-124 (the report's SDR starts at 100):", pair_min(16, 49, 100, 124))
n_ww2 = int((np.linalg.norm(coords[(resid >= 57) & (resid <= 90)][:, None, :] - coords[(resid >= 125)][None, :, :], axis=2) < 4.5).sum())
print("WW2-to-(125-414) heavy-atom pairs within 4.5 A:", n_ww2)
n_ww1 = int((np.linalg.norm(coords[(resid >= 16) & (resid <= 49)][:, None, :] - coords[(resid >= 100)][None, :, :], axis=2) < 4.5).sum())
print("WW1-to-(100-414) heavy-atom pairs within 4.5 A:", n_ww1)

# Gln230 distances under alternative definitions
def xyz(r, an):
    return coords[(resid == r) & (atomname == an)][0]


ca = xyz(230, "CA")
cb = xyz(230, "CB")
cd = xyz(230, "CD")
for name, pt in (("CA", ca), ("CB", cb), ("CD", cd)):
    print(f"Q230 {name} to Y293 OH: {np.linalg.norm(pt - xyz(293, 'OH')):.2f}; to Y293 CA: {np.linalg.norm(pt - xyz(293, 'CA')):.2f}")
motif_ids = list(range(131, 138)) + [260]
cent = coords[np.isin(resid, motif_ids) & (atomname == "CA")].mean(axis=0)
print("Q230 CA to CA-centroid of residues 131-137 + 260: %.2f" % np.linalg.norm(ca - cent))
cent_all = coords[np.isin(resid, motif_ids)].mean(axis=0)
print("Q230 CA to all-atom centroid of residues 131-137 + 260: %.2f" % np.linalg.norm(ca - cent_all))
m = np.isin(resid, motif_ids)
print("Q230 nearest atom (any) to residues 131-137 + 260 any atom: %.2f" % np.linalg.norm(coords[resid == 230][:, None, :] - coords[m][None, :, :], axis=2).min())
for r in (260,):
    print(f"Q230 any atom to residue {r} any atom: %.2f" % np.linalg.norm(coords[resid == 230][:, None, :] - coords[resid == r][None, :, :], axis=2).min())
d_any = np.linalg.norm(coords[resid == 230][:, None, :] - coords[resid == 293][None, :, :], axis=2)
print("Q230 any atom to Y293 any atom (nearest): %.2f" % d_any.min())
sc = ~np.isin(atomname, ["N", "C", "O", "CA"])
d_sc = np.linalg.norm(coords[(resid == 230) & sc][:, None, :] - coords[(resid == 293) & sc][None, :, :], axis=2)
print("Q230 side chain to Y293 side chain (nearest): %.2f" % d_sc.min())
# linker WW2 boundary, SDR box of 41124647 Fig 1D is 125-262: P282 outside; P252 inside
print("Residue identities:", {r: resname[resid == r][0] for r in (221, 223, 230, 252, 282, 287, 293, 137)})
