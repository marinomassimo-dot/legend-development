#!/usr/bin/env python3
"""ADV-426 (SCI, 2026-12-04): recompute the totals that the ADV-420 corrections touch.

Written and run BEFORE the author's older scripts (recompute_totals_v1_1.py, build_tables_v1_1.py)
were opened. Inputs are only the planning values the briefs print; each input names its line.
Usage: python3 -I recompute_v1_2_affected_totals.py > recompute_v1_2_affected_totals.tsv
Stdlib only. Units: mouse animals, litters, slices; never converted into each other except where a
planning value (pups per litter, null fraction, slices per animal) is the stated conversion.
"""
from math import ceil

# ---- inputs (key:line of the briefs) --------------------------------------------------------
PUPS_PER_LITTER = 7            # REP:161, PUP:62 planning value
KO_PER_LITTER_COND = 1.75      # PUP:62 (1/4 knockouts of a conditional cross)
KO_PER_LITTER_1_8 = 0.875      # R393:19, SC5 (flox/+ x flox/+ gives 1/8 knockouts)
SLICES_PER_ANIMAL = 1.75       # SLC:149; S403:3 (42 knockout slices from 24 animals)
BURST_SHARE = 36 / 42          # S403:3 (0.857)
REP_SCHEDULED_NULLS = 53       # REP:160 (22 + 22 + 9)
REP_COUNTED = 64               # REP:84 (T-L 20, T-H 20, W 15, N 9)
REP_SCHEDULED_ALL = 68         # REP:160 (53 nulls + 15 wild types)
REP_SHAM = 6                   # REP:84 optional Sham arm (3 + 3)
PUP_STAGE2_KO = 24             # PUP:62 (B1, B2, S2: 24 knockouts + 20 controls)
PUP_STAGE1_KO = 40             # PUP:62 (40 knockouts, 36 controls)
PUP_STAGE1_ANIMALS = 76        # PUP:62
MYE_COUNTED, MYE_SENTINELS = 24, 8   # MYE:54,60,87
SLICE_ANIMALS = {"existing budget": 19, "rate rule": 33, "verified share 0.68": 43, "verified share 0.45": 58}
SLICE_SLICES = {"existing budget": 33, "rate rule": 57, "verified share 0.68": 74, "verified share 0.45": 100}

rows = []
def add(rid, quantity, unit, value, inputs, source):
    rows.append((rid, quantity, unit, value, inputs, source))

# ---- C1: null litters with ONE frequency for both briefs (mode G, no loss) ---------------------
def lit(n, f, loss=0.0):
    return ceil(n / (PUPS_PER_LITTER * f * (1 - loss)) - 1e-9)

freqs = [("1/4 at P0-P1 (REP planning value)", 0.25), ("6.5 percent at P5-P12 (Cheng 2020 line)", 0.065),
         ("5.1 percent at P5-P12 (Cheng 2020 line)", 0.051), ("19.5 percent at day 3 (Ludes-Meyers 2009 line)", 0.195)]
for label, f in freqs:
    p, r = lit(PUP_STAGE2_KO, f), lit(REP_SCHEDULED_NULLS, f)
    add(f"C1_{f}", f"null litters, one frequency for both briefs: {label}", "litters (mouse, mode G, no loss)",
        f"pup {p} + replacement {r} = {p + r}", f"ceil(24/(7 f)) + ceil(53/(7 f)), f={f}", "PUP:62,117; REP:160-161")
for loss in (0.10, 0.20):
    r = lit(REP_SCHEDULED_NULLS, 0.25, loss)
    add(f"C1_loss{loss}", f"replacement litters at 1/4 with {int(loss*100)} percent loss before harvest", "litters",
        r, f"ceil(53/(7 x 0.25 x {1-loss:.2f}))", "REP:161 (prints 34 and 38)")
add("C1_modeR_quarter", "mode R at 1/4 (REP:161 prints 34; its 60 uninjected pups have no stated composition, so mode R is not recomputed at the other frequencies)", "litters",
    f"pup {lit(PUP_STAGE2_KO, 0.25)} + replacement 34 = {lit(PUP_STAGE2_KO, 0.25) + 34}", "ceil(24/(7 x 0.25)) + 34 printed", "PUP:62; REP:161")
