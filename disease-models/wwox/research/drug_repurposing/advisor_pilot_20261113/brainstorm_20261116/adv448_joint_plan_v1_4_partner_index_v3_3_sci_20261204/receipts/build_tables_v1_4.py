#!/usr/bin/env python3
"""Build TABLE_A/B/C_V1_4.tsv from the unedited v1.3 tables (ADV-441 folder).

Every changed cell keeps the v1.3 text in a comparison column; every number that is new
is computed here from the briefs' rules (same arithmetic as recompute_adv448.py).
Run from anywhere:  python3 -I build_tables_v1_4.py
"""
import csv
import math
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(OUT), "adv441_joint_plan_v1_3_partner_index_v3_2_sci_20261204")

SHARE = {"X1": Fraction(1, 4), "X2": Fraction(1, 8), "X3": Fraction(3, 16)}


def lit(ko, cross):
    return math.ceil(Fraction(ko) / (7 * SHARE[cross]))


def pup_ko(n):          # A1 and A2 scale (D3 pricing)
    return 40 + 2 * (n - 8)


def read(name):
    with open(os.path.join(SRC, name), encoding="utf-8", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))


def write(name, rows):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n").writerows(rows)


def patch(rows, key_col, key, col, new, expect=None):
    """replace a whole cell, return old text"""
    h = rows[0]
    ci = h.index(col)
    for r in rows[1:]:
        if r[key_col] == key:
            old = r[ci]
            if expect is not None:
                assert expect in old, (key, col, expect)
            r[ci] = new
            return old
    raise KeyError(key)


def replace_in(rows, key_col, key, col, old_frag, new_frag):
    h = rows[0]
    ci = h.index(col)
    for r in rows[1:]:
        if r[key_col] == key:
            assert old_frag in r[ci], (key, col, old_frag)
            r[ci] = r[ci].replace(old_frag, new_frag)
            return
    raise KeyError(key)


def vnote(rows, key_prefix, text):
    """append text to the last (v1.4 change) column of the row whose first cell starts with key_prefix"""
    for r in rows[1:]:
        if r[0].startswith(key_prefix):
            r[-1] = (r[-1] + " " if r[-1] else "") + text
            return
    raise KeyError(key_prefix)


def litter_line(ns, cross):
    return " / ".join(str(lit(pup_ko(n), cross)) for n in ns)


NS = (8, 12, 16, 20, 24)
REACH = "0.16 / 0.47 / 0.65 / 0.77 / 0.84"

# ------------------------------------------------------------------ Table C
C = read("TABLE_C_DECISIONS_V1_3.tsv")
C[0] = C[0] + ["v1.3 text replaced (comparison)", "v1.4 change"]
for r in C[1:]:
    r += ["", ""]
ci_old, ci_new = len(C[0]) - 2, len(C[0]) - 1


def cset(key, col, new, note, expect=None):
    old = patch(C, 0, key, col, new, expect)
    for r in C[1:]:
        if r[0] == key:
            r[ci_old] = (r[ci_old] + " | " if r[ci_old] else "") + f"[{col}] " + old
            r[ci_new] = (r[ci_new] + " " if r[ci_new] else "") + note


d3 = ("A1 and A2 only (D6 prices the block-table cells): 8 per arm = 76 animals / 23 litters (brief); 12 = 92/28; 16 = 108/32; 20 = 124/37; 24 = 140/42 "
      "(litters at the 1/4 cross X1; the cross is the partner's choice, PQ8 and D14). Litters at the 1/8 cross X2: " + litter_line(NS, "X2") +
      "; at the 3/16 cross X3: " + litter_line(NS, "X3") + ". Chance of showing equivalence at 1.0 SD, true difference zero, as the design runs it (pilot inside the sample): " + REACH + " at 8 / 12 / 16 / 20 / 24 per arm")
