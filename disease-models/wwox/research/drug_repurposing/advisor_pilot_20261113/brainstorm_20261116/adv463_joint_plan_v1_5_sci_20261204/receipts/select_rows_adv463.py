#!/usr/bin/env python3
"""ADV-463: choose the sharing rows to re-test by script (not by judgement).
A row is selected if any cell outside the comparison, re-test and counts_as columns names one of the
terms that this version changes. Reads v1.4 Table B only."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TB = os.path.join(os.path.dirname(os.path.dirname(HERE)), "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "TABLE_B_SHARING_V1_4.tsv")
TERMS = ["lysate", "undissected", "remainder", "right-hemisphere", "right hemisphere", "archive", "PQ3", "L9", "INT:",
         "nterference", "exon-deleted", "T4", "A1-INT", "D24", "D25", "D23", "L13"]
lines = open(TB, encoding="utf-8").read().rstrip("\n").split("\n")
hdr = lines[0].split("\t")
skip = {i for i, h in enumerate(hdr) if "re-test" in h or "comparison" in h or h.startswith("counts_as")}
sel = []
for ln in lines[1:]:
    c = ln.split("\t")
    hits = sorted({t for i, x in enumerate(c) if i not in skip for t in TERMS if t in x})
    if hits:
        sel.append(c[0])
        print(c[0], hits)
print("selected:", sel)
assert sel == ["SC14", "SC18", "SC21", "SC22", "SC23", "SC24"], sel