# frequency of nulls at P5-P12 implied if 1/4 at birth and 5.1-6.5 percent survive to P5-P12
for f in (0.051, 0.065):
    add(f"C1_loss_before_P5_{f}", "share of expected nulls absent at P5-P12 if the share at birth is 1/4", "fraction",
        round(1 - f / 0.25, 3), "1 - f/0.25 (inference: assumes the same line)", "PUP:117; REP:161")
add("C1_old_sum", "v1.1 sum: PUP 53 to 68 plus REP 31 to 34", "litters", f"{53+31} to {68+34}",
    "adds two frequencies (6.5 and 5.1 percent for PUP, 1/4 for REP): not one colony", "sheet A.1")

# ---- C4: D6 cost (A1, A2, A4 at k per cell; A3 16 and S1 12 unchanged) -------------------------
A3_ANIMALS, S1_ANIMALS = 16, 12          # PUP:62 / S398:22-26 (A3 8+8, S1 8 KO + 4 controls)
A3_KO, S1_KO = 8, 8
for k in (20, 24):
    animals = 3 * 2 * k + A3_ANIMALS + S1_ANIMALS
    ko = 3 * k + A3_KO + S1_KO
    add(f"C4_D6_{k}", f"D6: A1, A2, A4 at {k} knockouts + {k} controls each, A3 and S1 unchanged", "animals / knockouts / litters (mouse, 1/4 cross)",
        f"{animals} / {ko} / {ceil(ko / KO_PER_LITTER_COND)}", "3 x 2k + 16 + 12; knockouts 3k + 8 + 8; litters = ko/1.75 rounded up", "PUP:62,128; S398:22-26")
for k in (8, 12, 16, 20, 24):
    # D3 prices A1 and A2 at k per arm; A3 (16), A4 (16) and S1 (12) as the brief (PUP:62: 76 = 4*8 + 16 + 16 + 12)
    animals = 4 * k + 16 + 16 + 12
    ko = 2 * k + 8 + 8 + 8
    add(f"C4_D3_{k}", f"D3: A1 and A2 at {k} per arm (A3, A4, S1 as the brief)", "animals / litters (mouse, 1/4 cross)",
        f"{animals} / {ceil(ko / KO_PER_LITTER_COND - 1e-9)}", "4k + 44; knockouts 2k + 24; litters = ko/1.75 rounded up", "S398:22-26")

# ---- C5: slice litters -----------------------------------------------------------------------
for name, a in SLICE_ANIMALS.items():
    l14 = ceil(a / KO_PER_LITTER_COND - 1e-9)
    l18 = ceil(a / KO_PER_LITTER_1_8 - 1e-9)
    add(f"C5_{a}", f"slice litters for {a} knockout animals ({name})", "litters (mouse)",
        f"{l14} at 1/4 cross; {l18} at 1/8 cross", "animals / (7 x 1/4) or / (7 x 1/8), rounded up", "S403:29-32; SLC:60,88; R393:19")
pup14 = ceil(PUP_STAGE1_KO / KO_PER_LITTER_COND - 1e-9)
pup18 = ceil(PUP_STAGE1_KO / KO_PER_LITTER_1_8 - 1e-9)
add("C5_pup_1_4", "pup Stage 1 litters at the 1/4 cross", "litters", pup14, "40 / 1.75", "PUP:62")
add("C5_pup_1_8", "pup Stage 1 litters at the 1/8 cross", "litters", pup18, "40 / 0.875", "R393:19")
sl14 = [ceil(a / KO_PER_LITTER_COND - 1e-9) for a in SLICE_ANIMALS.values()]
sl18 = [ceil(a / KO_PER_LITTER_1_8 - 1e-9) for a in SLICE_ANIMALS.values()]
add("C5_shared_1_8", "shared colony at the 1/8 cross: pup + slice", "litters", f"{pup18 + sl18[0]} to {pup18 + sl18[-1]}", "46 + slice", "SC5, D14")
add("C5_shared_1_4", "shared colony at the 1/4 cross: pup + slice", "litters", f"{pup14 + sl14[0]} to {pup14 + sl14[-1]}", "23 + slice", "SC5, D14")
add("C5_litters_up_1_8", "slice litters as a share of the pup litters at the 1/8 cross", "ratio",
    f"{sl18[0]/pup18:.2f} to {sl18[-1]/pup18:.2f}", "slice litters / 46", "derived")