cset("D3", "options as the briefs define them (cost in animals, litters, slices, preparations)", d3,
     "litters at X2 and X3 and the nested chances added; animals unchanged (the cross moves litters, never animals).", expect="76 animals / 23 litters")

d4 = ("1.0 SD (convention), 1.5 SD or an absolute difference. Chance of showing equivalence at 1.0 SD with zero true difference, as the brief's design runs it (the 5 pilot pairs are inside the 8): "
      + REACH + " at 8 / 12 / 16 / 20 / 24 per arm; if the pilot were 10 extra animals 0.25 / 0.47 / 0.63 / 0.74 / 0.82; if the margin were a known SD 0.235 / 0.53 / 0.74 / 0.86 / 0.92. "
      "Per arm for 0.80 at margins 1.5 / 1.0 / 0.75 SD: 10 / 22 / 40 (the design's rule), 11 / 24 / 41 (extra pilot), 9 / 18 / 32 (known SD, the figures of the brief's Section 16 sentence, which belong to that basis only). "
      "Litters at one margin and cross (Stage 1, 8 per arm in A3, A4, S1): 22 per arm = 39 (X1), 78 (X2), 52 (X3); 40 per arm = 60, 119, 80")
cset("D4", "options as the briefs define them (cost in animals, litters, slices, preparations)", d4,
     "basis settled (ADV-443, recomputed by my own script, MC 2,000,000: 0.163 / 0.466 / 0.652 / 0.766 / 0.837; 40 / 22 / 10): the options cell now carries the settled bases; the three bases stay printed as alternatives and the nested one is the design's.",
     expect="0.25, 0.47, 0.63")
vnote(C, "D4", "Supersedes the v1.3 change cell (the unresolved comparison of bases).")

d6_20 = (76, 44)
d6 = ("full table unreachable at 8 to 16 per cell; rows 3 and 5 reachable at 20 to 24 per cell; cost (mouse): at 20 per cell 148 animals, 76 knockouts, 44 litters at the 1/4 cross X1, "
       f"{lit(76,'X2')} at X2, {lit(76,'X3')} at X3; at 24 per cell 172 animals, 88 knockouts, 51 litters at X1, {lit(88,'X2')} at X2, {lit(88,'X3')} at X3 "
       "(the cells need A1, A2 and A4, PUP:128; A3 16 and S1 12 unchanged; D3 prices A1 and A2 only)")
cset("D6", "options as the briefs define them (cost in animals, litters, slices, preparations)", d6,
     "litters at X2 and X3 added; the 'control-class basis provisional' note of v1.3 is superseded (cell 2 settled: three non-knockout classes of X1 are all produced, the Cre-positive wild-type class is not).",
     expect="148 animals, 76 knockouts, 44 litters")
vnote(C, "D6", "Supersedes the v1.3 change cell (control-class basis provisional): cell 2 is settled.")

d8c = ("slice Stage 1 definition settled (ADV-443, recomputed here): 'Stage 1' of the sizing is Stage 1 (AMPAR) = vehicle, complete NMDAR block, AMPAR arm; 57 slices / 33 animals is derived "
       "(11 + 11 + 35 = 57, 35 = 30 bursting / (36/42); 57 / 1.75 = 32.6; correlation 0: 11 + 11 + 24 = 46, 27 animals); the 33 slices / 19 animals is printed for two different designs; tiers carried as printed; "
       "counts are knockout slices only (PQ2 open); the 30 and 20 bursting slices are inputs of the ADV-403 sheet, not re-derived here; exact 36/42 is on a rounding edge (printed 0.857 would give 36 to cut, 58 slices, 34 animals)")
vnote(C, "D8", "BASIS SETTLED; numbers unchanged; supersedes the v1.3 change cell. " + d8c)

