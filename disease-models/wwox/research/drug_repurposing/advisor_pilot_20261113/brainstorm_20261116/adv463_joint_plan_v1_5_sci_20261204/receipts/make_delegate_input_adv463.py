#!/usr/bin/env python3
"""ADV-463: build the blind-read input for one delegate: the partner index v3.4 (package copy with its Annex) and an
extract of the new sheet (Part B intro, B.2, Table C columns id / kind / status / who decides / decision)."""
import os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BS = os.path.dirname(OUT)
IDX = os.path.join(BS, "adv462_index_v3_4_pup_remainder_sci_20261204", "partner_package_index", "PARTNER_INDEX_V3_4_20261204.md")
SHEET = os.path.join(OUT, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_5_20261204.md")
TC = os.path.join(OUT, "TABLE_C_DECISIONS_V1_5.tsv")
D = os.path.join(OUT, "delegate_input")
os.makedirs(D, exist_ok=True)
shutil.copyfile(IDX, os.path.join(D, "1_PARTNER_INDEX_V3_4.md"))
s = open(SHEET, encoding="utf-8").read()
a = s.index("## Part B. One decision sheet")
b = s.index("### B.3 Vocabulary")
part = s[a:b]
rows = [l.split("\t") for l in open(TC, encoding="utf-8").read().rstrip("\n").split("\n")]
hdr = rows[0]
idx = [hdr.index(n) for n in ("id", "kind", "status", "who decides", "decision")]
tab = ["| " + " | ".join(hdr[i] for i in idx) + " |", "|" + "---|" * len(idx)]
for r in rows[1:]:
    tab.append("| " + " | ".join(r[i].replace("|", "/") for i in idx) + " |")
open(os.path.join(D, "2_SHEET_EXTRACT.md"), "w", encoding="utf-8").write(
    "# Extract of the sender's joint plan and decision sheet\n\n" + part + "\n\n## Table C (the decision table; five of its columns)\n\n" + "\n".join(tab) + "\n")
print("written", os.listdir(D))