# ---- C6: programme sums, one convention each ---------------------------------------------------
for name, a in SLICE_ANIMALS.items():
    hybrid = PUP_STAGE1_ANIMALS + a + (MYE_COUNTED + MYE_SENTINELS) + REP_COUNTED
    counted = PUP_STAGE1_ANIMALS + a + MYE_COUNTED + REP_COUNTED
    scheduled = PUP_STAGE1_ANIMALS + a + (MYE_COUNTED + MYE_SENTINELS) + REP_SCHEDULED_ALL
    add(f"C6_{a}", f"programme Stage 1 sum, slice {name}", "animals (mixed units, lower bound)",
        f"counted {counted}; scheduled {scheduled}; v1.1 hybrid {hybrid}",
        f"76 + {a} + myelin 24 (or 32) + replacement 64 (or 68)", "sheet A.1; MYE:54,60; REP:160")
for conv, (m, r) in {"counted": (MYE_COUNTED, REP_COUNTED + REP_SHAM), "scheduled": (MYE_COUNTED + MYE_SENTINELS, REP_SCHEDULED_ALL + REP_SHAM)}.items():
    add(f"C6_sham_{conv}", f"sum with the optional Sham arm, slice 43, {conv}", "animals",
        PUP_STAGE1_ANIMALS + 43 + m + r, f"76 + 43 + {m} + {r}", "REP:84")
add("C6_without_REP_counted", "sums without the replacement brief (v1.0 values 127, 151), counted-only", "animals",
    f"{PUP_STAGE1_ANIMALS+19+MYE_COUNTED} and {PUP_STAGE1_ANIMALS+43+MYE_COUNTED}", "76 + slice + 24", "ADV-406")
add("C6_without_REP_hybrid", "sums without the replacement brief, hybrid (v1.0 values)", "animals",
    f"{PUP_STAGE1_ANIMALS+19+32} and {PUP_STAGE1_ANIMALS+43+32}", "76 + slice + 32", "ADV-406")

# ---- C7: slice sizing sensitivity to the correlation and the verified share --------------------
def slices_arm(bursting, v=1.0):
    return ceil(bursting / BURST_SHARE / v - 1e-9)
for rho, b in ((0.5, 30), (0.0, 20)):
    for v in (1.0, 0.68, 0.45):
        arm = slices_arm(b, v)
        tot = 11 + 11 + arm
        add(f"C7_rho{rho}_v{v}", f"slice Stage 1, AMPAR arm sized at rho {rho} ({b} bursting), verified share {v}", "knockout slices / animals (mouse, 1.75 per animal)",
            f"arm {arm}; stage {tot} slices / {ceil(tot / SLICES_PER_ANIMAL - 1e-9)} animals", f"ceil({b}/0.857/{v}) + 11 + 11", "S403:29-32 and reading note 'rho 0 to 0.5 moves 20 to 30'")

# ---- C9: decision census -----------------------------------------------------------------------
real23 = 23
add("C9_real", "real decisions among the 32 rows (ADV-420 rule)", "rows", real23, "DECISION_TEST_32_ADV420.tsv: 23 REAL, 9 RESTATEMENT", "ADV-420")
add("C9_after_splits", "real decisions after splitting L2 into 2 and L10 into 2 (2 bundled rows become 4)", "rows", real23 - 2 + 4,
    "L2: last step vs plateau; one slice per animal per arm. L10: mode G or R; Sham arm", "own reading of L2 (S403:8,22,35), L10 (REP:68-70,161,211)")

# ---- C3: sharing count ---------------------------------------------------------------------------
add("C3_shares", "candidates kept / distinct shares that save something / coordination notes / rejected", "candidates",
    "8 / 6 / 1 / 14", "kept SC4b, SC5, SC6, SC8b, SC13, SC14, SC15, SC16; SC4b and SC15 one share; SC13 the note; 22 - 8 = 14", "TABLE_B v1.2")

print("id\tquantity\tunit_and_species\tvalue\tinputs_and_formula\tsource_lines")
for r in rows:
    print("\t".join(str(x) for x in r))
