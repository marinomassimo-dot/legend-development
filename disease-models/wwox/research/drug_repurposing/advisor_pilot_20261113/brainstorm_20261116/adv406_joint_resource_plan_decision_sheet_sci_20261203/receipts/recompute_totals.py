#!/usr/bin/env python3
"""ADV-406: recompute every total quoted in the joint resource plan from the inputs the briefs print.
stdlib only; run with `python3 -I recompute_totals.py > recompute_totals.tsv`.
Source keys (file, line) are in the TSV; the briefs are in sibling folders adv369, adv373, adv382, adv390, adv405,
sheets adv398 and adv403, result adv393. A row is MATCH when the recomputed value equals the stated one."""
from math import ceil

rows = []


def add(brief, quantity, stated, recomputed, source, unit):
    rows.append((brief, quantity, stated, recomputed, "NEW" if stated == "not stated" else ("MATCH" if str(stated) == str(recomputed) else "DIFF"), source, unit))


KO_PER_LITTER = 1.75   # PUP line 62: planning value, 7 pups per litter, one quarter knockouts
SLICE_PER_ANIMAL = 1.75  # SLC line 95 and 149: 42 knockout slices from 24 mice

# ---- PUP (adv390 brief, v1.2) -------------------------------------------------
a = {"A1": (8, 8), "A2": (8, 8), "A3": (8, 8), "A4": (8, 8), "S1": (8, 4)}
b = {"B1": (8, 8), "B2": (8, 8), "S2": (8, 4)}
ko1 = sum(k for k, c in a.values()); ct1 = sum(c for k, c in a.values())
ko2 = sum(k for k, c in b.values()); ct2 = sum(c for k, c in b.values())
add("PUP", "Stage 1 knockouts", 40, ko1, "PUP:62", "animals")
add("PUP", "Stage 1 controls", 36, ct1, "PUP:62", "animals")
add("PUP", "Stage 1 animals", 76, ko1 + ct1, "PUP:62", "animals")
add("PUP", "Stage 1 litters (conditional cross)", 23, ceil(ko1 / KO_PER_LITTER), "PUP:62", "litters")
add("PUP", "litters per 8 knockouts", 5, ceil(8 / KO_PER_LITTER), "PUP:62,117", "litters")
add("PUP", "Stage 2 knockouts", 24, ko2, "PUP:62", "animals")
add("PUP", "Stage 2 animals", 44, ko2 + ct2, "PUP:62", "animals")
for frac, stated in ((0.065, 53), (0.051, 68), (0.195, 18)):
    add("PUP", f"Stage 2 litters at knockout fraction {frac}", stated, ceil(24 / (7 * frac)), "PUP:62,117", "litters")
add("PUP", "Stage 1 + Stage 2 animals", "not stated", ko1 + ct1 + ko2 + ct2, "sum of PUP:62", "animals")
# ADV-398 sheet, reach of ABSENT: A1 and A2 at n per arm
for n, st_an, st_li in ((12, 92, 28), (16, 108, 32), (20, 124, 37), (24, 140, 42)):
    an = 76 + 4 * (n - 8)
    ko = ko1 + 2 * (n - 8)
    add("S398", f"Stage 1 animals, A1 and A2 at {n} per arm", st_an, an, "S398:22-26", "animals")
    add("S398", f"Stage 1 litters, A1 and A2 at {n} per arm", st_li, ceil(ko / KO_PER_LITTER), "S398:22-26", "litters")

# ---- SLC (adv373 brief, section 10.3) and ADD (adv382) ---------------------------
def an(slices):
    return ceil(slices / SLICE_PER_ANIMAL)

BURST = 36 / 42
for bursting, cut in ((11, 13), (22, 26), (4, 5)):
    add("SLC", f"knockout slices to cut for {bursting} bursting", cut, ceil(bursting / BURST), "SLC:110,149", "slices")
for name, sl, ans in (("full design with GABA block", (286, 572, 110), (164, 327, 63)),
                      ("Stage 1 (5 arm-levels)", (65, 130, 25), (38, 75, 15)),
                      ("Stage 2 (6 arm-levels)", (78, 156, 30), (45, 90, 18)),
                      ("Stage 3 (4 arm-levels)", (52, 104, 20), (30, 60, 12)),
                      ("Stages 1 to 3 (15 arm-levels)", (195, 390, 75), (112, 223, 43))):
    for s, a_ in zip(sl, ans):
        add("SLC", f"{name}: animals for {s} slices", a_, an(s), "SLC:153-157", "animals")
