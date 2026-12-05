"""ADV-490: which card group would a checkpoint sentence get? Uses the generator's own regexes; edits nothing.
Usage: python3 -I group_regex_check.py   (run from the repository root)"""
import sys
sys.path.insert(0, "framework/scripts")
import repurposing_compound_analyses as g

CANDIDATES = [
    "Stays a conditional Tau-reduction control for the GSK3β–Tau branch.",
    "Stays a conditional Tau-reduction comparator for the GSK3β–Tau branch.",
    "Retain as a conditional Tau-reduction control for the GSK3β–Tau branch.",
    "Retain as a conditional Tau-reduction comparator for the GSK3β–Tau branch.",
    "Diranersen (reviewed, integrated 2026-12-05). Limited, conditional Tau-reduction control; no promotion.",
]
for s in CANDIDATES:
    retained = bool(g.RETAINED_COMPARISON.search(s))
    parked = bool(g.PARKED_OR_DEFERRED.search(s))
    group = "comparison (Targeted comparison)" if retained else ("deferred" if parked else "unranked (Assessment available)")
    print(f"{group:36s} <- {s}")
