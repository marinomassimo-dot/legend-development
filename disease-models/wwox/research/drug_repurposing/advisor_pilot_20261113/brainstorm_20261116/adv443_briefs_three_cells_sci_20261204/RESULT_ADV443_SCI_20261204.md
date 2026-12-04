# RESULT ADV-443 (SCI, 2026-12-04): the three open cells of the pup and slice briefs settled, and a Current values box appended to each

Hypothesis level, research use only. Not medical advice. No treatment guidance; no drug amount, concentration, regimen or exposure figure is stated or implied. No individual detail. No outside contact; no refusal or challenge page arose. No delegate (every number was settled by script). No mandate bound or touched. The held ADV-407 worktree and the sealed ADV-174/ADV-175 material were not read.

| Field | Value |
|---|---|
| Window | SCI, fresh window, own worktree `.claude/worktrees/sci-adv443-20261204`, branch `worktree-sci-adv443-20261204`, merged with `main` 26db6a593 before reading |
| Receiver role | author-side window (not ADV-440's author) |
| Files edited (append only, 0 lines removed, checked by `git diff --numstat`) | pup brief `adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md`: Section 19 added (+53 lines); slice brief `adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md`: Section 13 added (+45 lines). Both had the sha-256 prefixes (7e8d8fe7, bcda111a) that ADV-440 read before my edit. |
| Duplicate check, by content | `grep -i "current values"` over both brief files before editing: 0 hits in either (2026-12-04). The ADV-440 box exists only in its result file, not in the briefs. Not stopped: the assignment is open. |
| Receipts | `receipts/`: `reach_series_adv443.py`, `nested_mc_check_adv443.py`, `logdi_sequential_and_crosscheck_adv443.py`, `cross_and_stage1_adv443.py`, each with its output file; `nested_n_for_080_adv443_output.txt` |
| Cost (session model census, `--dir` own project folder, at the time of writing) | 46 turns, one window, model claude-sonnet-5-5 (46 of 46), effort high; first-turn context 32,280; peak context 197,173; cache read 5,016,076; cache creation 186,467; output 71,212 tokens; no delegate |
| Order of work | predictions file written and read back before any computation (`PREDICTIONS_ADV443_FIXED_BEFORE_ANALYSIS.md`); the reach series was computed by my own script before ADV-440's simulation or the ADV-398 sheet was opened; the ADV-398 sheet, ADV-440 result, ADV-403 sheet and joint plan v1.2.1 were opened afterwards |

## 0. Headline

1. **Both briefs can go to a partner with the box and the redirections.** The box is now in the briefs (pup Section 19, slice Section 13), values and section sources only; the three cells are settled in the text or reduced to a named choice for the partner.
2. **Cell 1 (pup reach limit).** The brief's own design is the *nested* pilot (the 5 pilot pairs are inside the 8). On that basis the chance of showing equivalence at 1.0 SD with a true difference of zero is **0.16 / 0.47 / 0.65 / 0.77 / 0.84** at 8 / 12 / 16 / 20 / 24 per arm, not Section 16's 0.25 / 0.47 / 0.63 / 0.74 / 0.82 (which assumes ten extra pilot animals) nor Section 8's known-SD series. Per arm for 0.80 at margins 0.75 / 1.0 / 1.5 SD: **40 / 22 / 10** (nested), 41 / 24 / 11 (extra pilot), 32 / 18 / 9 (known SD). The Section 8 **log-DI figures reproduce** (0.763 / 0.235 / 0.036) and stand: the margin is absolute (0.64 log units), so they are functions of the true SD, not of the pilot; a 10-animal pilot SD leaves the true SD within 0.69 to 1.83 times itself.
3. **Cell 2 (pup control classes).** The Section 3 cross gives four classes of one quarter each; the three non-knockout classes of Section 4 are all produced; the Cre-positive wild-type class of Section 15 cannot occur. Producing it needs a cross with two wild-type-carrying parents: knockout share 1/8, **10 litters per 8 knockouts and 46 for Stage 1 (against 5 and 23)**, or 3/16 with both parents Cre-positive (7 and 31) at the price of mixed Cre copy number. The cross is the partner's choice before breeding; whether Cre-negative floxed/floxed pups are pooled is not needed before breeding (they are born anyway).
4. **Cell 3 (slice Stage 1).** Four definitions are printed; "33 slices and 19 animals" is the printed result of two *different* designs (Section 10.3 last row, and the AMPAR Stage 1 of the addendum). ADV-403 and joint plan v1.2.1 use the AMPAR Stage 1. **57 and 33 are derived, not withdrawn:** 11 + 11 + 35 = 57 slices (35 = 30 bursting / 0.857), 57 / 1.75 = 32.6 so 33 animals, at an assumed correlation of 0.5 (46 and 27 at 0). It is not "3 x 19".

## 1. Predictions against what was found

| Prediction (file written before analysis) | Result | Score |
|---|---|---|
| E1: section 8 and 16 differ by basis, known-SD series within 0.01 of Section 8, pilot series within 0.01 of Section 16, pilot below known at every size | known 0.235 / 0.534 / 0.737 / 0.856 vs printed 0.23 / 0.54 / 0.74 / 0.86; extra-pilot 0.247 / 0.466 / 0.630 / 0.741 / 0.815 vs printed 0.25 / 0.47 / 0.63 / 0.74 / 0.82; pilot below known at 12 to 32, but **above** at 8 per arm (0.247 vs 0.235) | **mostly confirmed; the last clause wrong at 8** |
| Gap largest around 12 to 16 per arm, 0.07 to 0.12 | gap 0.068 at 12, 0.107 at 16, 0.115 at 20, 0.108 at 24 | magnitude confirmed; location partly wrong (largest at 16 to 24, shrinking only after) |
| Nested pilot gives a reach at 8 per arm 0.02 to 0.08 **higher** than independent | nested **0.163**, i.e. 0.08 **lower**; equal at 12; +0.02 from 16 upward | **wrong in sign at 8** (this is the finding that matters: the brief's own rule is worse at 8 than Section 16 says) |
| Per arm for 0.80 on the pilot basis about 41 / 24 / 11, known 32 / 18 / 9 | extra pilot 41 / 24 / 11; known 32 / 18 / 9; nested 40 / 22 / 10 | confirmed |
| Log-DI figures reproduce on the known-margin basis | 0.763 / 0.235 / 0.036 | confirmed |
| Cell 2: Cre-positive wild-type impossible in X1; three Section 4 classes producible; 1/8 share with a second wild-type-carrying parent, litters 5 to 10 | enumeration of 16 gamete pairs | confirmed |
| Cell 2: Cre-negative floxed/floxed unavoidable in X1 | one quarter of pups | confirmed |
| Cell 3: at least four definitions; 33/19 appears twice; joint plan and ADV-403 use the five-arm-level definition | four definitions found; 33/19 twice (rows 2 and 4); both use the **AMPAR Stage 1 (row 4)**, not the five-arm-level one | **last part wrong** |
| 57/33: H1 derivable by a rule, or H2 an undefended product 3 x 19 | derivable: 11 + 11 + 35, 35 = 30 / 0.857; 3 x 19 is a coincidence | H1 confirmed (my H2 wording "3 x 19" refuted as a derivation) |

Two explanations for cell 1 (E1 basis, E2 noise or test) were tested; E2 is excluded for the two printed series (agreement within 0.01 with exact integration), and a third factor appeared that I had not predicted: whether the pilot sits inside the final sample.

## 2. Cell 1 in detail (script `receipts/reach_series_adv443.py` and outputs)

Method: two one-sided t tests, 0.05 each, pooled variance, true difference zero. Bases: KNOWN (margin = 1.0 x true SD); PILOT_INDEP (margin = 1.0 x SD of 10 extra animals, 9 df, numerical integration); PILOT_NESTED (the first 5 pairs of the n per arm; SD of the 10 values with the genotype ignored, as Section 7 rule 3 says; Monte Carlo, 2,000,000 repetitions, seed 20261204 plus n).

| n per arm | KNOWN | PILOT_INDEP | PILOT_NESTED | Section 8 prints | Section 16 prints |
|---|---|---|---|---|---|
| 8 | 0.235 | 0.247 | 0.163 | 0.23 | 0.25 |
| 12 | 0.534 | 0.466 | 0.467 | 0.54 | 0.47 |
| 16 | 0.737 | 0.630 | 0.652 | 0.74 | 0.63 |
| 20 | 0.856 | 0.741 | 0.766 | 0.86 | 0.74 |
| 24 | 0.923 | 0.815 | 0.837 | | 0.82 |

Checks of the nested figure: the same Monte Carlo with 10 *extra* pilot animals returns 0.247 / 0.465 / 0.630 / 0.815 at 8 / 12 / 16 / 24 (agreeing with the integration, so the code is sound); the within-genotype pilot SD gives 0.202 at 8; an independent pure-Python implementation (300,000 repetitions, different random generator and layout) gives 0.163 at 8 and 0.466 at 12; and the joint plan v1.2.1 (its item 7 of Section 0) already prints 0.16 / 0.47 / 0.65 / 0.77 / 0.84. The mechanism of the shortfall at 8 per arm (pilot is 10 of the 16 animals) is not analysed. Smallest n with simulated reach at least 0.80 (nested; 2e6 draws): margin 0.75: 40 (0.808; 39 gives 0.798); 1.0: 22 (0.805; 21 gives 0.786); 1.5: 10 (0.835; 9 gives 0.792).

Which basis the design uses: Sections 7 rule 3 and 8 fix the standardised margin in units of "the blinded pooled SD of the pilot animals ... fixed and recorded before unblinding", and Section 7 says the 5 pilot pairs "are part of the 8, not extra": nested. The sequential release of Section 16 is a funder option, not part of the fixed-8 design; it applies to the absolute-margin readout (log DI).

Log DI (R3), absolute margin 0.64: exact reach at 8 / 12 / 16 / 20 per arm: true SD 0.43: 0.763 / 0.941 / 0.986 / 0.997; 0.64: 0.235 / 0.534 / 0.737 / 0.856; 0.85: 0.036 / 0.150 / 0.339 / 0.512. A pilot SD of 0.64 with 9 df is compatible with a true SD of 0.44 to 1.17 (95 percent), reach at 8 per arm 0.74 to 0.002. Sequential release (own implementation; reproduces the ADV-398 sheet within 0.004): at a true SD of 0.43 / 0.64 / 0.85, chance of a claim 0.916 / 0.620 / 0.198, mean n 10.8 / 14.9 / 11.9, no claim possible 0.00 / 0.20 / 0.65.

Label of ADV-440's "section 8 log-DI not restated; do not use": **DIFFERENT (not needed)**: the figures reproduce; the box in the brief now carries them as functions of the true SD.

## 3. Cell 2 in detail (`receipts/cross_and_stage1_adv443.py`, part A)

| Cross | Knockout share | Litters for 8 knockouts | Stage 1 (40 knockouts) | Notes |
|---|---|---|---|---|
| X1 Cre-positive floxed/wild-type x floxed/floxed (Section 3) | 1/4 | 5 | 23 | four classes at 1/4 each; no Cre-positive wild type; Cre on the other parent gives the same four classes |
| X2 floxed/wild-type x floxed/wild-type, one Cre-positive | 1/8 | 10 | 46 | adds Cre-positive wild type 1/8 and Cre-negative wild type 1/8; this is the "1/8 cross" of the joint plan |
| X3 both Cre-positive | 3/16 | 7 | 31 | Cre-positive wild type 3/16, but Cre copy number varies |

The open paper's cross (Section 15: a male with one floxed allele and Cre, mated to females with one or two floxed alleles; S-WT arises only from the one-floxed partners) is consistent with X2/X3 for S-WT. The slice brief's primary control (Cre-positive wild type, Section 4 item 7) therefore needs the same cross type; no slice-brief text was changed for this, it is a joint-plan question (PQ2).

## 4. Cell 3 in detail (`receipts/cross_and_stage1_adv443.py`, part B; sources: slice brief, addendum Section 6, ADV-403 sheet Section 2, joint plan v1.2.1)

All printed sizes of the four definitions reproduce from 6/7 bursting and 1.75 slices per animal (13 / 26 / 5 slices to cut for 11 / 22 / 4 bursting; 65 / 130 / 25; 33 / 46; 26; 33 and 48). The ADV-403 sheet gives the AMPAR-arm sizing rows: 33/19 (9 per arm), 57/33 (A3 at 30 bursting, correlation 0.5), 74/43 (verified share 0.68), 100/58 (0.45); these are the joint plan's 19, 33, 43 and 58 slice animals. The sheet row is literally labelled "Stage 1 of the addendum (time control, complete block, AMPAR arm)". A residual open point, carried not settled: all sizings count knockout slices only (joint plan PQ2); it is in the box as "open".

## 5. Redirections ADV-440 proposed: what was done

Applied as a reading list inside the new section of each brief (pup 19.3: 8 items; slice 13.3: 7 items); no earlier line was edited. Differences from ADV-440's list: line numbers replaced by section names; the pup "log DI not restated" item is replaced by the restated figures; the slice reading-note item adds ADV-443 and an explanation of "ADV"; ADV-440's box wording "1.3 mM is the slice-handling solution" was replaced by the brief's own words ("the paper's ACSF is given as 1.3 mM Mg; the recording bath is not stated"), because the brief does not say "slice-handling". The AMPAR level row of ADV-440's box (g about 0.5, 0.8) was left out because I did not read addendum Section 1 for it.

## 6. Validation rule (research decisions only)

- **Decision named:** whether each brief goes to a partner with the Current values box (pup Section 19, slice Section 13) and the minimum redirections.
- **Minimum useful result:** a box in each brief whose every number is traceable to a section or to a restated computation, and the three cells either settled with a derivation or turned into a named partner choice. Delivered: cell 1 settled (nested basis, three series, log DI), cell 2 turned into a choice with its costs (X1 / X2 / X3), cell 3 settled (four definitions, 57/33 derived).
- **GO (send with the box):** the briefs' owners accept Sections 19 and 13, regenerate the box after any further appended section, and ADV-441 (plan v1.3) treats the three cells as settled as stated here (with the nested figures marked one reader).
- **NO-GO (do not send):** only if a reader finds a number in either box that does not reproduce from the section it cites, or a statement that contradicts the earlier text without a redirection.
- **Inconclusive use:** the partner's cross choice (cell 2), the funder's size per arm (F1, F2 of Section 16), the Cre-negative floxed/floxed analysis plan, the knockout-only counts (PQ2) and the laboratory's baseline silent fraction remain choices and are marked so in the briefs; nothing here changes an RP row.
- **Predicted decision, scored:** with box. Confirmed.

## 7. Limits and negatives

- One reader; the nested-pilot figures and the sequential rule were confirmed by a second code path (and the joint plan's printed values) but not recomputed blind by another reader; the cross enumeration and Stage 1 arithmetic are exact and short.
- The test is a t test, not the brief's permutation test (as in ADV-398); equivalence legs would need a permutation check before use.
- All effects, SDs and correlations are as in the sources (scenario or assumed); no SD of this panel exists.
- Negatives: "current values" in the two brief files before editing: 0 hits (2026-12-04, two files). No claim about other files.
- Not done: no edit of any earlier text; the replacement of dangling file paths in the older sections (ADV-440 cross-brief item 3) is only named (pup redirection 8), not performed; the cross-brief difference in control definitions (ADV-440 item 4.1) is addressed for the pup brief only, and the slice-brief side is a joint-plan question.

## 8. Self-evaluation (one paragraph, template of the session self-evaluation)

What the process did well: predictions before computation produced two wrong calls (nested sign at 8 per arm; which Stage 1 the sizing uses), and both were the findings that change the box. What it would have missed without the order: ADV-440's explanation (basis only) is true for the two printed series but not for the design as the brief runs it; a reader who only reproduced Section 16 would have carried 0.25 at 8 per arm instead of 0.16. Upgrade made in-session: each box number is paired with its basis; the 57/33 derivation now travels inside the slice brief. Capability gap: none new (CHANGE = NONE). Dream: the one thing nobody had consumed was the joint plan's own nested row; it agrees with this result.