add("SLC", "arm-levels x 13 slices, Stage 1", 65, 5 * 13, "SLC:154", "slices")
add("SLC", "arm-levels x 13 slices, Stage 2", 78, 6 * 13, "SLC:155", "slices")
add("SLC", "arm-levels x 13 slices, Stage 3", 52, 4 * 13, "SLC:156", "slices")
add("SLC", "arm-levels x 13 slices, 15", 195, 15 * 13, "SLC:157", "slices")
add("SLC", "four arms at 13 to 19 slices -> animals (low)", 30, an(4 * 13), "SLC:112", "animals")
add("SLC", "four arms at 13 to 19 slices -> animals (high)", 44, an(4 * 19), "SLC:112", "animals")
add("SLC", "native-fraction, slices per compound (6+18+33 cells)", 57, 6 + 18 + 33, "SLC:161", "slices")
add("SLC", "native-fraction, slices per compound (33 in every group)", 99, 3 * 33, "SLC:161", "slices")
add("SLC", "native-fraction, two compounds, animals (low)", 66, an(114), "SLC:161", "animals")
add("SLC", "native-fraction, two compounds, animals (high)", 114, an(198), "SLC:161", "animals")
add("SLC", "22 slices per animal as a multiple of the yield", 12.6, round(22 / SLICE_PER_ANIMAL, 1), "SLC:153", "ratio")
add("ADD", "Stage 1 animals, 11 slices per arm, 3 arms", 19, an(33), "ADD:55", "animals")
add("ADD", "four-arm minimum, animals (11 slices per arm)", 26, an(44), "ADD:54-55", "animals")
add("ADD", "five-arm, animals (11 slices per arm)", 32, an(55), "ADD:55", "animals")
for slices, stated, src in ((33, 19, "S403:29"), (57, 33, "S403:30"), (74, 43, "S403:31"), (100, 58, "S403:32")):
    add("S403", f"Stage 1 of the addendum, {slices} cut slices -> animals", stated, an(slices), src, "animals")
add("S403", "Stage 1 sized, cut slices 11+11+35", 57, 11 + 11 + 35, "S403:30", "slices")
add("S403", "Stage 1 sized at verified 0.68, 11+11+52", 74, 11 + 11 + 52, "S403:31", "slices")
add("S403", "Stage 1 sized at verified 0.45, 11+11+78", 100, 11 + 11 + 78, "S403:32", "slices")
add("S403", "rig hours, 22-min windows, 33 slices, without extra window (2 windows each)", 24, round(33 * 22 * 2 / 60), "S403:29,25", "hours")
add("S403", "rig hours, 22-min windows, with extra window (AMPAR arm 3 windows)", 28, round(22 * (11 * 2 + 11 * 2 + 11 * 3) / 60), "S403:29,25", "hours")

# ---- MYE (adv405 brief) --------------------------------------------------------
add("MYE", "Stage 1 counted animals", 24, 3 * 8, "MYE:54,122", "animals")
add("MYE", "Stage 1 sentinels", 8, 4 + 4, "MYE:54,87", "animals")
add("MYE", "Stage 1 counted + sentinels", "not stated", 24 + 8, "MYE:54", "animals")
add("MYE", "dam route litters", 24, 3 * 8, "MYE:60", "litters")
add("MYE", "FLAT option, 14 per arm", 42, 3 * 14, "MYE:126,211", "animals")
add("MYE", "Stage 2 (P14, 14 per arm)", 42, 3 * 14, "MYE:197", "animals")
add("MYE", "Stage 3 per age", 84, 2 * 3 * 14, "MYE:198", "animals")
add("MYE", "Stage 3 two ages", 168, 2 * 84, "MYE:198", "animals")
add("MYE", "Arm Cb (optional)", 8, 8, "MYE:52", "animals")

# ---- RNA (adv369 brief section 15.2) --------------------------------------------
core = 2 + 5 + 2 + 4
add("RNA", "core constructs", 13, core, "RNA:311-316", "constructs")
add("RNA", "independent preparations, two hosts", 78, core * 3 * 2, "RNA:318", "preparations")
add("RNA", "independent preparations, one host (inference)", "not stated", core * 3, "inference from RNA:318", "preparations")
add("RNA", "sequenced clones", 26, core * 2, "RNA:318", "clones")
add("RNA", "capillary samples (78 RT + 78 no-RT + 4 mock)", 160, 78 + 78 + 4, "RNA:318", "samples")
add("RNA", "series injections", 72, 2 * 4 * 3 * 3, "RNA:318", "injections")
add("RNA", "curve injections", 45, 3 * 5 * 3, "RNA:318", "injections")
add("RNA", "optional series, preparations at two hosts", 24, 4 * 3 * 2, "RNA:318", "preparations")

# ---- R393 class-selective optional stage ----------------------------------------
add("R393", "pups from animals at 1/4 cross", 328, 82 * 4, "R393:9", "pups")
add("R393", "litters at 6 pups", 55, ceil(328 / 6), "R393:9", "litters")
add("R393", "clock, short (12 wk cryorecovery + 16)", 28, 12 + 16, "R393:94", "weeks")
add("R393", "clock, long (16 wk cryorecovery + 16)", 32, 16 + 16, "R393:94", "weeks")

# ---- programme-level sums (new numbers, not stated by any brief) -----------------
add("SUM", "Stage-1-of-each, animals, reference sizing (PUP 76 + SLC tier1 19 + MYE 32)", "not stated", 76 + 19 + 32, "PUP:62; S403:29; MYE:54", "animals")
add("SUM", "Stage-1-of-each, animals, sized AMPAR arm (PUP 76 + SLC 43 + MYE 32)", "not stated", 76 + 43 + 32, "PUP:62; S403:31; MYE:54", "animals")
add("SUM", "pup litters of the conditional cross at the 1/8 cross (S-WT controls), Stage 1", "not stated", ceil(ko1 / (7 * 0.125)), "inference; 1/8 from R393:19, 7 pups from PUP:62", "litters")

print("brief\tquantity\tstated\trecomputed\tstatus\tsource\tunit")
for r in rows:
    print("\t".join(str(x) for x in r))
diff = [r for r in rows if r[4] == "DIFF"]
import sys
print("rows %d; MATCH %d; DIFF %d; NEW %d" % (len(rows), sum(r[4] == "MATCH" for r in rows), len(diff), sum(r[4] == "NEW" for r in rows)), file=sys.stderr)
