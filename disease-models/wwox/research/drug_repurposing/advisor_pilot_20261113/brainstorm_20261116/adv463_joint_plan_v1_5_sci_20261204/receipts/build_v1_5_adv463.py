#!/usr/bin/env python3
"""ADV-463: build joint plan and decision sheet v1.5 and Tables A, B, C from v1.4 by asserted replacement.

v1.4 files are read only. Every replacement asserts its expected count. Tables are processed as raw
tab-separated lines (no quote handling) so that untouched cells stay byte-identical.
Hypothesis level; not medical advice; no dose, amount or concentration; no individual detail.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BS = os.path.dirname(OUT)
V14 = os.path.join(BS, "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204")
SHEET14 = os.path.join(V14, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_4_20261204.md")
TA14 = os.path.join(V14, "TABLE_A_RESOURCES_V1_4.tsv")
TB14 = os.path.join(V14, "TABLE_B_SHARING_V1_4.tsv")
TC14 = os.path.join(V14, "TABLE_C_DECISIONS_V1_4.tsv")

SHEET15 = os.path.join(OUT, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_5_20261204.md")
TA15 = os.path.join(OUT, "TABLE_A_RESOURCES_V1_5.tsv")
TB15 = os.path.join(OUT, "TABLE_B_SHARING_V1_5.tsv")
TC15 = os.path.join(OUT, "TABLE_C_DECISIONS_V1_5.tsv")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rep_once(text, old, new, label):
    n = text.count(old)
    assert n == 1, f"{label}: expected 1 occurrence, found {n}"
    return text.replace(old, new)


# ----------------------------------------------------------------------------------------------
# SHEET
# ----------------------------------------------------------------------------------------------
sheet = open(SHEET14, encoding="utf-8").read()

sheet = rep_once(sheet, "# Joint resource plan and funder decision sheet, version 1.4: six collaborator briefs (2026-12-04)",
                 "# Joint resource plan and funder decision sheet, version 1.5: six collaborator briefs (2026-12-04)", "title")

# header paragraph (line 3), by substring
sheet = rep_once(sheet,
    "Version 1.4 is the draft for the operator's decision that replaces version 1.3 and its partner index 3.2; **versions 1.3 and 1.2.1 and indexes 3.2 and 3.1 are kept unedited beside it.**",
    "Version 1.5 is the draft for the operator's decision that replaces version 1.4; its partner index is version 3.4 (written after version 1.4 and not edited here). **Versions 1.4, 1.3 and 1.2.1 and indexes 3.3, 3.2 and 3.1 are kept unedited beside it.**", "hdr1")
sheet = rep_once(sheet,
    "**A1** is the addendum A1 to the replacement brief (the optional late arm and the route as a recorded field, version 1.1); **INT** is the sixth brief (variant interference test, version 1.1); `KEY:n` is line n of that file.",
    "**A1** is the addendum A1 to the replacement brief (the optional late arm and the route as a recorded field, version 1.1); **A1-INT** is a different document with a similar name, the addendum A1 to the sixth brief (two in-frame exon-deleted products; version 1.1 is the one counted here and a version 1.2 is in preparation); **INT** is the sixth brief (variant interference test): `INT:n` is line n of its version 1.1 (as in version 1.4) and **`INT3:n`** is line n of its version 1.3, used only where this sheet states a figure from version 1.3; `KEY:n` is line n of that file.", "hdr2")
sheet = rep_once(sheet,
    "Tables sent with this sheet: `TABLE_A_RESOURCES_V1_4.tsv`, `TABLE_B_SHARING_V1_4.tsv`, `TABLE_C_DECISIONS_V1_4.tsv` (each keeps the earlier columns and adds a v1.4 column; a replaced cell keeps its v1.3 text in a comparison column). Partner-facing page: `PARTNER_INDEX_V3_3_20261204.md`.",
    "Tables sent with this sheet: `TABLE_A_RESOURCES_V1_5.tsv`, `TABLE_B_SHARING_V1_5.tsv`, `TABLE_C_DECISIONS_V1_5.tsv` (each keeps every earlier column and adds a v1.5 column; a cell replaced in v1.5 keeps its v1.4 text in a comparison column, and the v1.3 text replaced in v1.4 stays in its own column). Partner-facing page: `PARTNER_INDEX_V3_4_20261204.md`.", "hdr3")

# new section 0 and renaming of the old one
NEW0 = """## 0. What changed from version 1.4 (may be skipped: the sheet is complete without it)

