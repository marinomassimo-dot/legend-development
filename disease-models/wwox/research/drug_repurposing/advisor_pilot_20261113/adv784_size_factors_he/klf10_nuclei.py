"""ADV-784 post hoc (HE): does the Klf10 / Gm29013 gain that carries the bulk composition shift show in the nuclei? Pooled CPM per class, KO against control, same assignment.
Run: python3 -I klf10_nuclei.py <files dir> <out dir>. Descriptive; one pool per genotype; Klf10 and Gm29013 were named after the bulk top-gainer list (outcome-selected)."""
import json, sys
from pathlib import Path
import numpy as np
FILES, OUT = sys.argv[1], Path(sys.argv[2]); here = Path(__file__).parent
srcp = here.parent / "adv782_mol_per_nucleus_he/mol_per_nucleus.py"
sys.argv = ["x", FILES, str(OUT)]; ns = {"__file__": str(srcp)}; exec(srcp.read_text().split('res = {"class_sizes"')[0], ns)
ARMS, LAB, NAMES, counts = ns["ARMS"], ns["LAB"], ns["NAMES"], ns["counts"]; res = {}
for g in ("Klf10", "Gm29013", "Fos", "Jun", "Egr1", "Actb"):
    res[g] = {}
    for k, c in enumerate(NAMES):
        s = {a: LAB[a] == k for a in ARMS}; cpm = {a: 1e6 * counts(a, g)[s[a]].sum() / ARMS[a][4][s[a]].sum() for a in ARMS}
        res[g][c] = {"ctrl_CPM": round(float(cpm["ctrl"]), 1), "ko_CPM": round(float(cpm["ko"]), 1), "UMI_ctrl": int(counts("ctrl", g)[s["ctrl"]].sum()), "UMI_ko": int(counts("ko", g)[s["ko"]].sum())}
    al = {a: 1e6 * counts(a, g)[LAB[a] >= 0].sum() / ARMS[a][4][LAB[a] >= 0].sum() for a in ARMS}; res[g]["ALL_assigned"] = {"ctrl_CPM": round(float(al["ctrl"]), 1), "ko_CPM": round(float(al["ko"]), 1)}
(OUT / "klf10_nuclei_results.json").write_text(json.dumps(res, indent=1) + "\n")
for g, v in res.items(): print(g, {c: (x["ctrl_CPM"], x["ko_CPM"]) for c, x in v.items() if c in ("exc", "astro", "ALL_assigned")})
