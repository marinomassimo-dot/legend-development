#!/usr/bin/env python3
"""ADV-454: recount the ADV-450 section-2 string-screen numbers from its own screen files (read-only) and print
the unread rows' age and antagonist snippets. Usage: recount_A.py DIR_WITH_ADV450_RECEIPTS"""
import csv, sys, os
d = sys.argv[1]
rows = []
for f in ("screen_A_20261204.tsv", "screen_A2_20261204.tsv"):
    part = list(csv.reader(open(os.path.join(d, f)), delimiter="\t"))[1:]
    print(f, "rows", len(part), "OA", sum(1 for r in part if r[5] == "Y"))
    rows += part
seen, uniq = set(), []
for r in rows:
    if r[0] not in seen:
        seen.add(r[0]); uniq.append(r)
oa = [r for r in uniq if r[5] == "Y"]
c = lambda r, i: int(r[6 + i].split("|")[0]) if r[6 + i] else 0
print("distinct", len(uniq), "OA", len(oa))
print("slice & antagonist:", sum(1 for r in oa if c(r, 0) > 0 and c(r, 2) > 0))
print("slice & antagonist & burst:", sum(1 for r in oa if c(r, 0) > 0 and c(r, 2) > 0 and c(r, 3) > 0))
print("slice & age & antagonist & burst:", sum(1 for r in oa if all(c(r, i) > 0 for i in (0, 1, 2, 3))))
want = set(sys.argv[2:])
for r in oa:
    if r[0] in want:
        print("=====", r[0], r[2], r[3], r[4][:90])
        print("AGE:", r[7][:450])
        print("ANTAG:", r[8][:800])
