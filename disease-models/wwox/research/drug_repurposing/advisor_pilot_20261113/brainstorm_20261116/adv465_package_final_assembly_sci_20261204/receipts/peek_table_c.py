#!/usr/bin/env python3
"""ADV-465 exploratory read of Table C v1.5 (python3 -I peek_table_c.py <tsv>)."""
import csv
import sys
from collections import Counter

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf8"), delimiter="\t"))
print(len(rows), list(rows[0].keys())[:6])
for r in rows:
    if r["id"] in ("D26", "D27", "D24", "L9"):
        print({k: v[:420] for k, v in r.items() if k in ("id", "kind", "status", "who decides", "decision", "options as the briefs define them (cost in animals, litters, slices, preparations)")})
print(Counter((r["kind"], r["status"]) for r in rows))
print(Counter(r["who decides"] for r in rows))
print([r["id"] for r in rows])
