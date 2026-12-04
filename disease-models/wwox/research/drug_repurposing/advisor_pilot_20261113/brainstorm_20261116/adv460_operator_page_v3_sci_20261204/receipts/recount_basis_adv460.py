#!/usr/bin/env python3
"""ADV-460: recount the reached cells of the allele matrix on two stated bases.
Basis P (printed): the matrix as held, sterol line (L08) with all seven kinds.
Basis N (narrowed): the sterol line reaches only DEL, NSN, FS (the narrowing of 2026-12-04);
  every other L08 cell, in the old and in the three new columns, counts as not reached.
Reached = code A or C (rule of the matrix); A-only is the sensitivity.
Usage: python3 -I recount_basis_adv460.py <cells_adv423.tsv> <cells_adv453.tsv>
"""
import csv
import sys

OLD = ["DEL", "NSN", "NSE", "FS", "SPL", "MWW", "MSD", "OTH"]
NEWC = ["OTHIF_ADV447_PROSE", "T3", "T4"]
KEEP_L08 = {"DEL", "NSN", "FS"}
base = [r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["counted"] == "yes"]
new = {r["line"]: r for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
assert len(base) == 11


def cells(narrow, cols_new):
    out = []
    for r in base:
        for k in OLD:
            if k == "OTH" and cols_new:
                continue
            out.append((r["line"], k, r[k]))
        if cols_new:
            for c in NEWC:
                out.append((r["line"], c, new[r["line"]][c]))
    if narrow:
        out = [(l, k, (v if (l != "L08" or k in KEEP_L08) else "U")) for l, k, v in out]
    return out


for narrow in (False, True):
    for cols_new in (False, True):
        c = cells(narrow, cols_new)
        ac = sum(v in "AC" for _, _, v in c)
        a = sum(v == "A" for _, _, v in c)
        nonnull = sum(v in "AC" for _, k, v in c if k != "DEL")
        print("basis %s, %s: cells %d, reached (A or C) %d, A-only %d, reached outside the null column %d" % (
            "N narrowed" if narrow else "P printed",
            "OTH split + T3 + T4" if cols_new else "printed 8 columns", len(c), ac, a, nonnull))
print("L08 codes in printed columns:", {k: next(r[k] for r in base if r["line"] == "L08") for k in OLD})
print("L08 codes in new columns:", {c: new["L08"][c] for c in NEWC})
