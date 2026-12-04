#!/usr/bin/env python3
"""ADV-455 part 2a: sentence-level then word-level diff of two markdown files (own script).
usage: worddiff_adv455.py OLD NEW   -> prints, per changed region, the removed and added text."""
import difflib
import re
import sys


def sents(path):
    out = []
    for line in open(path, encoding="utf-8").read().split("\n"):
        # split on sentence ends and table cells so a changed cell is local
        parts = re.split(r"(?<=[.;:?!])\s+|\s\|\s", line)
        out.extend(p for p in parts if p.strip())
    return out


a, b = sents(sys.argv[1]), sents(sys.argv[2])
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    n += 1
    print(f"=== region {n}: {tag}  old[{i1}:{i2}] new[{j1}:{j2}]")
    for s in a[i1:i2]:
        print("  - " + s)
    for s in b[j1:j2]:
        print("  + " + s)
print(f"TOTAL regions: {n}; old sentences {len(a)}, new sentences {len(b)}")
