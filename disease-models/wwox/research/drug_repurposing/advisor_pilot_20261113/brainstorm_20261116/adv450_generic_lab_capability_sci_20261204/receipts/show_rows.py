#!/usr/bin/env python3
"""ADV-450: print selected rows of a methods_screen.py output, one category per line.

Usage: python3 -I show_rows.py SCREEN.tsv WIDTH PMC1 PMC2 ...
"""
import csv
import sys

path, width, keys = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
rows = list(csv.reader(open(path), delimiter="\t"))
head = rows[0]
by = {r[0]: r for r in rows[1:]}
for k in keys:
    r = by.get(k)
    if not r:
        print("=====", k, "not in screen")
        continue
    print("=====", k, r[2], r[3], "|", r[4], "| oa:", r[5])
    for i in range(6, len(r)):
        print("  [%s] %s" % (head[i], r[i][:width]))
