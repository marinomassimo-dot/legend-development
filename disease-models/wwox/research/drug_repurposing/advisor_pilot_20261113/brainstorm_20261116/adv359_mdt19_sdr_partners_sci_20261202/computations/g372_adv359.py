#!/usr/bin/env python3
"""ADV-359: where does Gly372 (held design allele G372R, exon 9) sit relative to the docking helix 388-407 and the Gln230 platform?
Usage: python3 -I g372_adv359.py <repo_analysis_dir>   (held files only, no network)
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
three = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
         "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
lab = {int(r): three[resname[resid == r][0]] + str(int(r)) for r in sorted(set(resid.tolist()))}
areas = rc.shrake_rupley(coords, elems, 500)
rel = {int(r): float(areas[resid == r].sum() / rc.MAX_ASA[resname[resid == r][0]]) for r in sorted(set(resid.tolist()))}


def mind(lo_a, hi_a, lo_b, hi_b):
    A = coords[(resid >= lo_a) & (resid <= hi_a)]
    B = coords[(resid >= lo_b) & (resid <= hi_b)]
    return round(float(np.linalg.norm(A[:, None] - B[None], axis=2).min()), 2)


out = {"G372_rel": round(rel[372], 3), "G372_to_GID_388_407": mind(372, 372, 388, 407), "G372_to_Q230": mind(372, 372, 230, 230),
       "G372_to_platform_226_237": mind(372, 372, 226, 237), "G372_to_G137": mind(372, 372, 137, 137)}
near = []
for r in sorted(lab):
    if abs(r - 372) <= 1:
        continue
    d = float(np.linalg.norm(coords[resid == 372][:, None] - coords[resid == r][None], axis=2).min())
    if d < 4.5:
        near.append((lab[r], round(d, 2)))
out["residues_within_4.5A_of_G372"] = near
print(json.dumps(out, indent=1))
