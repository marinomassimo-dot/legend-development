#!/usr/bin/env python3
"""ADV-450: list screened rows that carry the strings of a profile, from one or more screen files.

Usage: python3 -I rank.py PROFILE_COLS_REQUIRED SCREEN1.tsv [SCREEN2.tsv ...]
PROFILE_COLS_REQUIRED is a comma list of 0-based category indexes (the first category is index 0)
that must have at least one hit; the remaining category counts are printed.
"""
import csv
import sys

req = [int(x) for x in sys.argv[1].split(",")]
seen = set()
n_oa = 0
n_all = 0
sel = []
for path in sys.argv[2:]:
    rows = list(csv.reader(open(path), delimiter="\t"))
    for r in rows[1:]:
        if r[0] in seen:
            continue
        seen.add(r[0])
        n_all += 1
        if r[5] != "Y":
            continue
        n_oa += 1
        counts = [int(x.split("|")[0]) if x else 0 for x in r[6:]]
        if all(counts[i] > 0 for i in req):
            sel.append((r, counts))
print("screened", n_all, "open-access texts", n_oa, "meeting the required categories", len(sel))
for r, c in sel:
    print(r[0], r[2], r[3], "|", r[4][:80], "|", c)
