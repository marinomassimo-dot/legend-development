#!/usr/bin/env python3
"""ADV-465 debug of three check gates (python3 -I)."""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.abspath(os.path.join(HERE, "..", ".."))
F = os.path.abspath(os.path.join(HERE, ".."))
sheet = open(os.path.join(B, "adv463_joint_plan_v1_5_sci_20261204", "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_5_20261204.md"), encoding="utf8").read()
for s in ["138 / 184 / 230 / 276 / 322 / 368", "186 to 194", "278 to 286", "+81", "+135", "13 at k = 3, 19 at k = 5", "+24", "+40", "234 and 358"]:
    print(repr(s), s in sheet)
tcp = os.path.join(B, "adv463_joint_plan_v1_5_sci_20261204", "TABLE_C_DECISIONS_V1_5.tsv")
tc = open(tcp, encoding="utf8").read()
print("tableC 186 to 194", "186 to 194" in tc, "278 to 286" in tc)
pk = os.path.join(F, "partner_package_v2")
row = [l for l in open(os.path.join(pk, "PARTNER_INDEX_V3_5_20261204.md"), encoding="utf8") if l.startswith("| **Variant interference")][0]
print("19 per run (P47T)" in row, "186 to 194 conditions" in row, "278 to 286" in row)
brief = open(os.path.join(pk, "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md"), encoding="utf8").read()
print("brief 19 per run x k", "19 per run × k" in brief, "27 per run × k" in brief)
rows = {r["id"]: r for r in csv.DictReader(open(tcp, encoding="utf8"), delimiter="\t")}
c2 = open(os.path.join(pk, "PARTNER_INDEX_V3_5_20261204.md"), encoding="utf8").read()
tab = c2.split("## Annex to this page")[1]
for m in re.finditer(r"^\| ((?:D|L)\d+[ab]?) \| ([DI]) \| ([^|]*) \|", tab, flags=re.M):
    c, k, w = m.groups()
    a = w.split(",")[0].split(" (")[0].split(" or ")[0].strip()
    b = rows[c]["who decides"].split(",")[0].split(" (")[0].split(" or ")[0].strip()
    if a != b and not (a == "brief owners" and b.startswith("brief owner")):
        print("party", c, repr(a), repr(b))
