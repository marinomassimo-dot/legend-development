"""ADV-349: aggregate recount, from IT's held I2 extraction (exposures.tsv, 170 exposure rows), of rows naming
phenobarbital, clobazam, nitrazepam, other benzodiazepines or vigabatrin. Aggregates only: no per-child row is printed.
Run from the repository root: python3 -I <this file>"""
import csv
import collections
import re

P = "disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/it_i2_semiology_20261116/extraction_v1/exposures.tsv"
rows = list(csv.DictReader(open(P), delimiter="\t"))
print("rows", len(rows), "children (label+report) ", len({(r["report_id"], r["child_label_as_printed"]) for r in rows}))
groups = {
    "phenobarbital": r"phenobarb|fenobarb|\bPB\b",
    "clobazam": r"clobazam|\bCLB\b",
    "nitrazepam": r"nitrazepam|\bNZ\b|\bNTZ\b",
    "other benzodiazepine": r"clonazepam|diazepam|midazolam|lorazepam|clorazepate|benzodiazepine|\bCZP\b|\bCNZ\b",
    "vigabatrin": r"vigabatrin|\bVGB\b",
}
print("mechanism_class values:", dict(collections.Counter(r["mechanism_class"] for r in rows)))
for g, pat in groups.items():
    sel = [r for r in rows if re.search(pat, r["agent_as_printed"], re.I)]
    oc = collections.Counter(r["seizure_outcome"] for r in sel)
    wo = collections.Counter(r["worsening_statement"] for r in sel)
    at = collections.Counter(r["attribution"] for r in sel)
    kids = {(r["report_id"], r["child_label_as_printed"]) for r in sel}
    print("\n" + g, "rows", len(sel), "children(label+report)", len(kids))
    print("  seizure_outcome", dict(oc))
    print("  worsening_statement", dict(wo))
    print("  attribution", dict(at))
