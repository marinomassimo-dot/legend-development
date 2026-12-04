#!/usr/bin/env python3
"""ADV-445: recount of the ADV-423 reach figures before and after the ADV-429 narrowing of L08.
Usage: python3 -I recount_k3_adv445.py <path to cells_adv423.tsv>
Rule (ADV-423): A and C count as reached; U and X do not. In-class cells as in count_reach_adv423.py
(L08 MWW, L11 MWW, L11 MSD) plus L02 MSD (G372R organoids, ADV-428 dated line).
Narrowing (ADV-429 dated line in the ADV-423 matrix): L08 reach 3 = DEL, NSN, FS.
"""
import csv
import sys

CL = ["DEL", "NSN", "NSE", "FS", "SPL", "MWW", "MSD", "OTH"]
rows = [r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["counted"] == "yes"]
IN_BEFORE = {("L08", "MWW"), ("L11", "MWW"), ("L11", "MSD"), ("L02", "MSD")}


def tally(rs, in_class, label):
    cells = [(r["line"], c, r[c]) for r in rs for c in CL if r[c] in ("A", "C")]
    nn = [x for x in cells if x[1] != "DEL"]
    inc = [x for x in nn if (x[0], x[1]) in in_class]
    print(f"{label}: cells total 88 = {len(rs)} lines x 8; reached {len(cells)} "
          f"(A {sum(x[2] == 'A' for x in cells)}, C {sum(x[2] == 'C' for x in cells)}); "
          f"non-null reached {len(nn)}; in-class {len(inc)} = {100 * len(inc) / len(nn):.1f} percent; "
          f"in-class cells {sorted((a, b) for a, b, _ in inc)}")


tally(rows, IN_BEFORE, "before ADV-429")
new = []
for r in rows:
    r = dict(r)
    if r["line"] == "L08":
        for c in CL:
            if c not in ("DEL", "NSN", "FS") and r[c] in ("A", "C"):
                r[c] = "X"
    new.append(r)
removed = [(a["line"], c) for a, b in zip(rows, new) for c in CL if a[c] in ("A", "C") and b[c] not in ("A", "C")]
print("cells removed by the narrowing:", removed)
tally(new, IN_BEFORE - {("L08", "MWW")}, "after ADV-429")