Four landings of 2026-12-04 changed what the sheet must say; nothing else was edited. Every count below was recomputed by script (`receipts/recount_sixth_row_adv463.py`, own quadrature written before the brief's script was opened) or is quoted from its source with its label.

1. **Question 3 and the stored remainder** (PQ3, L9, SC14 and the line of A.2 that named a "stored P17 lysate"). The pup brief keeps, for each animal, the fronto-parietal cortex block of the right hemisphere in two assay aliquots (P, L) and a "remaining right hemisphere (hippocampus, cerebellum, rest)" as a frozen archive at its lowest priority (PUP:74-78); it does not say whether that remainder is stored whole or split, nor whether midbrain, brainstem or other cortex are in "rest", and no experiment has run. Index version 3.4 therefore asks which of the replacement brief's five regions the laboratory could hold frozen and separated by landmark from the pup brief's own P17 null animals. The sheet now says the same; whether any P17 null cortex is spare beyond the two aliquots is stated as a second clause of PQ3 (it is not in the index).
2. **Sixth row to brief version 1.3** (A.1; D24): qualification 12 to 14 conditions per run (48 to 56 in all), k = 7 added to the grid, the reach on 35 / 28 / 21 rows (version 1.1 had 20, without the fourth question's rows) and the GO gate (the depressor V3b must sit on the per-molecule Tier-2 signal). The counts after qualification (138 / 184 / 230 / 276 / 322 / 368) did not change; the totals in all, the k needed per spread and the likelihood of a GO did.
3. **Two options added with counts and two new ids** (A.5; Table C D26, D27): the exon-deleted products addendum of the sixth brief (A1-INT; none, step A only, full in stage 2, own stage) and the T4 allele block (residues 1 to 352). No existing id is renumbered or removed.
4. **Reach of the strategy matrix** (A.6): version 1.4 carried no statement of it; v1.5 states it once on the narrowed basis (88 of 110 cells reached; 3 of 81 outside the null column with any in-class datum = 3.7 percent; 21 of the 23 added reached cells conditional) and names the first-printed basis (95 of 110), which is not to be compared with it.
5. **Sharing re-tested for the rows these changes touch** (A.2; Table B last column): six rows selected by script (SC14, SC18, SC21 to SC24); SC14 rewritten, verdict unchanged (conditional); the other five unchanged. 28 candidates, 16 rejected, 12 kept, as before.
6. **Decisions**: 30 decisions and 12 information requests (D26 and D27 added, both the funder's); the numbers of D24 and the text of L9 changed.
7. Unchanged from v1.4: every other cell of Tables A, B and C (byte-identical; checked by script), the pup and slice numbers (A.3, A.4), the programme sums, the replacement row and the RNA row.

## 0b. What changed from version 1.3 to 1.4 (kept as written in version 1.4)"""
sheet = rep_once(sheet, "## 0. What changed from version 1.3 (may be skipped: the sheet is complete without it)", NEW0, "sec0")

sheet = rep_once(sheet, "### A.1 Per brief (full rows in `TABLE_A_RESOURCES_V1_3.tsv`)",
                 "### A.1 Per brief (full rows in `TABLE_A_RESOURCES_V1_5.tsv`; v1.4 pointed at the V1_3 file name by mistake)", "A1head")
sheet = rep_once(sheet, "the replacement row is rewritten for A1; the sixth row is new.",
                 "the replacement row is rewritten for A1; the sixth row is new in v1.3 and is rewritten in v1.5 to the sixth brief's version 1.3.", "A1intro")

sheet = rep_once(sheet,
    "the sixth brief's 186 to 416 conditions and its 10 to 20 independent runs stand beside the sums, not in them.",
    "the sixth brief's 186 to 424 conditions (k = 3 to 8; qualification 48 to 56) and its 10 to 20 independent runs stand beside the sums, not in them.", "progsum")

# sixth row paragraph
old_six_start = "**Sixth row (INT), zero animals; unit: the independent run**"
i0 = sheet.index(old_six_start)
i1 = sheet.index("\n", i0)
old_six = sheet[i0:i1]
assert old_six.endswith("No calendar is stated (UNCONFIRMED).")
NEW_SIX = ("**Sixth row (INT, brief version 1.3), zero animals; unit: the independent run** (wells are never replicates; at least two wells per condition, INT3:15): qualification with no variant, 4 runs x 12 conditions with one candidate interference control (13 or 14 with two or three) = **48 to 56**, after a one-off titration of the wild-type input; then P47T (19 conditions per run x k runs), then G372R and Q230P together (27 per run x k); k is fixed per stage after qualification (floor 3; grid 3 to 8, **7 included**; INT3:81,163). "
 "Conditions after qualification, in all with qualification (48 / 56), independent runs: k = 3: 138, 186 / 194, 10; k = 4: 184, 232 / 240, 12; k = 5: 230, 278 / 286, 14; k = 6: 276, 324 / 332, 16; **k = 7: 322, 370 / 378, 18**; k = 8: 368, 416 / 424, 20 (recomputed by script from the brief's per-run counts; 48, the one-candidate-control figure, is the one that the index and the operator page print). "
 "**Reach** (brief Table 3, INT3:149-159; rebuilt here by own quadrature, every printed cell reproduced within 0.004): the whole-allele EQUIVALENT product over all the rows an allele has (35 rows with two readout domains, 28 with one, 21 with Tier 1 only; version 1.1 counted 20 and left out the fourth question's rows, which a GO needs) reaches 0.80 at k = 4 / 5 / 6 / 7 / above 8 for a planning SD of 0.06 / 0.08 / 0.10 / 0.12 / 0.15 (28 rows: the same; 21 rows: 4 / 4 / 5 / 7 / above 8). At k = 3 the product is 0.54 at SD 0.06 and 0.03 at SD 0.08 (version 1.4 printed 0.70 and 0.13, which are the 20-row values). Three runs are the floor for a stage that can only find ADVERSE, not a size at which a GO is likely; independence of rows is assumed (a lower bound). "
 "**A GO needs all of** (INT3:131,169): the domain's Tier-2 readout qualified (V1(b)); the depressor V3a; the depressor V3b on that domain's **per-molecule** Tier-2 signal (a depressor seen only on the amount, or on the un-normalised signal, does not count); and an allele and readout inside the scope (WW1 partner engagement per total tag A for P47T; the WW1-access question only for G372R; Q230P is Tier 1 only and never returns a GO; a readout that depends on the catalytic domain cannot be qualified today). The Tier-2 readout and the laboratory's per-domain function readout are not built (L13). No calendar is stated (UNCONFIRMED).")
sheet = sheet[:i0] + NEW_SIX + sheet[i1:]

sheet = rep_once(sheet, "### A.2 Where one preparation could serve more than one question (28 candidates; `TABLE_B_SHARING_V1_4.tsv`; earlier verdicts kept in comparison columns, the v1.4 re-test in the last column)",
                 "### A.2 Where one preparation could serve more than one question (28 candidates; `TABLE_B_SHARING_V1_5.tsv`; earlier verdicts kept in comparison columns, the v1.5 re-test in the last column)", "A2head")

# SC14 bullet
j0 = sheet.index("- **SC14, with a condition added:**")
j1 = sheet.index("\n", j0)
old_sc14 = sheet[j0:j1]
assert "stored P17 lysate" in old_sc14
NEW_SC14 = ("- **SC14, rewritten in v1.5 to the index v3.4 reading, its v1.4 conditions kept:** the pup null Stage 2's P17 right-hemisphere remainder (what is left after the fronto-parietal cortex block has gone to aliquots P and L; the pup brief names it \"hippocampus, cerebellum, rest\", a frozen archive at its lowest priority, and does not say whether it is stored whole or split or what \"rest\" holds; PUP:74-78) as an older null sample for the replacement brief, **in whichever of the five regions the laboratory can hold frozen and separated by landmark** (PQ3), conditional on D7, PQ3 and **D22**: if the late arm is carried and the gate shows untreated nulls alive at P20, the brief's own P20 null group (3 animals) reads the P20 floor directly and the stored sample adds nothing at P20 (and none at P30, 13 days away); the 1.2.1 value (two days older than the P15 nulls) stands only if the arm is not carried, the gate fails, or no P20 null group is run. The v1.4 words \"stored P17 lysate\" are withdrawn (aliquot P is a protein lysate that the pup brief's own assays use). For the cortex of the five the share is zero unless some of the cortex block is spare beyond aliquots P and L (PQ3, part b).")
sheet = sheet[:j0] + NEW_SC14 + sheet[j1:]

# new re-test paragraph after the v1.4 re-test paragraph
k0 = sheet.index("**Re-test of the pup and slice rows against the three settled cells (v1.4;")
k1 = sheet.index("\n", k0)
RETEST15 = ("\n\n**Re-test for v1.5 (Table B, new last column; rows chosen by script, not by judgement: every row whose cells outside the comparison columns name the remainder, a lysate, an archive, PQ3, L9, an INT line or the sixth brief's constructs; six rows: SC14, SC18, SC21, SC22, SC23, SC24).** **SC14** is rewritten to the v3.4 reading and keeps its verdict (KEEP, conditional on D7, PQ3 and D22); its saving is an older null sample in the regions the laboratory can hold separated, and none for cortex unless some is spare (PQ3, part b). **SC18** (the replacement brief's region-by-region protein method shared with the pup brief's protein aliquot) concerns aliquot P, which belongs to the cortex block, not the remainder: unchanged. **SC21 to SC24** were re-read for the two options of A.5: the exon-deleted products and the T4 block use constructs that the RNA brief's follow-on (wild type, G137E, Q230P, P252A, P282A) does not, ask for no neural stage and add no measured human source, so SC21, SC23 and SC24 are unchanged; SC22 (list only) gains a second use (A1-INT, A10: the three N-terminal reagents of the census are the only ones that can read the products) and may need one line for the T4 block, which was not checked against the reagent census. No verdict flips; 28 candidates, 16 rejected, 12 kept; no new saving, and no animal is counted twice. The counterexample sought (a verdict that flips when the remainder is read as the pup brief states it, or when a sixth-brief option adds a shared preparation) did not occur. The other 22 rows were not re-tested.")
sheet = sheet[:k1] + RETEST15 + sheet[k1:]

# A.5 and A.6 after A.4 (before Part B)
NEW_A5A6 = """### A.5 Two options added to the sixth brief, with counted consequences (v1.5; D26, D27)

Both add cell conditions only: no animal, litter or slice moves. Added conditions are counted after qualification, on top of the brief's own (k = 3 / 4 / 5 / 6 / 7 / 8: 138 / 184 / 230 / 276 / 322 / 368); recomputed by script from the per-run counts of the sources (A1-INT, A6; the T4 table of the record-check note). A1-INT is counted at its version 1.1; a version 1.2 is in preparation (its stated changes are wording and the rule that sends a pelleted product with a not-shown row to X9, not counts; not checked here against the counts).

| Option | Added per run | k = 3 | k = 4 | k = 5 | k = 6 | k = 7 | k = 8 | New constructs | Independent runs in all |
|---|---|---|---|---|---|---|---|---|---|
| A1-INT step A only (both products read alone, in stage 1) | 4 | +12 | +16 | +20 | +24 | +28 | +32 | +4 | unchanged (10 at k = 3, 14 at k = 5) |
| A1-INT full arm in stage 2 (Option 1), both products | 16 | +48 | +64 | +80 | +96 | +112 | +128 | +4 | unchanged |
| A1-INT own stage (Option 2), both products | 27 | +81 | +108 | +135 | +162 | +189 | +216 | +4 | 4 + 3k: 13 at k = 3, 19 at k = 5 (instead of 10, 14) |
| T4 allele block (residues 1 to 352), in stage 2 | 8 | +24 | +32 | +40 | +48 | +56 | +64 | +2 | unchanged |
| A1-INT full arm plus T4 block (they share no arm, so they add) | 24 | +72 | +96 | +120 | +144 | +168 | +192 | +6 | unchanged |

Step B for one product that passes adds 6 per run (+18 at k = 3, +30 at k = 5). With the full arm in stage 2 the conditions after qualification are 186 at k = 3 and 310 at k = 5 (234 and 358 in all with 48 of qualification; step A only: 150 and 250 after qualification). The arm does not raise k (A1-INT, A6); k is set once per stage from the measured spread. **Scope:** the brief's GO is on P47T and G372R only, and neither option can return a GO: A1-INT returns descriptions of amount, solubility and WW1 partner engagement of two deleted products (never that a product is useful); the T4 block is outside the GO scope unless a dated scope line says otherwise. The justification of the T4 block is the nonsense-escape class and the product question, not any T4 record (no T4 record is a WWOX-confined, defined-breakpoint, WWOX-phenotype-labelled exon 9 deletion: record-check note ADV-456). **No addendum text for the T4 block exists** (content search of the brainstorm folder, 2026-12-04: only the matrix, the record-check note and its scripts), so D27 can be answered only as a wish to have one written.

### A.6 Reach of the strategy matrix on the narrowed basis (new in v1.5; quoted from the operator page v3.1 and its recount, not recomputed here)

Version 1.4 carried no statement of this reach (not found after: the strings "matrix", "110", "in-class", "reached", "OTH", "T4", "88 of", "95 of" (0 hits each) and "T3" (1 hit, a decision-proposal id, not the matrix column) in the version 1.4 sheet and its three tables, 2026-12-04; the only "reach" of that sheet is the statistical reach of the pup and sixth-brief designs). It is stated here once, with its basis, because the operator page and the sheet would otherwise be read on different bases. A line is *reached* in a cell of the matrix of genetic-change kinds if it could apply there; this says nothing about whether it works. **On the narrowed sterol basis of the v2.1 page: 88 of 110 cells are reached** (65 of 88 before the matrix grew: the "other" column was split and two columns added), **81 outside the null column**; of the 23 reached cells added by the new columns, **21 are conditional and 2 are unconditional** (the generic seizure line; net of the split column, an inference). **3 of the 81 (3.7 percent) have any prior WWOX-deficient datum of that kind, and none of the 3 shows that a line works.** On the matrix as first printed (the sterol line with seven kinds) the same count is 95 of 110 (69 of 88): a different basis, not comparable with 88. The T3 column is split into three named types (T3a donor-region deletions, coded to the splice-site column; T3b partial-exon records; T3c intronic RNA-affecting deletions, the only coded column) and no T3 or T4 cell changes (0 of 22: record-check note ADV-456). All counts are cells of lines by allele kind, not alleles or persons.

"""
anchor = "## Part B. One decision sheet (28 decisions + 12 information requests; `TABLE_C_DECISIONS_V1_4.tsv`)"
sheet = rep_once(sheet, anchor, NEW_A5A6 + "## Part B. One decision sheet (30 decisions + 12 information requests; `TABLE_C_DECISIONS_V1_5.tsv`)", "partB")

# Part B intro paragraph
b0 = sheet.index("Columns as in 1.2.1 plus **v1.3 change** and **v1.4 change**")
b1 = sheet.index("\n", b0)
old_b = sheet[b0:b1]
assert old_b.endswith("Deferred: D9 (after the block-curve pilot), D12 (optional, blocks nothing), D15 (later stages).")
NEW_B = ("Columns as in 1.2.1 plus **v1.3 change**, **v1.4 change** and **v1.5 change** (with the v1.4 text of any cell replaced in v1.5 in a comparison column; the v1.3 text replaced in v1.4 stays in its own column). **Changed in v1.4: D3, D4, D6, D8, D14. Changed in v1.5: D24 and L9; added: D26 and D27** (no id renumbered or removed). Owners of the 30 decisions: 20 funder (D2 to D10, D13, D15, D18 to D24, D26, D27; D5, D13, D18 and D21 with the laboratory, D22 with the replacement brief's owner, D26 with the sixth brief's owner, D23 acknowledged by the funder on the laboratory's proposal, D9 funder or laboratory), 3 brief owners (D12, D14, D16), 7 laboratory (D11 with its cost to the funder, L2a, L2b, L7, L9, L10a, L10b). Information requests: funder D1, D17, D25 (order-sheet content lists); laboratory L1, L3, L4 (duplicate of D5), L5, L6 (pointer to MYE:175), L8, L11, L12, L13. Deferred: D9 (after the block-curve pilot), D12 (optional, blocks nothing), D15 (later stages), D27 (no addendum text exists).")
sheet = sheet[:b0] + NEW_B + sheet[b1:]

sheet = rep_once(sheet,
    "**D24** the number of runs per variant stage: the floor of 3 (186 conditions, 10 runs; a whole-allele GO unlikely) or the k that the measured spread requires (232 to 416 conditions, 12 to 20 runs).",
    "**D24** the number of runs per variant stage: the floor of 3 (186 to 194 conditions in all, 10 runs; a whole-allele GO unlikely) or the k that the measured spread requires (k of 4 to 7 at planning SD 0.06 to 0.12, 232 to 378 conditions in all, 12 to 18 runs; above 8 at 0.15). **D26** (new in v1.5) carry the exon-deleted products addendum of the sixth brief: none, step A only, the full arm in stage 2, or an own stage (+12 to +81 conditions at k = 3, +20 to +135 at k = 5; no animal; A.5). **D27** (new in v1.5) the T4 allele block as an optional block of the sixth brief: none, or the block (+24 conditions at k = 3, +40 at k = 5, +2 constructs; no addendum text exists yet; outside the GO scope).", "newdec")

sheet = rep_once(sheet,
    "D23 and D24 are one reach family of the sixth brief (the margin and the runs set the same SD limit).",
    "D23 and D24 are one reach family of the sixth brief (the margin and the runs set the same SD limit); D24, D26 and D27 are one family of added runs and conditions.", "overlaps")

sheet = rep_once(sheet,
    "### B.2 Questions for the partner (PQ1 to PQ3 as in 1.2.1; PQ4 to PQ7 as in 1.3; **PQ8 new in 1.4**; each is a question, none is a request to do work)",
    "### B.2 Questions for the partner (PQ1 and PQ2 as in 1.2.1; **PQ3 rewritten in 1.5 to index version 3.4**; PQ4 to PQ7 as in 1.3; PQ8 new in 1.4; each is a question, none is a request to do work)", "B2head")

p0 = sheet.index("- **PQ1** (null share at P0-P1")
p1 = sheet.index("\n", p0)
old_pq = sheet[p0:p1]
assert "can the stored right-hemisphere remainder be dissected" in old_pq
NEW_PQ = ("- **PQ1** (null share at P0-P1 and at P5-P12 for the null line the laboratory would use, or \"none held\") and **PQ2** (wild-type control slices in slice Stage 1): wording and reasons as in 1.2.1, section B.2.\n"
 "- **PQ3** (index version 3.4, question 3; rewritten in v1.5 -- v1.4 asked \"can the stored right-hemisphere remainder be dissected to the replacement brief's five regions\", which assumed a stored, undissected remainder that the pup brief does not state). **(a)** The pup brief's null Stage 2 (if it runs) would keep, in its P17 arm, a frozen archive of each null animal's right hemisphere after that animal's fronto-parietal cortex block has gone to the brief's own two assay aliquots (P, L); the brief names this remainder \"hippocampus, cerebellum, rest\" and does not say whether it is stored whole or split, nor whether midbrain, brainstem or any other cortex are in \"rest\" (PUP:74-78). The replacement brief reads five dissected regions (cortex, hippocampus, midbrain, brainstem, cerebellum). Which of the five could the laboratory hold frozen and separated by landmark, from the pup brief's own P17 null animals, as an older null sample for that brief's floor (two days older than its P15 nulls; no P20 or P30)? **(b) Asked in this sheet only (the index does not carry it):** for the cortex of the five, the only P17 null cortex that the pup brief produces is the block that its own assays use (aliquots P and L); would any of it be spare after those assays? No document says. An answer to (a) decides what L9 may offer (SC14); an answer to (b) decides whether cortex is among the regions; neither requests any work.")
sheet = sheet[:p0] + NEW_PQ + sheet[p1:]

sheet = rep_once(sheet,
    "**null floor** and **UNCONFIRMED** as in the index v3.2 (kept unedited beside this version).",
    "**null floor** and **UNCONFIRMED** as in the index v3.2 (kept unedited beside this version). Added in v1.5: **A1-INT** (the addendum to the sixth brief for the two in-frame products of the exon 6 to 8 and the exon 7 deletions; not the replacement addendum A1); **step A / step B** (A1-INT: the product read alone / its interference rows); **T4 block** (a product ending at residue 352, the sixth brief's optional allele block); **GO gate** (the four conditions of INT3:131); **per-molecule Tier-2 signal** (partner engagement per total tagged wild-type protein, the quantity the brief's third statement tests); **remainder (pup brief)** (the right hemisphere less the cortex block that goes to aliquots P and L, frozen as an archive); **reached cell** (a line could apply in that cell of the strategy matrix; not that it works).", "B3")

sheet = rep_once(sheet,
    "the late arm's and sixth brief's rows are as in v1.3;",
    "the late arm's rows are as in v1.3; the sixth brief's row is rewritten to its version 1.3 (own quadrature, standard library, independence of rows assumed; reach rests on scenario SDs, no SD of this assay is held);", "lim1")
sheet = rep_once(sheet,
    "the sixth brief's whole-allele reach figures are the brief's (independence assumed; not re-run here);",
    "the sixth brief's whole-allele reach figures were re-derived in v1.5 and agree with the brief's Table 3 (independence assumed);", "lim2")
sheet = rep_once(sheet,
    "The replacement brief's line and the line behind the pup null are unverified. No outside contact.",
    "The replacement brief's line and the line behind the pup null are unverified. A1-INT is counted at version 1.1 (version 1.2 in preparation); no text of the T4 block exists; the reach of the strategy matrix (A.6) is quoted, with its basis, from the operator page v3.1 and its recount and was not recomputed; the sharing re-test of v1.5 covers six rows chosen by script, not all 28; the remainder is read as the pup brief states it (PUP:74-78), and what the laboratory holds is the question, not a finding. No outside contact.", "lim3")

sheet = rep_once(sheet,
    "3. **Wording not applied (left to the authors):**",
    "3. **Agreement with the operator page v3.1 (ADV-460B), as a sheet reader sees it:** every count of its five choices is reproduced here (pup 76 / 132 / 140 animals and 23 / 39 / 42 litters, 10 / 22 / 40 per arm at 1.5 / 1.0 / 0.75 SD, crosses 23 / 46 / 31 and 39 / 78 / 52; A1-INT +12 / +20, +48 / +80 with 186 / 310 and 234 / 358, +81 / +135 with 13 / 19 runs, +4 constructs; the T4 block +24 / +40; 138 / 230 after qualification and 186 / 278 in all at 48 of qualification) and its reach statement (A.6). Three things differ in range, not in value: the page prints 48 of qualification (one candidate control) where brief version 1.3 and this sheet print 48 to 56; the page does not carry k = 7 or the 35-row basis; the page puts the T4 block in a sentence of choice 3, the sheet makes it a separate option (D27).\n"
    "4. **For ADV, not changed here (the index and the operator page are unedited):** index v3.4 prints \"28 decisions\" and the sheet now has 30 (D26, D27 are the funder's, not the laboratory's, so no Annex code changes); index row 6 says a whole-allele result \"needs k of 4 to 8\" where brief version 1.3 gives 4 to 7 up to SD 0.12 and above 8 at 0.15; index question 7 and L13 ask for a \"functional readout per domain\" where the brief's GO needs WW1 partner engagement per total tag A and states that no readout depending on the catalytic domain can be qualified today; PQ3 part (b) is not in the index; the name \"A1\" is used for two different addenda (replacement and sixth brief), which the sheet now separates as A1 and A1-INT.\n"
    "5. **Wording not applied (left to the authors):**", "ops")

open(SHEET15, "w", encoding="utf-8").write(sheet)

# ----------------------------------------------------------------------------------------------
# TABLES (raw lines)
# ----------------------------------------------------------------------------------------------
def read_table(p):
    raw = open(p, encoding="utf-8").read()
    assert raw.endswith("\n")
    lines = raw[:-1].split("\n")
    rows = [l.split("\t") for l in lines]
    n = len(rows[0])
    assert all(len(r) == n for r in rows), "ragged table " + p
    return rows


def write_table(p, rows):
    n = len(rows[0])
    assert all(len(r) == n for r in rows)
    open(p, "w", encoding="utf-8").write("\n".join("\t".join(r) for r in rows) + "\n")


def col(rows, name):
    return rows[0].index(name)


def edit_cell(rows, rid, colname, new, cmpcol_idx, cmp_parts, require_substring=None):
    """Replace the cell wholesale; keep the old text in the comparison column as '[col] old'."""
    ci = col(rows, colname)
    hit = [r for r in rows[1:] if r[0] == rid]
    assert len(hit) == 1, rid
    r = hit[0]
    old = r[ci]
    if require_substring:
        assert require_substring in old, (rid, colname)
    assert new != old
    r[ci] = new
    cmp_parts.setdefault(rid, []).append(f"[{colname}] {old}")


def finalise(rows, v15_col, cmp_col, v15_text, cmp_parts):
    rows[0] = rows[0] + [v15_col, cmp_col]
    for r in rows[1:]:
        r.extend([v15_text.get(r[0], ""), " || ".join(cmp_parts.get(r[0], []))])


# ---- Table A --------------------------------------------------------------------------------
A = read_table(TA14)
cmpA = {}
six = [r for r in A[1:] if r[0].startswith("Variant interference test")]
assert len(six) == 1
sid = six[0][0]
edit_cell(A, sid, "totals_as_stated",
    "0 animals; unit = independent run (wells are never replicates; at least two per condition); about 16 constructs. Qualification with no variant: 4 runs x 12 conditions with one candidate interference control (13 or 14 with two or three) = 48 to 56 conditions, after a one-off titration (5 wild-type input levels x 3 harvest times, not in the sums). P47T stage: 19 conditions per run x k runs; second stage (G372R and Q230P together): 27 per run x k; k fixed per stage after qualification from the measured spread (floor 3; grid 3 to 8, 7 included). Conditions after qualification / in all with qualification (48 / 56) / independent runs / wells at two per condition (in all, 48 / 56): k = 3: 138 / 186 / 194 / 10 / 372 / 388; k = 4: 184 / 232 / 240 / 12 / 464 / 480; k = 5: 230 / 278 / 286 / 14 / 556 / 572; k = 6: 276 / 324 / 332 / 16 / 648 / 664; k = 7: 322 / 370 / 378 / 18 / 740 / 756; k = 8: 368 / 416 / 424 / 20 / 832 / 848. Whole-allele EQUIVALENT (35 rows with two readout domains; 28 with one; 21 Tier 1 only) at M = 0.80: smallest k with a product of at least 0.80 is 4 / 5 / 6 / 7 / above 8 at planning SD 0.06 / 0.08 / 0.10 / 0.12 / 0.15 (28 rows the same; 21 rows 4 / 4 / 5 / 7 / above 8); at k = 3 a GO is unlikely (product 0.54 at SD 0.06, 0.03 at 0.08; independence assumed). A GO needs V1(b), V3a, V3b on the per-molecule Tier-2 signal and an allele and readout inside the scope (P47T; G372R WW1 access only; Q230P never)",
    col(A, "v1.4 change"), cmpA, "k = 3: 138 / 186 / 10 / 372")
edit_cell(A, sid, "source", "INT3:15,81,131,143-163,169 (brief version 1.3 line numbers; v1.4 cited INT:75-79,139-149,194,198,222 of version 1.1)", col(A, "v1.4 change"), cmpA, "INT:75-79")
edit_cell(A, sid, "recomputed",
    "counts and reach re-derived in v1.5 by own script (receipts/recount_sixth_row_adv463.py, standard library, written before the brief's script was opened) from the brief's version 1.3 per-run counts and rule; the brief's Tables 1, 2 and 3 are reproduced (largest difference 0.004). An earlier placement note counted on version 1 (3 x 7 + 13 + 18 per run; 114 at k = 3) and is superseded",
    col(A, "v1.4 change"), cmpA, "counts re-derived by script from the brief's version 1.1")
edit_cell(A, sid, "label",
    "UNCONFIRMED (structure only); no variance of any WWOX cell-line readout of this design is held; the Tier-2 readout (WW1 partner engagement per total tag A) and the laboratory's per-domain function readout are not built (L13)",
    col(A, "v1.4 change"), cmpA, "UNCONFIRMED (structure only)")
finalise(A, "v1.5 change", "v1.4 text replaced (comparison)",
    {sid: "sixth row rewritten to brief version 1.3: qualification 48 to 56, k = 7 added, rows 35 / 28 / 21 (v1.4 carried 20), the GO gate with V3b per molecule; no animal, litter or slice enters any sum; the options added by D26 and D27 are in A.5 of the sheet, not in this row"}, cmpA)
write_table(TA15, A)

# ---- Table B --------------------------------------------------------------------------------
B = read_table(TB14)
cmpB = {}
edit_cell(B, "SC14", "candidate (inference unless a source is cited)",
    "Pup Stage 2 untreated P17 null tissue: the right-hemisphere remainder after the fronto-parietal cortex block has gone to aliquots P and L (the pup brief's 'hippocampus, cerebellum, rest', a frozen archive, PUP:74-78), in the regions the laboratory can hold frozen and separated by landmark (PQ3), as the replacement brief's older null floor (P20 and P30 nulls do not live, REP:241)",
    0, cmpB, "Pup Stage 2 untreated P17 null tissue (frozen archive")
ci = col(B, "rejecting or keeping observation (source)")
old = [r for r in B[1:] if r[0] == "SC14"][0][ci]
new = old
new = rep_once(new, "(PUP:78: right-hemisphere remnant, hippocampus and cerebellum, priority 4, P7 and P17 nulls; two of the five replacement regions)",
    "(PUP:74-78: the right hemisphere less the fronto-parietal cortex block, named 'hippocampus, cerebellum, rest', frozen archive, priority 4, P7 and P17 nulls; at most two of the five replacement regions are named, and whether midbrain, brainstem or other cortex are in 'rest' is not stated)", "sc14a")
new = rep_once(new, "the remnant is stored undissected ('hippocampus, cerebellum, rest', PUP:78) while REP:92-103 reads landmark-dissected regions on a standard curve",
    "the pup brief does not say whether the remainder is stored whole or split by region (PUP:78), while REP:92-103 reads landmark-dissected regions on a standard curve; the pup brief's cortex goes to aliquots P and L, which its own assays use, and whether any of it is spare is stated nowhere (PQ3, part b)", "sc14b")
new = rep_once(new, "If D7 is bought, add 'stored null lysate of the nearest older age' to L9 as an option; whether the remnant can serve is partner question PQ3.",
    "If D7 is bought, add 'an older null sample from the pup brief's P17 null animals, in the regions the laboratory holds separated' to L9 as an option; which regions can serve is partner question PQ3 (index v3.4, question 3).", "sc14c")
edit_cell(B, "SC14", "rejecting or keeping observation (source)", new, 0, cmpB, "PUP:78: right-hemisphere remnant")
RT = {
 "SC14": "RE-TESTED, TEXT REWRITTEN TO THE v3.4 READING, VERDICT UNCHANGED (KEEP, CONDITIONAL on D7, PQ3 and D22): the share is an older null sample (P17, two days older than the P15 nulls) in whichever of the five regions the laboratory can hold frozen and separated by landmark; the v1.4 words 'stored lysate' and 'undissected' are withdrawn (aliquot P is a protein lysate that the pup brief's own assays use; 'undissected' was the index's word, not the pup brief's); for cortex the share is zero unless tissue is spare beyond aliquots P and L (stated nowhere: PQ3 part b). Counterexample sought, a pup-brief line saying the remainder is stored whole or split by region or naming midbrain or brainstem as kept tissue: none (whole-file search of the pup brief, 2026-12-04: 'undissected' 0 lines; 'midbrain' 0; 'brainstem' 1 line, 233, a dropped endpoint; 'archive' 1 line, 78)",
 "SC18": "RE-TESTED, UNCHANGED: the shared method concerns aliquot P (protein), which belongs to the cortex block, not the remainder",
 "SC21": "RE-TESTED, UNCHANGED (KEEP, conditional on the null-host answer): the exon-deleted products (A1-INT, A10) and the T4 block (residues 1 to 352) use constructs that the RNA follow-on (wild type, G137E, Q230P, P252A, P282A) does not; no shared construct is added or removed",
 "SC22": "RE-TESTED, UNCHANGED (KEEP, list only): the list gains a second use under A1-INT (A10: the three N-terminal census reagents are the only ones that can read the products) and may need one line for the T4 block (which reagent epitopes lie in residues 1 to 352); not checked here against the reagent census",
 "SC23": "RE-TESTED, UNCHANGED (REJECT): the tagged human lysate has no measured amount and no mouse counterpart; neither option changes that (A1-INT, A10)",
 "SC24": "RE-TESTED, UNCHANGED (KEEP, conditional, no saving now): neither option asks for a neural stage",
}
finalise(B, "v1.5 re-test (rows chosen by script: the remainder, a lysate, an archive, PQ3, L9, an INT line or the sixth brief's constructs)", "v1.4 text replaced (comparison)", RT, cmpB)
write_table(TB15, B)

# ---- Table C --------------------------------------------------------------------------------
C = read_table(TC14)
cmpC = {}
edit_cell(C, "D24", "options as the briefs define them (cost in animals, litters, slices, preparations)",
    "k = 3 (186 to 194 conditions in all with qualification at 48 to 56; 10 independent runs): the floor; a GO for a whole allele is unlikely (product 0.54 at planning SD 0.06 and 0.03 at 0.08, on 35 rows) and a likely outcome is O8 or, where the GO gate is not met, O7. The k that reaches a product of 0.80 on 35 rows: k = 4 (232 to 240; 12 runs) at planning SD 0.06; k = 5 (278 to 286; 14) at 0.08; k = 6 (324 to 332; 16) at 0.10; k = 7 (370 to 378; 18) at 0.12; above 8 at 0.15 (k = 8: 416 to 424; 20). k is set from the measured spread before each stage and never extended (INT3:85,125,143-163)",
    col(C, "v1.4 change"), cmpC, "k = 3 (186 conditions in all")
edit_cell(C, "D24", "source", "INT3:85,125,143-163 (brief version 1.3; v1.4 cited INT:122,139-149 of version 1.1)", col(C, "v1.4 change"), cmpC, "INT:122,139-149")
edit_cell(C, "L9", "options as the briefs define them (cost in animals, litters, slices, preparations)",
    "option added by SC14 if D7 is bought: an older null sample from the pup brief's own P17 null animals, in the regions the laboratory can hold frozen and separated by landmark (PQ3; index v3.4 question 3); v1.3: if the late arm is carried (D22) and the gate shows untreated nulls alive at P20, the brief's P20 null group is a direct floor at P20 and the stored sample adds nothing there (SC14); at P30 no null lives either way",
    col(C, "v1.4 change"), cmpC, "option added by SC14 if D7 is bought: a stored null lysate")
N = len(C[0])  # before finalise
def newrow(rid, kind, status, who, decision, options, source, blocks):
    r = [""] * N
    for name, val in (("id", rid), ("kind", kind), ("status", status), ("who decides", who), ("decision", decision),
                      ("options as the briefs define them (cost in animals, litters, slices, preparations)", options),
                      ("source", source), ("blocks which first experiment", blocks)):
        r[col(C, name)] = val
    return r
D26 = newrow("D26", "DECISION", "ready to decide (counts of A1-INT version 1.1; version 1.2 in preparation)", "funder, with the sixth brief's owner",
    "whether the exon-deleted products addendum (A1-INT: the two in-frame products of the exon 6 to 8 and exon 7 deletions) goes with the sixth brief, and in which form",
    "none: the brief as printed (138 / 230 conditions after qualification at k = 3 / 5); step A only (both products read alone, in stage 1): +12 / +20 conditions; the full arm in stage 2: +48 / +80 (186 / 310 after qualification; 234 / 358 in all at 48 of qualification), independent runs unchanged; an own stage: +81 / +135 and 13 / 19 independent runs in all instead of 10 / 14; step B for one product that passes: +18 / +30; always +4 constructs; no animal, litter or slice; full table k = 3 to 8 in A.5. It can show amount, solubility and WW1 partner engagement of a deleted product, never that a product is useful, and returns no GO (outside the GO scope)",
    "A1-INT A6, A7, A10 (version 1.1); operator page v3.1 choice 3", "blocks no first experiment; does not block qualification")
D27 = newrow("D27", "DECISION", "deferred: no addendum text for the T4 block exists", "funder",
    "whether the T4 allele block (a product ending at residue 352) is offered with the sixth brief as an optional block",
    "none: the brief as printed; or the block in stage 2: +2 constructs and 8 conditions per run, +24 at k = 3, +32, +40 (k = 5), +48, +56 (k = 7), +64 (k = 8); with the A1-INT full arm +72 / +120 at k = 3 / 5; no animal; outside the brief's GO scope (P47T, G372R), so it returns a description unless a dated scope line says otherwise; its justification is the nonsense-escape class and the product question, not any T4 record; a text would have to be written first",
    "record-check note ADV-456 (table of added conditions; decision 2); A.5", "blocks no first experiment; does not block qualification")
C15 = C[:]
pos = [i for i, r in enumerate(C15) if r[0] == "D25"]
assert len(pos) == 1
C15[pos[0] + 1:pos[0] + 1] = [D26, D27]
V15C = {
 "D24": "numbers rebased on brief version 1.3: qualification 48 to 56 (totals in all), k = 7 in the grid, the k per spread on 35 rows (4 / 5 / 6 / 7 / above 8; v1.4 printed 4 / 5 / 8 on 20 rows), the product at k = 3",
 "L9": "option from SC14 reworded to the index v3.4 reading of question 3 (an older sample in the regions the laboratory can hold separated, not a 'stored lysate')",
 "D26": "new decision (new id; none renumbered); operator page v3.1 choice 3",
 "D27": "new decision (new id; none renumbered); operator page v3.1 choice 3, last sentence",
}
finalise(C15, "v1.5 change", "v1.4 text replaced (comparison)", V15C, cmpC)
write_table(TC15, C15)

print("built:", SHEET15, TA15, TB15, TC15)
for p in (SHEET14, TA14, TB14, TC14):
    print("v1.4 input sha256", sha(p)[:16], os.path.basename(p))
