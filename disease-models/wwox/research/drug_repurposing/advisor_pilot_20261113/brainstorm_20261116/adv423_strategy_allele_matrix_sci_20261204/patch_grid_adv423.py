#!/usr/bin/env python3
"""Regenerates the grid rows of the matrix file from cells_adv423.tsv so the grid and the counts cannot drift.
Run from the folder of the matrix: python3 -I patch_grid_adv423.py
"""
import csv

CL = ["DEL", "NSN", "NSE", "FS", "SPL", "MWW", "MSD", "OTH"]
short = {
    "L01": "L01 RNA readout c.410G>A (diagnostic)",
    "L02": "L02 gene replacement",
    "L03": "L03 AMPAR antagonist, seizure arm",
    "L04": "L04 AMPAR antagonist, myelination arm",
    "L05": "L05 NMDAR pore blocker and GluN2B NAM",
    "L06": "L06 lithium and ethosuximide",
    "L07": "L07 GSK-3beta normalisation",
    "L08": "L08 sterol and 24S-HC add-back",
    "L09": "L09 stop-codon levers",
    "L10": "L10 splice-switching antisense",
    "L11": "L11 chaperone and proteostasis",
    "L12": "L12 Src-family arm",
}
rows = list(csv.DictReader(open("cells_adv423.tsv"), delimiter="\t"))
lines = []
for r in rows:
    reach = "(not counted)" if r["counted"] == "no" else str(sum(r[c] in ("A", "C") for c in CL))
    lines.append("| " + short[r["line"]] + " | " + " | ".join(r[c] for c in CL) + " | " + r["ANY"] + " | " + reach + " | " + r["evid_level"] + " |")
m = open("MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md", encoding="utf-8").read().split("\n")
first = next(i for i, l in enumerate(m) if l.startswith("| L01 "))
last = next(i for i, l in enumerate(m) if l.startswith("| L12 "))
assert last - first + 1 == len(lines)
m[first:last + 1] = lines
open("MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md", "w", encoding="utf-8").write("\n".join(m))
print("grid regenerated:", len(lines), "rows")
