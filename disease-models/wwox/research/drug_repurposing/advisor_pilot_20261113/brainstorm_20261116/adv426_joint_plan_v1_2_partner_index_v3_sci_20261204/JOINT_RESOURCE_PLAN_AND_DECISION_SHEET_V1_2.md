# Joint resource plan and funder decision sheet, version 1.2: five collaborator briefs (ADV-426, SCI, 2026-12-04)

Hypothesis level. Mouse-line, allele-class and cell-culture questions; nothing here is medical advice; no individual-level detail; no dose, regimen, titre, concentration or exposure figure of any compound or vector. Version 1.2 of the ADV-418 sheet (`../adv418_joint_plan_v1_1_partner_index_sci_20261204/JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_1.md`, five briefs), which stays unedited beside it, after the second reader of ADV-420 (`../adv420_joint_plan_v1_1_second_reader_sci_20261204/CORRECTION_LIST_ADV420_20261204.tsv`, 12 items). Every item is answered in `CORRECTION_DISPOSITION_ADV426.tsv` (11 accepted, one accepted with a limit, none rejected). Source keys as in v1.1: RNA, SLC, ADD, PUP (v1.2 of the pup brief), MYE, REP (replacement brief, sha-256 `5ff62b83c16e1edd460527d6bbc1b5867217cadbb9db207dd79a5cde8647f1de`), S398, S403, R393, R402, R405; `KEY:n` is the line of that file, unchanged since v1.0 (git diff, 2026-12-04). **Recomputed** means a script in `receipts/`: the inherited script of v1.1 (145 rows: MATCH 130, DIFF 1, NEW 14; re-run on 2026-12-04, output identical to its recorded tsv, `receipts/author_script_v1_1_rerun.tsv`) and the v1.2 script `recompute_v1_2_affected_totals.py` (every total the corrections touch, written and run before the old script was opened; `receipts/recompute_v1_2_affected_totals.tsv`). Anything not so marked is **inference**. Tables: `TABLE_A_RESOURCES_V1_2.tsv`, `TABLE_B_SHARING_V1_2.tsv`, `TABLE_C_DECISIONS_V1_2.tsv` (built from the v1.1 tables by named edits, `receipts/build_tables_v1_2.py`; every other cell is verbatim). Predictions: `PREDICTIONS_ADV426_FIXED_BEFORE_THE_RECOMPUTE.md`. Partner-facing page: `PARTNER_INDEX_V3.md`. The sixth brief (fly), held back by the publication gate, is neither read nor cited.

## 0. What changed from v1.1 (read first)

1. **Null litters if one colony serves both: the range "84 to 102" (and "49 to 102") is withdrawn.** It added the replacement brief's one-quarter null share (REP:161) to the pup brief's 5.1 to 6.5 percent (PUP:62,117), two frequencies for one line. At ONE frequency, mode G (genotype known before injection; pup 24 knockouts, replacement 53 scheduled nulls; mouse litters): **45 at 1/4** (14 + 31), **57 at 19.5 percent** (18 + 39), **170 at 6.5 percent** (53 + 117), **217 at 5.1 percent** (68 + 149); mode R at 1/4 is 48. The frequency is the open fact (section B.2, PQ1), so the sheet prints a function of it, not a plan.
2. **Slice litters added.** 19, 33, 43, 58 slice animals need 11, 19, 25, 34 litters at the 1/4 cross and 22, 38, 50, 67 at the 1/8 cross; a shared colony at the 1/8 cross needs the pup 46 plus these: 68 to 113 litters (34 to 57 at the 1/4 cross). The 1.75 of the slice brief (slices per animal) and the 1.75 of the pup brief (knockouts per litter) are different quantities.
3. **Decision D6 priced:** at 20 per cell 148 animals, 76 knockouts, 44 litters; at 24 per cell 172, 88, 51 (cells need A1, A2 and A4, PUP:128). D3 prices A1 and A2 only.
4. **Sharing recounted:** 22 candidates, 14 rejected, 8 kept = **6 distinct shares that save something** (SC4b with SC15, SC5, SC6, SC8b, SC16, and SC14 conditional on D7) plus **one coordination note** (SC13, a net cost in litters). SC14 is no longer rejected: REP:241 puts the P20 and P30 floor on "stored null material of an earlier age" and the pup archive (PUP:78) is the only older null material; the limit is that the replacement brief's own N arm reaches P15 (REP:78-81), so the archive adds two days, not P20 or P30.
5. **Decisions recounted:** 25 decisions (22 ready to decide, 3 deferred: D9, D12, D15) and 9 information requests (D1, D17, L1, L3, L4, L5, L6, L8, L11); L2 and L10 split in two each; owners of the 25: 15 funder, 3 brief owners, 7 laboratory.
6. **One unit convention for the programme sums** (section A.1): counted-only is the main figure.
7. **Labels:** slice "33 animals" assumes a within-animal correlation of 0.5 (27 at 0); 43 and 58 also assume a normal verified share; "older rule" now reads "E1-only sizing". The pup equivalence chances 0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24 per arm hold if the pilot SD is independent of the final sample (the ADV-398 model); with the 10 pilot animals inside the final sample, as PUP:116 designs it, they are 0.16, 0.47, 0.65, 0.77, 0.84; "24 per arm for 0.80" holds in both; the superseded figures stand at PUP:123 and PUP:195. D5 "inside the 76" is CONFIRMED (PUP:62). Table C is sorted by owner.
8. Unchanged from v1.1: the premise corrections of v1.0 (no P8 pup arm; myelin Stage 1 is wild type only), the slice Stage 1 correction (19 is the existing-budget count), the ADV-402 note on the RNA brief, the naming conflict "Stage 1".