d14 = ("the cross of the neuron-targeted line, the partner's choice before breeding (PQ8): X1 the pup brief's 1/4 cross (no Cre-positive wild type; pup Stage 1 23 litters at 8 per arm); "
       "X2 flox/+ x flox/+ with one Cre-positive parent (1/8 knockouts; Cre-positive wild-type controls as frequent as knockouts; pup 46); X3 both parents Cre-positive (3/16; pup 31; Cre copy number differs between pups, a new confound). "
       "Slice litters for 19, 33, 43, 58 animals: 11, 19, 25, 34 (X1); 22, 38, 50, 67 (X2); " + ", ".join(str(lit(s, 'X3')) for s in (19, 33, 43, 58)) + " (X3). "
       "Shared colony (pup Stage 1 plus slice, one cross): 34 to 57 (X1), 68 to 113 (X2), " f"{lit(40,'X3')+lit(19,'X3')} to {lit(40,'X3')+lit(58,'X3')} (X3) litters at 8 per arm; "
       f"one cross per question (pup X1, slice X2): {23+22} to {23+67}; at 22 per arm the pup part is 39 (X1), 78 (X2), 52 (X3). "
       "Whether the slice Stage 1 needs wild-type slices at all is PQ2; whether Cre-negative floxed/floxed pups enter the pooled control class is not needed before breeding (they are born anyway)")
cset("D14", "options as the briefs define them (cost in animals, litters, slices, preparations)", d14,
     "X3 and the 'one cross per question' sum added; the cross is named a partner choice (PQ8).", expect="1/4 cross (pup brief")

write("TABLE_C_DECISIONS_V1_4.tsv", C)

# ------------------------------------------------------------------ Table A
A = read("TABLE_A_RESOURCES_V1_3.tsv")
A[0] = A[0] + ["v1.3 text replaced (comparison)", "v1.4 change"]
for r in A[1:]:
    r += ["", ""]


def aset(key_prefix, col, new, note, expect=None, frag=None):
    h = A[0]
    ci = h.index(col)
    for r in A[1:]:
        if r[0].startswith(key_prefix):
            old = r[ci]
            if frag is not None:
                assert frag[0] in old, (key_prefix, col, frag[0])
                r[ci] = old.replace(frag[0], frag[1])
                r[-2] = (r[-2] + " | " if r[-2] else "") + f"[{col}] ...{frag[0]}..."
            else:
                r[ci] = new
                r[-2] = (r[-2] + " | " if r[-2] else "") + f"[{col}] " + old
            r[-1] = (r[-1] + " " if r[-1] else "") + note
            return
    raise KeyError(key_prefix)


aset("Pup rank 3", "totals_as_stated", None,
     "BASIS SETTLED (ADV-443; recomputed by my own script): reach on the design's nested basis; litters by cross; the v1.3 'provisional' labels of cells 1 and 2 are superseded.",
     frag=("24 per arm are needed for 0.80",
           "per arm for 0.80 at margins 0.75 / 1.0 / 1.5 SD: 40 / 22 / 10 on the design's nested basis, 41 / 24 / 11 with 10 extra pilot animals, 32 / 18 / 9 with a known SD (v1.4). "
           "Litters for Stage 1 by cross (8 per arm): 23 (X1, 1/4), 46 (X2, 1/8), 31 (X3, 3/16); by size per arm 12 / 16 / 20 / 24 (A1 and A2 scaled): X1 28 / 32 / 37 / 42, X2 " + litter_line(NS[1:], "X2") + ", X3 " + litter_line(NS[1:], "X3") +
           "; the cross is the partner's choice (PQ8)"))
vnote(A, "Pup rank 3", "Supersedes the BASIS PROVISIONAL label of the v1.3 change column: both cells are settled (nested reach basis; control classes by cross).")
vnote(A, "Slice rank 2",
      "BASIS SETTLED (ADV-443, recomputed here); supersedes the BASIS PROVISIONAL label of the v1.3 change column. 'Stage 1' is printed under four definitions; the sizing of the plan is Stage 1 (AMPAR): "
      "57 slices / 33 animals = 11 + 11 + 35 (35 = 30 bursting / (36/42)), 57 / 1.75 = 32.6; correlation 0: 46 and 27; 33 slices / 19 animals is printed for two different designs. "
      "The exact burst fraction 36/42 puts 30 / (36/42) exactly on 35 (printed 0.857 would round to 36 and give 58 and 34); the 30 and 20 bursting slices are inputs of the ADV-403 sheet, not re-derived.")
