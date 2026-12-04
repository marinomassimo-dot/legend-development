#!/usr/bin/env python3
"""ADV-423: counts from cells_adv423.tsv (one source of truth). Reach rule fixed in the predictions
file: A and C count as reached; U and X do not. Sensitivity: A only.
Usage: python3 -I count_reach_adv423.py cells_adv423.tsv
"""
import csv
import sys

CLASSES = ["DEL", "NSN", "NSE", "FS", "SPL", "MWW", "MSD", "OTH"]
# cells that carry a held WWOX-deficient datum bearing on the line's premise, obtained in that allele class
# (allele carrier or patient material; mouse null and engineered null are NOT in-class for these columns)
IN_CLASS = {("L08", "MWW"), ("L11", "MWW"), ("L11", "MSD")}
ALLELE_DIRECTED = {"L09", "L10", "L11", "L12"}  # lines built around one allele class or a protein-retained class

rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
counted = [r for r in rows if r["counted"] == "yes"]

print("== per line reach (A or C) across 8 classes; A only; evidence level (3 own intervention in WWOX-deficient; 2 class in non-WWOX or target datum only; 1 mechanism or RNA only)")
for r in counted:
    codes = [r[c] for c in CLASSES]
    print(r["line"], "reach", sum(x in "AC" for x in codes), "A-only", codes.count("A"),
          "U", codes.count("U"), "X", codes.count("X"), "evid", r["evid_level"], "|", r["name"])

print("\n== per class: lines reached (A or C) / A only / lines coded U / lines coded X; of which allele-directed")
for c in CLASSES:
    reached = [r["line"] for r in counted if r[c] in ("A", "C")]
    a_only = [r["line"] for r in counted if r[c] == "A"]
    u = [r["line"] for r in counted if r[c] == "U"]
    x = [r["line"] for r in counted if r[c] == "X"]
    ad = [l for l in reached if l in ALLELE_DIRECTED]
    print(c, "reached", len(reached), "A-only", len(a_only), "U", len(u), "X", len(x), "allele-directed reached", len(ad), ad)

print("\n== E2 test: A or C cells in the seven non-deletion columns and how many carry in-class WWOX evidence")
non_null = [c for c in CLASSES if c != "DEL"]
cells = [(r["line"], c) for r in counted for c in non_null if r[c] in ("A", "C")]
inc = [x for x in cells if x in IN_CLASS]
print("cells", len(cells), "in-class", len(inc), "share %.3f" % (len(inc) / len(cells)), sorted(inc))
cells_all = [(r["line"], c) for r in counted for c in CLASSES if r[c] in ("A", "C")]
print("all 8 columns: cells", len(cells_all), "A only", sum(r[c] == "A" for r in counted for c in CLASSES), "C", sum(r[c] == "C" for r in counted for c in CLASSES))

print("\n== lines with reach >= 7 and their evidence level (rule for question b)")
for r in counted:
    reach = sum(r[c] in ("A", "C") for c in CLASSES)
    if reach >= 7:
        print(r["line"], reach, r["evid_level"], r["name"])

print("\n== lines coded A in every column (prediction 4)")
print([r["line"] for r in counted if all(r[c] == "A" for c in CLASSES)])
