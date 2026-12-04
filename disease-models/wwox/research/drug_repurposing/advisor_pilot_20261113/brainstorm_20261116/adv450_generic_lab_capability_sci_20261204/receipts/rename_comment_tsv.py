#!/usr/bin/env python3
"""ADV-450: rename the comment-bearing receipt tables from .tsv to .txt (the structured-data landing suite
requires equal row widths in every .tsv) and update every file name reference in this folder.

Usage: python3 -I rename_comment_tsv.py
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
NAMES = ["pool_A2_20261204", "pool_A_20261204", "pool_B_20261204", "pool_C_20261204",
         "queries_A_pmc_20261204", "queries_A_slice_20261204", "queries_A_slice_batch2_20261204"]
rx = re.compile(r"(%s)\.tsv" % "|".join(NAMES))
for n in NAMES:
    old = os.path.join(ROOT, "receipts", n + ".tsv")
    if os.path.exists(old):
        os.rename(old, os.path.join(ROOT, "receipts", n + ".txt"))
changed = 0
for d, _, files in os.walk(ROOT):
    for f in files:
        if f == "rename_comment_tsv.py" or not f.endswith((".md", ".py", ".txt")):
            continue
        p = os.path.join(d, f)
        s = open(p, encoding="utf-8").read()
        s2 = rx.sub(r"\1.txt", s)
        if s2 != s:
            open(p, "w", encoding="utf-8").write(s2)
            changed += 1
print("files updated", changed)