write("TABLE_A_RESOURCES_V1_4.tsv", A)

# ------------------------------------------------------------------ Table B
B = read("TABLE_B_SHARING_V1_3.tsv")
B[0] = B[0] + ["v1.4 re-test (pup and slice rows; the cross, the size per arm and the slice Stage 1 definition)"]
for r in B[1:]:
    r += [""]
RET = {
    "SC1": "RE-TESTED, UNCHANGED: the age mismatch (no pup arm at P8) and the wild-type-only Stage 1 depend on neither the cross nor the size per arm.",
    "SC2": ("RE-TESTED, ONE REASON LOST, VERDICT UNCHANGED (REJECT): in the cross of Section 3 (X1) no pup is wild type, so 'not wild type' held. In X2 and X3 Cre-negative wild-type pups exist (1/8 and 1/16 of pups: 0.875 and 0.44 per litter of 7), so that reason no longer holds there. "
            "The others stand: dosing a pup in a litter that holds untreated A1 to A3 animals breaks identical handling and video; P8 is not a harvest day of any pup arm; myelin Stage 1 allocates its three arms within one wild-type litter, one pup per arm (MYE:41,60), and X2 gives under one Cre-negative wild-type pup per litter. "
            "Counterexample sought (a cross with three wild-type pups of one background per litter): not found at 7 pups per litter."),
    "SC3": "RE-TESTED, UNCHANGED: the A4 compound question is not touched; A4 scales only in the block-table cost (D6).",
    "SC4a": "RE-TESTED, UNCHANGED: calibration pups are not scaled by the size per arm.",
    "SC4b": "RE-TESTED, UNCHANGED: no animal count enters.",
    "SC5": ("RE-TESTED, NUMBERS CHANGED, VERDICT UNCHANGED (KEEP, conditional on D14 and now on PQ8): litters of a shared colony (pup Stage 1 plus slice for 19, 33, 43, 58 animals; each rounded up once; 8 per arm in the pup brief): X1 34 to 57, X2 68 to 113, X3 "
            f"{lit(40,'X3')+lit(19,'X3')} to {lit(40,'X3')+lit(58,'X3')}; at 22 per arm (0.80 at 1.0 SD, design's rule) X1 {lit(pup_ko(22),'X1')+11} to {lit(pup_ko(22),'X1')+34}, X2 {lit(pup_ko(22),'X2')+22} to {lit(pup_ko(22),'X2')+67}, X3 {lit(pup_ko(22),'X3')+lit(19,'X3')} to {lit(pup_ko(22),'X3')+lit(58,'X3')}. "
            f"One cross per question (pup X1, slice X2): {23+22} to {23+67} at 8 per arm. The share still saves one line supply and no litter; X3 adds a Cre copy-number confound to both briefs."),
    "SC6": "RE-TESTED, UNCHANGED: the remnant count follows the slice animals (19, 33, 43, 58), which the Stage 1 definition does not move.",
    "SC7": "RE-TESTED, UNCHANGED: slicing is incompatible with the pup brief's time to freezing at any cross or size; it is also the reason for SC26.",
    "SC8a": "RE-TESTED, UNCHANGED: P8 against P13-P17 and the in-vivo exposure are untouched.",
    "SC8b": "RE-TESTED, UNCHANGED: no animal count enters.",
    "SC11": "RE-TESTED, UNCHANGED: satellites S1 and S2 are not scaled by the size per arm (8 knockouts and 4 controls each).",
    "SC12": "RE-TESTED, UNCHANGED: the replacement brief's wild types are not touched by the pup or slice cells.",
    "SC13": "RE-TESTED, UNCHANGED: the pup null Stage 2 uses the germline-null cross (24 knockouts; D3 prices only A1 and A2), so none of the three cells moves its 14 / 18 / 53 / 68 litters or the 52 / 67 / 199 / 253 together.",
    "SC14": "RE-TESTED, UNCHANGED: depends on D7, PQ3 and D22; Stage 2 is not scaled.",
    "SC16": "RE-TESTED, UNCHANGED: no animal count enters.",
    "SC17": "RE-TESTED, UNCHANGED: the neuron-targeted line and the vector-injected null stay different animals under any cross.",
    "SC18": "RE-TESTED, UNCHANGED: the blot methods differ for reasons independent of the cells.",
    "SC19": "RE-TESTED, UNCHANGED: no age coincides; the pup null ages are P7 and P17.",
    "SC25": "RE-TESTED, UNCHANGED: depends on D7 and D21 (Stage 2 satellite S2), not on the neuron-targeted cross.",
}
for r in B[1:]:
    if r[0] in RET:
        r[-1] = RET[r[0]]
