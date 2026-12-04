#!/usr/bin/env python3
"""ADV-456, two delta-only computations.

Part 1 (recode): re-apply the ADV-453 T3/T4 cell recount after the record-level answers. The change table
(cell_changes_adv456.tsv: line, column, old, new, reason) lists every cell whose code changes; an empty table
is a valid result. Rule (ADV-423): A and C are reached, U and X are not; A-only is the sensitivity.

Part 2 (rebase): condition counts of the interference brief on v1.2 (shared 11 per run, one allele block 8,
stage 1 = P47T alone, stage 2 = G372R + Q230P; qualification 12 to 14 per run x 4; grid k = 3 to 8 with 7)
for four configurations: v1.2 as printed; plus one T4 allele block (residues 1 to 352, in stage 2); plus the
A1 addendum Option 1 (exons 6-8 product and exon 7 product, 8 each, folded into stage 2); both.
Nothing here edits a brief. Counts only (steps, no prices).

Usage: python3 -I rebase_recode_adv456.py <cells_adv423.tsv> <cells_adv453.tsv> <cell_changes_adv456.tsv>
"""
import csv
import sys

CL = ["DEL", "NSN", "NSE", "FS", "SPL", "MWW", "MSD", "OTH"]
base = [r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["counted"] == "yes"]
new = {r["line"]: dict(r) for r in csv.DictReader(open(sys.argv[2]), delimiter="\t")}
changes = list(csv.DictReader(open(sys.argv[3]), delimiter="\t"))
assert len(base) == 11 and len(new) == 11


def reach(codes):
    return sum(c in "AC" for c in codes), codes.count("A")


def totals(cells, label):
    printed_ac = sum(c in "AC" for r in base for c in (r[k] for k in CL))
    printed_A = sum(r[k] == "A" for r in base for k in CL)
    oth_ac, oth_A = reach([r["OTH"] for r in base])
    ac, A = printed_ac - oth_ac, printed_A - oth_A
    detail = {}
    for c in ("OTHIF_ADV447_PROSE", "T3", "T4"):
        rc, ra = reach([cells[r["line"]][c] for r in base])
        ac += rc
        A += ra
        detail[c] = (rc, ra)
    print("%-34s reach T3 %d, T4 %d | cells A or C %d of 110 (%+d vs printed %d), A %d (%+d vs printed %d)" % (
        label, detail["T3"][0], detail["T4"][0], ac, ac - printed_ac, printed_ac, A, A - printed_A, printed_A))
    return ac, A, detail


print("== Part 1: cell recoding")
before = totals(new, "ADV-453 state (c)")
print("cells listed as changed: %d" % len(changes))
for ch in changes:
    old = new[ch["line"]][ch["column"]]
    assert old == ch["old"], (ch, old)
    new[ch["line"]][ch["column"]] = ch["new"]
    print("  %s %s: %s -> %s | %s" % (ch["line"], ch["column"], ch["old"], ch["new"], ch["reason"]))
after = totals(new, "after ADV-456 answers")
print("delta in A-or-C cells: %+d; delta in A cells: %+d" % (after[0] - before[0], after[1] - before[1]))
nd_ac_new = after[0] - sum(c in "AC" for r in base for c in [r["DEL"]])
print("in-class share, 3 in-class cells: 3 / %d = %.3f (ADV-453: 3 / 88 = 0.034)" % (nd_ac_new, 3 / nd_ac_new))

print("\n== Part 2: interference brief v1.2 condition counts (after qualification), delta only")
shared, block = 11, 8
stage1 = shared + block                 # P47T alone: 19
stage2 = shared + 2 * block             # G372R + Q230P: 27
cfg = {
    "v1.2 as printed": stage2,
    "+ T4 block (residues 1 to 352)": stage2 + block,
    "+ A1 Option 1 (2 products)": stage2 + 2 * block,
    "+ T4 block + A1 Option 1": stage2 + 3 * block,
}
print("per run: stage 1 = %d; stage 2 = %s" % (stage1, "; ".join("%s: %d" % (n, v) for n, v in cfg.items())))
print("qualification (unchanged by either addition): c candidate controls 1/2/3 -> 12/13/14 per run, 48/52/56 in all")
hdr = "k | " + " | ".join(cfg)
print(hdr)
for k in (3, 4, 5, 6, 7, 8):
    row = [k * stage1 + k * v for v in cfg.values()]
    ref = row[0]
    print("%d | " % k + " | ".join("%d (%+d)" % (x, x - ref) for x in row))
print("v1.1 printed totals reproduced by the same arithmetic: k=3 138, k=5 230 ->",
      3 * (stage1 + stage2), 5 * (stage1 + stage2))
print("constructs: brief 'about 16'; T4 block +2 (tag B, tag A); A1 +4 (2 products x 2 tags); both +6 -> about 22. Animals 0.")
print("independent runs: unchanged when folded into stage 2 (4 qualification + 2 stages x k).")
