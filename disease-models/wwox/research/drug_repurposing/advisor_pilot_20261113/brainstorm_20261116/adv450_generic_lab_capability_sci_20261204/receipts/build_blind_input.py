#!/usr/bin/env python3
"""ADV-450: build the blind reader's input folder.

Usage: python3 -I build_blind_input.py
Writes delegate_blind/input/NEW_TABLES.md (header, sections 1 to 4 and 8 of the map: the new tables and
their limits; not the held-check, prediction scoring, offer or validation sections), a byte-identical copy
NEW_TABLES_AS_READ_FIRST_VERSION.md, and CITED_LINES.md (the sentences the string screen returned for each
cited PMC id, the WWOX abstracts and the B-pool string scan), from receipts already in this folder.
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "delegate_blind", "input")
os.makedirs(OUT, exist_ok=True)

text = open(os.path.join(ROOT, "MAP_GENERIC_CAPABILITY_ADV450_20261204.md"), encoding="utf-8").read()
parts = re.split(r"(?m)^(?=## )", text)
keep = [p for p in parts if p.startswith("# ") or p.startswith(("## 1.", "## 2.", "## 3.", "## 4.", "## 8."))]
body = "".join(keep)
for name in ("NEW_TABLES.md", "NEW_TABLES_AS_READ_FIRST_VERSION.md"):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(body)

WANT = {
    "screen_A_20261204.tsv": "PMC8143017 PMC9098610 PMC8048581 PMC10267986 PMC7238755 PMC9687150".split(),
    "screen_B_20261204.tsv": "PMC12509198 PMC6771819 PMC8185898 PMC6949032 PMC11577175 PMC12672973 PMC13593437".split(),
    "screen_C_20261204.tsv": "PMC8350905 PMC12745820 PMC12529510 PMC12903092 PMC10321384 PMC13042307 PMC10281746 PMC8873005 PMC13133249".split(),
}
lines = ["# Cited lines for the blind reader", "",
         "Sentences found by a string screen of PMC full-text XML (efetch), 2026-12-04, per PMC id; each is cut at 700 characters. "
         "A hit shows that a string occurs in a sentence, not that an experiment was done as the sentence suggests.", ""]
for fname, ids in WANT.items():
    rows = list(csv.reader(open(os.path.join(HERE, fname)), delimiter="\t"))
    head, by = rows[0], {r[0]: r for r in rows[1:]}
    for k in ids:
        r = by.get(k)
        if not r:
            lines.append("### %s: not in screen" % k)
            continue
        lines.append("### %s | %s | last author %s | %s | open-access body: %s" % (k, r[2], r[3], r[4], r[5]))
        for i in range(6, len(r)):
            lines.append("- %s: %s" % (head[i], r[i][:700]))
        lines.append("")
lines.append("## Abstracts (PubMed efetch, 2026-12-04)")
lines.append(open(os.path.join(HERE, "abstracts_C_wwox_20261204.txt"), encoding="utf-8").read())
lines.append("## String scan of the B pool: a named AMPAR antagonist and a systemic-administration word in the same sentence")
lines.append(open(os.path.join(HERE, "scan_B_systemic_antagonist_20261204.txt"), encoding="utf-8").read())
open(os.path.join(OUT, "CITED_LINES.md"), "w", encoding="utf-8").write("\n".join(lines))
print("built", len(body), "chars of tables")
