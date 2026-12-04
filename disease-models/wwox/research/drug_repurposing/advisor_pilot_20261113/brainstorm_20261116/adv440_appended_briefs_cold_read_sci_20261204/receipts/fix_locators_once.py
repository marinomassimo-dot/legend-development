#!/usr/bin/env python3
"""One-off: corrects nine locator rows of locators.tsv that the first verify run flagged (author transcription errors)."""
import sys

FIX = {
    "P01d": ("PUP", "236", "version 1.4"),
    "P02a": ("PUP", "123", "(about 0.54 at 12, 0.74 at 16 and 0.86 at 20 per arm"),
    "S01a": ("SLICE", "137", "history kept; the body above is the current text"),
    "S02f": ("SLICE", "112", "at the printed yield of 1.75 slices per animal, 30 to 44 animals per genotype group"),
    "S07b": ("SLICE", "174", "**Native-fraction cut-offs of 15 points** are reachable at 18 cells per type"),
    "A02c": ("ADD", "48", "ends it (E2)"),
    "A03f": ("ADD", "55", "19 animals at the printed yield of 1.75 slices per animal (16 and 28 with the clustered reference of 13 bursting slices)"),
    "A04a": ("ADD", "3", "section numbers below refer to that brief"),
    "A05a": ("ADD", "3", "Written 2026-12-03 as an addition to the measurement brief of 2026-12-02"),
}

path = sys.argv[1]
rows = open(path, encoding="utf-8").read().split("\n")
out = []
for r in rows:
    k = r.split("\t")[0]
    if k in FIX:
        r = "\t".join([k] + list(FIX[k]))
    out.append(r)
open(path, "w", encoding="utf-8").write("\n".join(out))
print("fixed", len(FIX))
