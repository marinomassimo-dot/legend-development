#!/usr/bin/env python3
"""ADV-434: re-derive every total printed in the partner index v3.1 from the briefs' planning values.

Inputs (planning values, from the briefs): 7 pups per litter; null share 1/4, 0.195, 0.065, 0.051;
pup null Stage 2 = 24 knockouts + 20 controls = 44; replacement scheduled nulls = 53 of 68; 1/4 and 1/8 crosses;
slice animals 19, 33, 43, 58; pup Stage 1 knockouts 40.
Prints a table: item, computed, printed on the page, MATCH or DIFF. Reads no file.
"""
import math

PUPS = 7
rows = []


def litters(n, share):
    return math.ceil(round(n / (PUPS * share), 9))


def chk(item, got, printed):
    rows.append((item, got, printed, "MATCH" if got == printed else "DIFF"))


# coordination note: pup null Stage 2 (24 knockouts) + replacement mode G (53 nulls)
for share, pup_p, rep_p, tot_p in [(0.25, 14, 31, 45), (0.195, 18, 39, 57), (0.065, 53, 117, 170), (0.051, 68, 149, 217)]:
    p, r = litters(24, share), litters(53, share)
    chk(f"pup 24 knockouts at {share}", p, pup_p)
    chk(f"replacement 53 nulls at {share}", r, rep_p)
    chk(f"sum at {share}", p + r, tot_p)
chk("pup null Stage 2 animals", 24 + 20, 44)
chk("replacement scheduled animals (53 nulls + 15 wild types)", 53 + 15, 68)

# slice litters
for animals, l14, l18 in [(19, 11, 22), (33, 19, 38), (43, 25, 50), (58, 34, 67)]:
    chk(f"slice {animals} animals, 1/4 cross", litters(animals, 0.25), l14)
    chk(f"slice {animals} animals, 1/8 cross", litters(animals, 0.125), l18)

# pup Stage 1 litters and one colony
chk("pup 40 knockouts, 1/4", litters(40, 0.25), 23)
chk("pup 40 knockouts, 1/8", litters(40, 0.125), 46)
chk("one colony 1/4: 23 + 11", 23 + 11, 34)
chk("one colony 1/4: 23 + 34", 23 + 34, 57)
chk("one colony 1/8: 46 + 22", 46 + 22, 68)
chk("one colony 1/8: 46 + 67", 46 + 67, 113)

# replacement litters
chk("replacement mode G 53 nulls at 1/4", litters(53, 0.25), 31)
chk("replacement 64 counted + 4 spares", 64 + 4, 68)

# myelin
chk("myelin 24 + 8 sentinels", 24 + 8, 32)

# pup groups
chk("pup knockouts: 5 groups of 8", 5 * 8, 40)
chk("pup controls: 4 arms of 8 + 4 satellite", 4 * 8 + 4, 36)
chk("pup animals", 40 + 36, 76)

# RNA row
chk("RNA preparations per host", 13 * 3, 39)
chk("RNA preparations two hosts", 13 * 3 * 2, 78)

# sharing rows and decisions
chk("sharing rows kept: 22 - 14", 22 - 14, 8)
chk("sharing rows that make shares: 8 - 1 coordination note", 8 - 1, 7)
chk("shares: 7 rows less one doubled (SC4b with SC15)", 7 - 1, 6)
chk("decisions: 22 ready + 3 deferred", 22 + 3, 25)
chk("owners: 15 funder + 3 brief owners + 7 laboratory", 15 + 3 + 7, 25)

# addendum counts printed on the RNA row of the index (from the addendum v2 table)
lines4, lines5, gate0 = 4, 5, 3
core4, core5 = lines4 * 2 * 2 * 3, lines5 * 2 * 2 * 3
ext_worst = 2 * 2 * 12
chk("addendum, gate 0 + core, 4 lines (index: 51)", gate0 + core4, 51)
chk("addendum, gate 0 + core, 5 lines (index: 63)", gate0 + core5, 63)
chk("addendum, at most with extensions, 5 lines (index: 111)", gate0 + core5 + ext_worst, 111)
chk("addendum, at most with extensions, 4 lines (index: 99)", gate0 + core4 + ext_worst, 99)

print("item\tcomputed\tprinted\tresult")
for r in rows:
    print("\t".join(str(x) for x in r))
bad = [r for r in rows if r[3] != "MATCH"]
import sys
print(f"# {len(rows)} rows, {len(rows) - len(bad)} MATCH, {len(bad)} DIFF", file=sys.stderr)