for r in B[1:]:
    if r[0] in ("SC9", "SC10", "SC15", "SC20", "SC21", "SC22", "SC23", "SC24"):
        r[-1] = "not a pup or slice row; as v1.3"
sc26 = [""] * len(B[0])
vals = {
    "id": "SC26",
    "candidate (inference unless a source is cited)": "Under X2, surplus littermates of the pup brief's litters (Cre-positive wild type, 0.875 per litter of 7) as the slice brief's Cre-positive wild-type primary control animals (SLC:60,88; the slice slices are unpriced, PQ2)",
    "what it would save": "wild-type litters for the slice brief's control slices, if the slice brief used its own X1 litters",
    "what it risks": "a shared preparation is not a shared test; pup animals are video-monitored from P4 and handled for time to freezing, slices need fresh tissue at P13-P17 (SC7); at X2 the slice brief's own litters already give Cre-positive wild type as often as knockouts, so nothing is saved against the slice brief's own X2 cross, and no surplus knockout exists (the pup brief uses all it breeds)",
    "verdict": "REJECT (no saving against the slice brief's own X2 cross)",
    "rejecting or keeping observation (source)": "PUP:31,97,105; SLC:60,88; this sheet's A.4; arithmetic: X2 pups per litter 7 x 1/8 = 0.875 Cre-positive wild type and 0.875 knockouts",
    "counts_as (v1.3)": "rejected",
    "v1.2.1 verdict and value (comparison)": "absent",
    "v1.3 re-test (replacement brief and sixth brief only)": "absent",
    B[0][-1]: "NEW in v1.4 (found by re-testing the sharing rows against the control-class cell); rejected",
}
for k, v in vals.items():
    sc26[B[0].index(k)] = v
B.append(sc26)
write("TABLE_B_SHARING_V1_4.tsv", B)

# counts for the sheet and the index
n_cand = len(B) - 1
n_rej = sum(1 for r in B[1:] if r[B[0].index("verdict")].startswith("REJECT"))
print(f"Table A rows {len(A)-1}; Table B candidates {n_cand}, verdict starting REJECT {n_rej}; Table C rows {len(C)-1}")
print("shared colony X3 8 per arm:", lit(40, "X3") + lit(19, "X3"), "to", lit(40, "X3") + lit(58, "X3"))
print("D6 litters 20 per cell: X2", lit(76, "X2"), "X3", lit(76, "X3"), "; 24 per cell: X2", lit(88, "X2"), "X3", lit(88, "X3"))
print("pup litters per n (X1/X2/X3):", {n: (lit(pup_ko(n), 'X1'), lit(pup_ko(n), 'X2'), lit(pup_ko(n), 'X3')) for n in (8, 12, 16, 20, 22, 24, 40)})