## Part A. Joint resource plan

### A.1 Per brief (full rows in `TABLE_A_RESOURCES_V1_2.tsv`)

Rows for RNA, slice, pup, myelin and replacement are those of v1.1 with the label and litter additions of section 0 (the replacement row: 64 counted, 68 scheduled including 4 spares that are analysed if harvested alive (REP:160), 31 litters in mode G or 34 in mode R at one quarter null at P0-P1; the litters scale with 1 over the null frequency).

**Programme view** (NEW sums, lower bounds of mixed units, not a budget). Stage 1 of each brief, pup 76 (includes 12 implanted satellites), slice knockouts only (no control animals, no wild-type slices: PQ2), myelin and replacement per convention:

| Slice animals (sizing) | Counted-only (myelin 24, replacement 64) | Scheduled (myelin 32 with 8 sentinels, replacement 68 with 4 spares analysed if harvested alive) | v1.1 hybrid (superseded) |
|---|---|---|---|
| 19 (E1-only, existing budget) | **183** | 195 | 191 |
| 33 (rate rule; correlation 0.5 assumed, 27 at 0) | **197** | 209 | 205 |
| 43 (verified share 0.68, assumed) | **207** | 219 | 215 |
| 58 (verified share 0.45, assumed) | **222** | 234 | 230 |

With the optional Sham arm (6 animals) at slice 43: 213 counted-only, 225 scheduled (v1.1: 221). Without the replacement brief (v1.0 hybrid values 127 and 151): counted-only 119 and 143. Omitted as before, and the replacement brief's class-finding animals, its optional P20 null group, and the null Stage 2 of the pup brief (44 animals). Litters, animals, slices and preparations are never converted into each other.

**Null litters if one colony serves both** (mode G, mouse litters, no loss before harvest): 45 at 1/4, 57 at 19.5 percent, 170 at 6.5 percent, 217 at 5.1 percent; the replacement brief alone is 31 (34 at 10 percent loss, 38 at 20 percent; REP:161). Which frequency applies to a shared line is PQ1. **Slice litters**: section 0 item 2.

### A.2 Where one preparation could serve more than one question (22 candidates; `TABLE_B_SHARING_V1_2.tsv`, new column `counts_as`)

**Kept (8 rows = 6 shares that save something + 1 coordination note + SC15 counted with SC4b); none counts an animal in two briefs.**
- Shares that save something: SC4b with SC15 (antibody validation, section protocol, scorer team and counting software across the pup, myelin and replacement briefs; thresholds stay separate); SC5 (one neuron-targeted colony for slice and pup, conditional on D14, which now carries the slice litters); SC6 (slice remnant for the deletion check; exploratory); SC8b (same rig and slope definition for myelin sentinels and slice); SC16 (one validated anti-WWOX antibody panel); **SC14** (the pup null Stage 2's stored P17 lysate as an older null floor for the replacement brief: conditional on D7, adds two days over the N arm's P15, not P20 or P30; whether the undissected remnant can serve is PQ3).
- Coordination note: **SC13** (one null colony): saves one line supply and bridging effort and costs litters: at one frequency 45 to 217 litters together (section 0 item 1). Exists only if D7 is bought, the two order sheets name one line, background and null frequency (PQ1).

**Rejected (14)**: SC1, SC2, SC3, SC4a, SC7, SC8a, SC9, SC10, SC11, SC12, SC17, SC18, SC19, SC20, each by a rule (age, handling, intervention, gate, unit), as in v1.1. **The counterexample sought (same line, age and handling in two briefs) did not occur.**

## Part B. One decision sheet (25 decisions + 9 information requests; `TABLE_C_DECISIONS_V1_2.tsv`)

Columns `kind` (DECISION or INFORMATION REQUEST) and `status` (ready to decide; deferred; information to report) are new. Owners of the 25 decisions: 15 funder (D2 to D10, D13, D15, D18 to D21; D5, D13, D18 and D21 with the laboratory, D9 funder or laboratory), 3 brief owners (D12, D14, D16), 7 laboratory (D11 with its cost to the funder, L2a, L2b, L7, L9, L10a, L10b). Information requests: funder D1 and D17 (order-sheet content lists); laboratory L1, L3, L4 (duplicate of D5), L5, L6 (pointer to MYE:175), L8, L11. Deferred: D9 (after the block-curve pilot), D12 (optional, blocks nothing), D15 (later stages).

