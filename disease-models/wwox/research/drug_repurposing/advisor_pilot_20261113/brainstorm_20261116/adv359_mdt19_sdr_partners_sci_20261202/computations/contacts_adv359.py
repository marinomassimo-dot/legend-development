#!/usr/bin/env python3
"""ADV-359: residue-level contacts between the Gln230 helix / Gly137 region and the mapped GSK-3beta docking segment, held AlphaFold monomer.
Usage: python3 -I contacts_adv359.py <repo_analysis_dir>   (reads held files only, no network)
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


def pairs(set_a, set_b, cutoff=4.5):
    res = {}
    for a in set_a:
        A = coords[resid == a]
        for b in set_b:
            if abs(a - b) <= 1:
                continue
            B = coords[resid == b]
            d = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)
            n = int((d < cutoff).sum())
            if n:
                res[f"{lab[a]}-{lab[b]}"] = (n, round(float(d.min()), 2))
    return res


out = {}
out["helix_226_237_vs_GID_388_412_pairs_lt_4.5A"] = pairs(range(226, 238), range(388, 413))
out["helix_226_237_vs_ERLIQ_402_406_pairs_lt_4.5A"] = pairs(range(226, 238), range(402, 407))
out["region_131_140_vs_GID_388_412_pairs_lt_4.5A"] = pairs(range(131, 141), range(388, 413))
out["Q230_vs_all_residue_contacts_lt_4.5A"] = pairs([230], [r for r in lab if r < 130 or r > 130], 4.5)
out["GID_388_407_vs_core_residue_contacts_lt_4.5A_count"] = len(pairs(range(388, 408), [r for r in lab if r < 380], 4.5))
# which residues of 388-407 contact which other residues (hydrophobic face), for L397, W398, L400, L404, I405
for r in (397, 398, 400, 404, 405):
    out[f"contacts_of_{lab[r]}"] = pairs([r], [x for x in lab if x < 380], 4.5)
print(json.dumps(out, indent=1))
