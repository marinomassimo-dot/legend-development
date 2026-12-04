#!/usr/bin/env python3
"""Check that every decision / information id of Table C v1.4 is reachable from the index v3.3 and
that questions 1 to 8 are present; expand ranges 'D17 to D22' and 'D3 to D7'."""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
ids = [r[0] for r in list(csv.reader(open(os.path.join(OUT, "TABLE_C_DECISIONS_V1_4.tsv"), encoding="utf-8", newline=""), delimiter="\t"))[1:]]
idx = open(os.path.join(OUT, "PARTNER_INDEX_V3_3_20261204.md"), encoding="utf-8").read()
dec = idx[idx.index("**Decisions**"):idx.index("*Lines behind")]
found = set(re.findall(r"\b[DL]\d+[ab]?\b", dec))
for a, b in re.findall(r"\b(D\d+) to (D\d+)\b", dec):
    for k in range(int(a[1:]), int(b[1:]) + 1):
        found.add(f"D{k}")
missing = [i for i in ids if i not in found]
extra = sorted(found - set(ids))
qs = [q for q in range(1, 9) if f"({q})" not in idx]
print(f"Table C ids {len(ids)}; reachable from the index {len(set(ids)&found)}; missing {missing}; ids named in the index but not in Table C {extra}; questions missing {qs}")
print("index bytes", len(idx.encode()))
sys.exit(1 if missing or qs else 0)
