#!/usr/bin/env python3
"""ADV-453: delta-only recount of the ADV-423 matrix totals when the OTH column is split and T3 and T4 are
added, plus the delta of the interference brief's condition counts when one 'T4 product' arm is added.
Reads: the ADV-423 cells (cells_adv423.tsv, unchanged) and cells_adv453.tsv (new columns).
Rule (ADV-423, fixed before its cells): A and C count as reached; U and X do not; A-only is the sensitivity.
Usage: python3 -I count_delta_adv453.py <cells_adv423.tsv> <cells_adv453.tsv>
"""
import csv
import sys

CL = ["DEL", "NSN", "NSE", "FS", "SPL", "MWW", "MSD", "OTH"]
base = [r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["counted"] == "yes"]
new = {r["line"]: r for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
assert len(base) == 11 and len(new) == 11


def reach(codes):
    return sum(c in "AC" for c in codes), codes.count("A"), codes.count("U"), codes.count("X")


print("== state (a): printed ADV-423 matrix, OTH column as one")
oth = [r["OTH"] for r in base]
a_reach, a_A, a_U, a_X = reach(oth)
tot_ac = sum(c in "AC" for r in base for c in (r[k] for k in CL))
tot_A = sum(r[k] == "A" for r in base for k in CL)
print("OTH reach %d A %d U %d X %d | all cells A or C %d of %d, A %d" % (a_reach, a_A, a_U, a_X, tot_ac, 11 * 8, tot_A))
nd = [k for k in CL if k != "DEL"]
nd_ac = sum(r[k] in ("A", "C") for r in base for k in nd)
print("A or C cells in the 7 non-deletion columns: %d" % nd_ac)

for label, cols in (("(b) OTH replaced by OTH-IF (ADV-447 prose coding, not recoded here)", ["OTHIF_ADV447_PROSE"]),
                    ("(c) (b) plus T3 and T4 as two further columns", ["OTHIF_ADV447_PROSE", "T3", "T4"])):
    print("\n== state %s" % label)
    cells_ac = tot_ac - a_reach
    cells_A = tot_A - a_A
    ncols = 7
    nd_ac_new = nd_ac - a_reach
    for c in cols:
        codes = [new[r["line"]][c] for r in base]
        rc, ra, ru, rx = reach(codes)
        print("%-20s reach %d A %d U %d X %d" % (c, rc, ra, ru, rx))
        cells_ac += rc
        cells_A += ra
        nd_ac_new += rc
        ncols += 1
    print("columns %d, cells %d, A or C %d (delta vs printed %+d), A %d (delta %+d)" % (
        ncols, ncols * 11, cells_ac, cells_ac - tot_ac, cells_A, cells_A - tot_A))
    for inc, num in (("3 in-class (printed)", 3), ("4 in-class (after the ADV-428 dated line)", 4)):
        print("in-class share of A or C cells in non-deletion columns, %s: %d / %d = %.3f (printed: %d / %d = %.3f)" % (
            inc, num, nd_ac_new, num / nd_ac_new, num, nd_ac, num / nd_ac))

print("\n== per-line reach across the three new/changed columns")
for r in base:
    l = r["line"]
    print(l, "OTH printed", r["OTH"], "| IF", new[l]["OTHIF_ADV447_PROSE"], "| T3", new[l]["T3"], "| T4", new[l]["T4"])

print("\n== allele-directed lines (L09 to L12) reaching T3 and T4")
for c in ("T3", "T4"):
    print(c, [l for l in ("L09", "L10", "L11", "L12") if new[l][c] in ("A", "C")])

print("\n== interference brief (ADV-431 v1.1) condition counts, delta of one added 'T4 product' arm")
# stated in the brief section 4: shared 11 per run; per allele 8; one allele per run = 19; two alleles = 27
per_allele = 8
shared = 11
stage1 = shared + per_allele            # P47T alone: 19
stage2 = shared + 2 * per_allele        # G372R and Q230P together: 27
stage2_plus = shared + 3 * per_allele   # plus one T4-product arm: 35
for k in (3, 5):
    base_n = k * stage1 + k * stage2
    plus_n = k * stage1 + k * stage2_plus
    print("k=%d: printed %d conditions after qualification; with the arm %d; delta %+d" % (k, base_n, plus_n, plus_n - base_n))
print("constructs: printed about 16; the arm adds 2 (tag B and tag-swap), so about 18; delta +2. Animals: 0.")
