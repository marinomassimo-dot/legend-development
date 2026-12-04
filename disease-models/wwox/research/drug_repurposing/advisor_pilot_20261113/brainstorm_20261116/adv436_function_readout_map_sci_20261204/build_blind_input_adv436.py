"""Build the blind-reader input for ADV-436: the map minus its predictions table, plus verbatim cited lines.
Usage: python3 -I build_blind_input_adv436.py <worktree_root> <out_dir>
"""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
base = root / "disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv436_function_readout_map_sci_20261204"
text = (base / "MAP_FUNCTION_READOUTS_ADV436_SCI_20261204.md").read_text()
# drop section 2 (predictions scored): from "## 2. Predictions scored" up to "## 3."
text = re.sub(r"## 2\. Predictions scored.*?(?=## 3\. )", "", text, flags=re.S)
(out / "MAP_AS_GIVEN.md").write_text(text)

A = root / "disease-models/wwox/analysis"
spans = [
    ("c1q_wwox_mechanism_audit_20260921.md", 137, 170, "Hong 2009 (PMID 19484134) Y33R and dn-WOX1 audit"),
    ("missense_proteostasis_matrix_20260921.md", 25, 27, "rows 4-6 of the proteostasis matrix (P252A, P282A, PMID 27869163 dissociation)"),
    ("wwox_functional_readout_tractability_20260922.md", 35, 60, "verdict and four-way split (A1, GSK3-beta/Tau kinase inhibition)"),
    ("wwox_functional_readout_tractability_20260922.md", 95, 108, "scored inventory A1-A5"),
    ("wwox_sdr_function_per_molecule_census_20260921.md", 43, 66, "direct answer of the field census"),
    ("wwox_engagement_partner_adjudication_20260922.md", 14, 60, "partner adjudication verdict"),
]
buf = ["# Cited lines (verbatim from held files, by file and line range)\n"]
for fn, a, b, label in spans:
    lines = (A / fn).read_text().splitlines()
    buf.append(f"\n## {fn} lines {a}-{b} ({label})\n")
    buf.extend(lines[a - 1:b])
(out / "CITED_LINES.md").write_text("\n".join(buf) + "\n")
print("ok", len(text), sum(len(x) for x in buf))