**Overlaps kept visible:** D3, D4, D6, D2, D19, D20 are one equivalence-and-reach family (S398:13-14, 16; REP:163); D5 and L4 one A4 decision; D8, D9, D10 one slice-priority family; D7, D14 and D21 meet in one question: how many litters of which cross and which null frequency.

**What blocks which first experiment** (as v1.1): replacement first counted animal: D17 (preparation can start without it), D18, L9, D19, L10a and L11, and D21 if no null line is held; RNA host 1 round 1 only L7; slice platform gate D11 then D8; pup 5-pair pilot D11 and L5; myelin first counted animal D1, D2 and L6.

### B.2 Three questions returned to the author by ADV-420, answered from the briefs

- **PQ1: do the two null lines share one null frequency?** Not answerable from the briefs; **partner question**. REP prices one quarter null at P0-P1 (REP:161; genotype known before injection in mode G), PUP prints 5.1 to 6.5 percent for pups genotyped at P5 to P12 (the line of Cheng 2020) and 19.5 percent at day 3 for a different null line (Ludes-Meyers 2009) (PUP:62,117); REP names FVB for its reference study (REP:62) and the catalogue allele behind the pup null is B6.129S6 (R393:33), crossed to an EIIA-Cre line. No brief prints the null share at both ages for one line. The sheet therefore carries the frequency as the first number the laboratory reports (D21). If 5.1 to 6.5 percent is a survivor share at P5-P12 and the share at birth is 1/4, 74 to 80 percent of nulls are lost before P5 (inference).
- **PQ2: does slice Stage 1 need wild-type control slices?** Not priced anywhere; **partner question that also moves D14**. SLC:60 and SLC:88 name Cre-positive wild-type littermates as the primary control of the panel, and the printed baseline is 0 of 11 wild-type slices bursting (7 animals; S403:3), but the Stage 1 of the addendum (time control, complete block, AMPAR arm; ADD:55) and every sizing (S403:29-32) count knockout slices only. At the 1/8 cross wild-type Cre-positive littermates are as frequent as knockouts, so no extra litters are needed for wild-type slices up to the knockout number (inference); the animals and slices are not priced.
- **PQ3: are the harvest rules of SC14 compatible?** Not settleable from the briefs; **partner question**. PUP:97 freezes rapidly with phosphatase and protease inhibitors and records the interval to freezing; the remnant (hippocampus, cerebellum, rest) is stored undissected at priority 4 (PUP:78); REP:92-103 reads five landmark-dissected regions on a standard curve with a null floor. Whether the stored remnant can be dissected to the replacement landmarks is the laboratory's answer.

### B.3 Vocabulary for a reader without the programme
As v1.1 (class L and H; mode G and R; Q1 to Q6, O1 to O7; counted, scheduled and spare; terminal), plus: **counted-only** and **scheduled** (sum conventions of A.1); **E1-only sizing** (the existing silent-slice rule alone); **frequency** (the share of a litter that is null, stated with the age at which it is measured).

## B.4 Blind read of the partner index (version 3)

One delegate (sonnet, medium; index version 3 as first written and its cited lines only): report `delegate_blind/output/BLIND_READER_REPORT_V3.md` (unedited; 36 findings: TERM 8, NUMBER 11, UNIT 4, ORDER 3, PROMISE 3, CLINICAL 1 with no action, OTHER 6; verdict yes with repairs; 20 arithmetic items reproduced). The index as first written is kept in `delegate_blind/input/`; `PARTNER_INDEX_V3.md` is the repaired page (repairs listed in the result file).

## Validation rule (research decision only)
- **Decision named:** whether this sheet and the index go to a laboratory partner.
- **Minimum useful result:** every total in the sheet reproduces from the briefs' planning values by a script, no total mixes frequencies or units, and a blind reader of the index finds no number it cannot follow.
- **GO action:** send the index (with the three partner questions) and, on request, the sheet and tables; ask for the null shares of PQ1 first.
- **NO-GO consequence:** a partner acts on a litter total, a count of shares or a decision list that the briefs do not support.
- **Inconclusive use:** if the blind reader finds an unreproducible number, repair it and re-read; the three partner questions stay open whatever the verdict.

## Limits
Counts are the briefs' planning values (7 pups per litter, one quarter null, 1.75 slices per animal); no variance of any preparation was measured; the noncentral-t quantities of the replacement brief and the pup reach figures are the briefs' and the second reader's (the Monte Carlo of C8 is the reader's, seed 420, not re-run here); mode R is recomputed only at 1/4 because the composition of its 60 uninjected pups is not stated. All costs are animals, slices, litters or preparations, never money or calendar, except the ADV-393 clock. The replacement brief's line and the line behind the pup null are unverified. No outside contact.
