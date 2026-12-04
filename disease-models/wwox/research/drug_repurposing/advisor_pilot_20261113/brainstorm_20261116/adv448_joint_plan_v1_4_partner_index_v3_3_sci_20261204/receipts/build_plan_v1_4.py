#!/usr/bin/env python3
"""Build JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_4 from the unedited v1.3 text.

Targeted replacements only; every fragment is asserted to exist exactly once.
Numbers in the new text come from recompute_adv448_output.txt (own script) and the
litters() arithmetic below.  Hypothesis level; no dose, amount or exposure figure.
"""
import math
import os
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(OUT), "adv441_joint_plan_v1_3_partner_index_v3_2_sci_20261204")

SHARE = {"X1": Fraction(1, 4), "X2": Fraction(1, 8), "X3": Fraction(3, 16)}


def lit(ko, c):
    return math.ceil(Fraction(ko) / (7 * SHARE[c]))


def ko(n):
    return 40 + 2 * (n - 8)


text = open(os.path.join(SRC, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_3_20261204.md"), encoding="utf-8").read()


def rep(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), old[:80])
    text = text.replace(old, new)


def between(start_marker, end_marker, new):
    """replace from start_marker (kept out) up to end_marker (kept)"""
    global text
    i = text.index(start_marker)
    j = text.index(end_marker, i)
    text = text[:i] + new + text[j:]


# ---- reach reference values (own Monte Carlo, 2,000,000 per cell; see recompute_adv448_output.txt)
REACH = {8: 0.163, 12: 0.466, 16: 0.652, 20: 0.766, 24: 0.837}
REACH22 = 0.805     # n = 22, margin 1.0 SD, nested (3,000,000 repetitions)

# ------------------------------------------------------------------ header and title
rep("# Joint resource plan and funder decision sheet, version 1.3: six collaborator briefs (2026-12-04)",
    "# Joint resource plan and funder decision sheet, version 1.4: six collaborator briefs (2026-12-04)")
rep("Version 1.3 is the draft for the operator's decision that replaces version 1.2.1 (the sent copy of 1.2) and its partner index 3.1; **version 1.2.1 and index 3.1 are kept unedited beside it.**",
    "Version 1.4 is the draft for the operator's decision that replaces version 1.3 and its partner index 3.2; **versions 1.3 and 1.2.1 and indexes 3.2 and 3.1 are kept unedited beside it.**")
rep("Tables sent with this sheet: `TABLE_A_RESOURCES_V1_3.tsv`, `TABLE_B_SHARING_V1_3.tsv`, `TABLE_C_DECISIONS_V1_3.tsv` (each with a column that keeps the 1.2.1 value or verdict as the comparison). Partner-facing page: `PARTNER_INDEX_V3_2_20261204.md`.",
    "Tables sent with this sheet: `TABLE_A_RESOURCES_V1_4.tsv`, `TABLE_B_SHARING_V1_4.tsv`, `TABLE_C_DECISIONS_V1_4.tsv` (each keeps the earlier columns and adds a v1.4 column; a replaced cell keeps its v1.3 text in a comparison column). Partner-facing page: `PARTNER_INDEX_V3_3_20261204.md`. **X1, X2, X3** are the three crosses of the neuron-targeted line (A.3, item 2); **nested** means that the 5 pilot pairs are inside the final sample.")

# ------------------------------------------------------------------ section 0
sec0 = f"""## 0. What changed from version 1.3 (may be skipped: the sheet is complete without it)

Three cells that v1.3 carried as unsettled (its A.3) were settled by a later note (ADV-443, which appended a Current values box to the pup brief, Section 19, and to the slice brief, Section 13). Every number below was recomputed here by a script written from the briefs' rules before the earlier scripts were opened; the results agree with the printed ones.

1. **Pup reach, settled on the design's own basis** (A.3 item 1, A.4). The brief's design nests the 5 pilot pairs inside the 8, so the chance of showing equivalence at a margin of 1.0 SD with a true difference of zero is **0.16 / 0.47 / 0.65 / 0.77 / 0.84 at 8 / 12 / 16 / 20 / 24 per arm** (v1.3 carried 0.25 / 0.47 / 0.63 / 0.74 / 0.82, which assumes 10 extra pilot animals). Per arm for 0.80 at margins 0.75 / 1.0 / 1.5 SD: **40 / 22 / 10** nested, 41 / 24 / 11 with extra pilot animals, 32 / 18 / 9 for a known SD (v1.3 quoted 9 / 18 / 32 against 11 / 24 / 41 as unsettled).
2. **Pup control classes, settled and turned into a partner choice** (A.3 item 2, PQ8, D14). The cross of the pup brief's Section 3 gives four classes of one quarter each; all three non-knockout classes of its Section 4 are produced and a Cre-positive wild-type pup cannot occur. A cross that produces one has a knockout share of 1/8 (X2) or 3/16 with both parents Cre-positive (X3): Stage 1 needs **23 litters (X1), 46 (X2), 31 (X3)** at 8 per arm.
3. **Slice Stage 1, settled** (A.3 item 3). The sizing of this plan uses Stage 1 (AMPAR): 57 slices and 33 animals is **derived** (11 + 11 + 35 = 57; 57 / 1.75 = 32.6), 46 and 27 at correlation 0; the 33 slices and 19 animals is the printed result of two different designs. New in this sheet: 30 / (36/42) is exactly 35, so the figure sits on a rounding edge (with the printed 0.857 it would be 36, 58 slices and 34 animals).
4. **The cross and the size per arm are carried as choices with counted consequences** (A.4): the cross moves litters and never animals; the size per arm moves animals by 4 for each added animal per arm (A1 and A2, as D3 prices it) and litters with it. At 22 per arm (0.80 at 1.0 SD on the design's basis) pup Stage 1 is 132 animals and 39 / 78 / 52 litters; at 24 per arm 140 animals and 42 / 83 / 55 litters.
5. **Programme sums** (A.1) stay as printed at 8 per arm; at another size per arm every column moves by exactly +4 (n - 8) counted-only and scheduled alike (the pup row has no spares). The slice columns do not move: 19, 33, 43, 58 are the same four animal counts.
6. **Sharing re-tested for the pup and slice rows** (A.2): 28 candidates (SC26 added and rejected), 16 rejected, 12 kept; **SC5's litters change** (X3 and the size per arm added; one cross per question), **SC2 loses one of its reasons** (X2 and X3 produce Cre-negative wild-type pups) and stays rejected; SC13 and every other pup or slice row are unchanged; no new saving appears.
7. **Decisions** (Table C): 28 decisions and 12 information requests as in v1.3; the numbers of D3, D4, D6, D8 and D14 changed; **PQ8** (the cross) is new among the partner questions.
8. **Index** (`PARTNER_INDEX_V3_3_20261204.md`): cut to one page by moving definitions and the sharing detail into this sheet (B.3, A.2); every decision and every partner question stays reachable by a pointer.
9. Unchanged from v1.3: the replacement row (with and without the late arm), the sixth row, the RNA row, the null-litter table, SC1 and SC3 to SC25 apart from SC2 and SC5, D1 to D2, D5, D7, D9 to D13, D15 to D25, L1 to L13.

"""
between("## 0. What changed from version 1.2.1", "## Part A. Joint resource plan", sec0)

# ------------------------------------------------------------------ A.1 programme view
rep("Counted-only = myelin 24 and replacement as above; scheduled = myelin 32 (with 8 sentinels) and the replacement's scheduled animals. Every difference between the columns is +11 counted-only and +13 scheduled (the replacement delta; nothing else moves).",
    "Counted-only = myelin 24 and replacement as above; scheduled = myelin 32 (with 8 sentinels) and the replacement's scheduled animals. The sums are at 8 per arm in the pup brief (76 animals); at another size per arm n every column moves by +4 (n - 8) in both measures (A.4). Every difference between the v1.2.1 and v1.3 columns is +11 counted-only and +13 scheduled (the replacement delta; nothing else moves).")
rep("**Slice litters**: as in 1.2.1 (19, 33, 43, 58 animals need 11, 19, 25, 34 litters at the 1/4 cross and 22, 38, 50, 67 at the 1/8 cross; a shared colony for slice and pup needs 34 to 57 at the 1/4 cross and 68 to 113 at the 1/8 cross).",
    "**Slice litters**: as in 1.2.1 (19, 33, 43, 58 animals need 11, 19, 25, 34 litters at the 1/4 cross and 22, 38, 50, 67 at the 1/8 cross), and "
    + ", ".join(str(lit(s, "X3")) for s in (19, 33, 43, 58)) + " at the 3/16 cross (X3); a shared colony for slice and pup (Stage 1 at 8 per arm) needs 34 to 57 at the 1/4 cross, 68 to 113 at the 1/8 cross and "
    + f"{lit(40,'X3')+lit(19,'X3')} to {lit(40,'X3')+lit(58,'X3')} at the 3/16 cross; with one cross per question (pup 1/4, slice 1/8) {23+22} to {23+67} (A.4).")

# ------------------------------------------------------------------ A.2
rep("### A.2 Where one preparation could serve more than one question (27 candidates; `TABLE_B_SHARING_V1_3.tsv`; the 1.2.1 verdict and value kept in a comparison column)",
    "### A.2 Where one preparation could serve more than one question (28 candidates; `TABLE_B_SHARING_V1_4.tsv`; earlier verdicts kept in comparison columns, the v1.4 re-test in the last column)")
rep("SC5 (one neuron-targeted colony for slice and pup, conditional on D14)",
    "SC5 (one neuron-targeted colony for slice and pup, conditional on D14 and now on PQ8; litters in A.4)")
rep("**Rejected (15)**: SC1, SC2, SC3, SC4a, SC7, SC8a, SC9, SC10, SC11, SC12, SC17, SC18, SC19, SC20 and the new SC23 (the sixth brief's tagged human lysate as the human source for the replacement brief's control A3: no measured amount, no mouse counterpart, a tag that changes the epitope situation).",
    "**Rejected (16)**: SC1, SC2, SC3, SC4a, SC7, SC8a, SC9, SC10, SC11, SC12, SC17, SC18, SC19, SC20, the new SC23 (the sixth brief's tagged human lysate as the human source for the replacement brief's control A3: no measured amount, no mouse counterpart, a tag that changes the epitope situation) and **the new SC26** (under the 1/8 cross, surplus Cre-positive wild-type littermates of the pup litters as the slice brief's control animals: no saving against the slice brief's own litters of that cross, and slicing is incompatible with the pup brief's time to freezing).")
rep("**The counterexample sought (same line, age and handling in two briefs) did not occur.** The late arm adds no animal that meets any rejection rule differently.",
    "**The counterexample sought (same line, age and handling in two briefs) did not occur.** The late arm adds no animal that meets any rejection rule differently.\n\n"
    "**Re-test of the pup and slice rows against the three settled cells (v1.4; Table B, last column; 19 rows tested: SC1 to SC8b, SC11 to SC14, SC16 to SC19, SC25).** Two rows change and one is added. **SC5** (shared colony): litters now by cross and by size per arm (A.4); the verdict stays KEEP, conditional (it saves one line supply and no litter). **SC2** (spare littermates as myelin wild types): its reason 'not wild type' holds for the cross of the pup brief's Section 3 and no longer for X2 and X3, where Cre-negative wild-type pups are 1/8 and 1/16 of pups; the other reasons stand (handling and video, P8 is no harvest day, myelin Stage 1 needs three arms within one wild-type litter and X2 gives under one such pup per litter), so the verdict stays REJECT. **SC26** is new and rejected. Unchanged: SC1, SC3, SC4a, SC4b, SC6, SC7, SC8a, SC8b, SC11 to SC14, SC16 to SC19, SC25 (the pup null Stage 2 uses the germline-null cross and is not scaled by D3). No animal is counted twice and no new share saves an animal; the counterexample sought (a verdict that flips under X2 or X3) did not occur.")

# ------------------------------------------------------------------ A.3 and A.4
a3 = f"""### A.3 Basis of the pup and slice numbers: settled (ADV-443; recomputed in this version)

v1.3 carried three cells as unsettled; they are settled as follows. Where a later value in the pup or slice brief differs from a number here, the later section of the brief (pup Section 19, slice Section 13) is the place to read.
1. **Pup reach basis.** Two one-sided t tests at 0.05 each, true difference zero, margin 1.0 SD. On the basis the brief's design runs (margin = the blinded SD of the first 5 pairs, which are inside the final sample): **0.163 / 0.466 / 0.652 / 0.766 / 0.837** at 8 / 12 / 16 / 20 / 24 per arm (Monte Carlo, 2,000,000 repetitions per cell; printed 0.16 / 0.47 / 0.65 / 0.77 / 0.84). With 10 extra pilot animals: 0.247 / 0.466 / 0.630 / 0.741 / 0.815. With a known SD: 0.235 / 0.534 / 0.737 / 0.856 / 0.923. The gap at 8 per arm is the nesting (pilot = 10 of the 16 animals); using the within-genotype SD instead of the blinded SD gives 0.203 at 8 per arm and 0.640 / 0.747 / 0.817 at 16 / 20 / 24. Smallest size per arm for 0.80: margin 0.75 / 1.0 / 1.5 SD: **40 / 22 / 10** nested (simulated 0.808, 0.805, 0.835), 41 / 24 / 11 extra pilot, 32 / 18 / 9 known SD. The log-DI figures of the brief's Section 8 are functions of the true SD and are not tied to the pilot (pup Section 19.1).
2. **Pup control classes.** Exact enumeration of the 16 gamete pairs: the cross of the pup brief's Section 3 (X1: a Cre-positive floxed/wild-type parent and a floxed/floxed parent) gives four classes of 1/4 each (Cre-positive floxed/floxed = knockout, Cre-positive floxed/wild-type, Cre-negative floxed/floxed, Cre-negative floxed/wild-type); Cre on the other parent gives the same classes. The three non-knockout classes of the brief's Section 4 are all produced; the Cre-positive wild-type class of its Section 15 cannot occur. **X2** (two floxed/wild-type parents, one Cre-positive): knockouts 1/8, Cre-positive wild type 1/8, Cre-negative wild type 1/8. **X3** (both Cre-positive): knockouts 3/16, Cre-positive wild type 3/16, Cre copy number varies between pups. Litters for 8 knockouts 5 / 10 / 7 and for the 40 knockouts of Stage 1 **23 / 46 / 31** (X1 / X2 / X3; 7 pups per litter, rounded up). **The cross is the partner's choice before breeding (PQ8, D14).** Whether Cre-negative floxed/floxed pups enter the pooled control class is not needed before breeding (a quarter of every X1 litter is born that way).
3. **Slice Stage 1.** Four definitions are printed in the slice brief and its addendum. The sizing of this plan (ADV-403, v1.2.1 and later) uses **Stage 1 (AMPAR)**: vehicle, complete NMDAR block and the AMPAR arm. 33 slices and 19 animals is printed for two different designs (3 x 11 = 33 for the AMPAR Stage 1 at 9 bursting slices per arm; 13 + 4 x 5 = 33 for the graded five-arm-level design). **57 slices and 33 animals is derived, not withdrawn:** time control and complete block at 9 bursting slices (9 / (36/42) = 10.5, so 11 to cut each) and the AMPAR arm at 30 bursting slices (30 / (36/42) = 35.0, so 35 to cut): 11 + 11 + 35 = 57; 57 / 1.75 = 32.6, so 33 animals, at an assumed intra-animal correlation of 0.5; at correlation 0 (20 bursting slices, 24 to cut) 11 + 11 + 24 = 46 slices and 27 animals; verified shares 0.68 and 0.45 (assumed) give 74 and 43, 100 and 58. **Two cautions from this recompute:** 30 / (36/42) is exactly 35, so the ceiling is sensitive to the printed burst fraction (0.857 would give 36 to cut: 58 slices, 34 animals); and the 30 and 20 bursting slices are inputs of the ADV-403 sheet, not re-derived here (a plain design effect on 20 gives 27.5, not 30; the sheet's figure is a first-stable-size search). All counts are knockout slices; wild-type control slices stay unpriced (PQ2).

### A.4 Two choices with counted consequences: the pup cross (PQ8, D14) and the size per arm (D3, D4)

Pup Stage 1 = A1 to A4 plus S1. D3 prices the size per arm for A1 and A2 only: animals = 76 + 4 (n - 8), knockouts = 40 + 2 (n - 8), controls = 36 + 2 (n - 8); A3, A4 and S1 stay at 8 + 8, 8 + 8 and 8 + 4. Litters = knockouts / (7 x knockout share), rounded up once. Recomputed.

| n per arm | Chance of showing equivalence at 1.0 SD (nested; true difference 0) | Stage 1 animals | Knockouts | Litters X1 (1/4) | Litters X2 (1/8) | Litters X3 (3/16) |
|---|---|---|---|---|---|---|
""" + "\n".join(
    f"| {n} | {REACH[n]:.2f} | {76+4*(n-8)} | {ko(n)} | {lit(ko(n),'X1')} | {lit(ko(n),'X2')} | {lit(ko(n),'X3')} |"
    for n in (8, 12, 16, 20, 24)) + f"""
| 22 (smallest size with 0.80 at 1.0 SD, nested) | {REACH22:.3f} | {76+4*14} | {ko(22)} | {lit(ko(22),'X1')} | {lit(ko(22),'X2')} | {lit(ko(22),'X3')} |

At a margin of 0.75 SD the smallest size for 0.80 on the nested basis is 40 per arm: {76+4*32} animals, {ko(40)} knockouts, {lit(ko(40),'X1')} / {lit(ko(40),'X2')} / {lit(ko(40),'X3')} litters at X1 / X2 / X3; at 1.5 SD it is 10 per arm.

**Consequences, counted.** (a) The cross moves litters and never animals: at 8 per arm 23, 46 or 31 litters for the same 76 animals. (b) The size per arm moves both: from 8 to 22 per arm adds 56 animals and 16 litters at X1, 32 at X2, 21 at X3; the programme columns of A.1 move by +56 in both measures. (c) At 8 per arm equivalence is shown in about one trial in six when the true difference is zero (0.16), so 8 per arm is a pilot-sized reading for the equivalence statements; a partner or funder who wants a 0.80 chance at 1.0 SD pays 22 per arm. (d) Cross and size multiply for the shared colony of SC5: pup plus slice litters at 22 per arm are {lit(ko(22),'X1')+11} to {lit(ko(22),'X1')+34} (X1), {lit(ko(22),'X2')+22} to {lit(ko(22),'X2')+67} (X2) and {lit(ko(22),'X3')+lit(19,'X3')} to {lit(ko(22),'X3')+lit(58,'X3')} (X3), against 34 to 57, 68 to 113 and {lit(40,'X3')+lit(19,'X3')} to {lit(40,'X3')+lit(58,'X3')} at 8 per arm. (e) Nothing here says which cross or size is right: X1 is the cheapest and has no Cre-positive wild-type control (the brief's 'Cre-only' guard is carried by the Cre-positive floxed/wild-type class, which cannot separate Cre from heterozygosity); X2 gives a clean Cre-only control and a true wild type at twice the litters; X3 saves litters against X2 and adds a Cre copy-number difference. Chances are for the t test, not for the brief's permutation test, and all SDs are scenario values (no SD of this panel exists).

"""
between("### A.3 Basis of the pup and slice numbers", "## Part B. One decision sheet", a3)

# ------------------------------------------------------------------ Part B
rep("## Part B. One decision sheet (28 decisions + 12 information requests; `TABLE_C_DECISIONS_V1_3.tsv`)",
    "## Part B. One decision sheet (28 decisions + 12 information requests; `TABLE_C_DECISIONS_V1_4.tsv`)")
rep("Columns as in 1.2.1 plus **v1.3 change**.",
    "Columns as in 1.2.1 plus **v1.3 change** and **v1.4 change** (with the v1.3 text of any replaced cell in a comparison column). **Changed in v1.4: D3, D4, D6, D8, D14** (numbers and basis; no decision added or removed).")
rep("D3, D4, D6, D2, D19, D20 are one equivalence-and-reach family;",
    "D3, D4, D6, D2, D19, D20 are one equivalence-and-reach family (D3 and D14 meet in the pup litters, A.4);")
rep("### B.2 Questions for the partner (PQ1 to PQ3 as in 1.2.1; PQ4 to PQ7 new; each is a question, none is a request to do work)",
    "### B.2 Questions for the partner (PQ1 to PQ3 as in 1.2.1; PQ4 to PQ7 as in 1.3; **PQ8 new in 1.4**; each is a question, none is a request to do work)")
rep("- **PQ7** (raised by the sixth brief): which functional readout of WWOX does the laboratory hold for each of the first WW domain and the catalytic domain, and does any candidate interference control depress it?",
    "- **PQ7** (raised by the sixth brief): which functional readout of WWOX does the laboratory hold for each of the first WW domain and the catalytic domain, and does any candidate interference control depress it?\n"
    f"- **PQ8** (raised by the pup brief's control classes): which cross would the laboratory use for the neuron-targeted line, given that a cross with one floxed/floxed parent gives knockouts at 1/4 and no Cre-positive wild-type pup, and a cross of two floxed/wild-type parents gives knockouts at 1/8 (one Cre-positive parent) or 3/16 (both Cre-positive, Cre copy number differing between pups) with Cre-positive wild-type pups as frequent as knockouts? Counted consequence for pup Stage 1 at 8 per arm: 23, 46 or 31 litters (A.4). An answer decides D14 and the control set; it requests no work.")

rep("### B.3 Vocabulary for a reader without the programme\nAs in 1.2.1, plus:",
    "### B.3 Vocabulary for a reader without the programme\nAs in 1.2.1, plus (v1.4: the definitions that the index no longer carries are kept here):")
rep("**qualification** (runs with no variant that measure the spread); **EQUIVALENT / ADVERSE** (the sixth brief's labels against M).",
    "**qualification** (runs with no variant that measure the spread); **EQUIVALENT / ADVERSE** (the sixth brief's labels against M); **X1, X2, X3** (the crosses of A.3 item 2: X1 one floxed/floxed parent, knockouts 1/4; X2 two floxed/wild-type parents, one Cre-positive, 1/8; X3 both Cre-positive, 3/16); **nested pilot** (the 5 pilot pairs are part of the final sample, not extra animals); **Stage 1 (AMPAR)** (vehicle, complete NMDAR block and the AMPAR arm of the slice brief); **chance of showing equivalence** (the probability, with a true difference of zero, that the 90 percent interval of the difference lies inside the margin; called 'power' in some earlier lines); **Stage 1 / null Stage 2 (pup brief)**, **first fill / pilot pairs**, **counted / scheduled animal**, **sentinel**, **calibration pups**, **mode G / R**, **rate rule**, **activity index**, **engagement floor**, **order sheet**, **null floor** and **UNCONFIRMED** as in the index v3.2 (kept unedited beside this version).")

# ------------------------------------------------------------------ limits and operator note
rep("Counts are the briefs' planning values (the pup and slice bases are provisional, section A.3) (7 pups per litter, one quarter null, 1.75 slices per animal);",
    "Counts are the briefs' planning values (7 pups per litter, one quarter null in the late-arm and slice rows, 1.75 slices per animal); the pup litters of A.4 assume Mendelian crosses without selection, 7 pups per litter and that only A1 and A2 scale (D3), and count knockouts only (control availability per cross was not tested beyond the class shares); the pup reach figures are a t test by Monte Carlo (the brief's own test is a permutation test) and rest on scenario SDs; the slice Stage 1 counts take the 30 and 20 bursting slices from the ADV-403 sheet without re-deriving them; the late arm's and sixth brief's rows are as in v1.3;")
rep("2. **Dependency, status:** the consolidated cold read of the pup and slice briefs (ADV-440) landed on main after this version's recompute began (not before, so its Current-values boxes were not applied to the numbers); its three unresolved cells are named in section A.3 and carried with their alternative, not settled. If the briefs' owners resolve them, the pup and slice rows of Tables A and C and the programme-sum columns are the only places to update.",
    "2. **Dependency, status:** the three cells that v1.3 carried as unsettled are settled here from ADV-443 and recomputed (A.3). Two things are left as choices, not settled: the pup cross (PQ8, D14) and the size per arm (D3, D4), both with counted consequences (A.4). If the briefs' owners change the pup or slice sizing again, the pup and slice rows of Tables A and C, A.4 and the programme-sum columns are the only places to update.")

# ------------------------------------------------------------------ write
path = os.path.join(OUT, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_4_20261204.md")
open(path, "w", encoding="utf-8").write(text)
print("written", len(text.encode()), "bytes")
