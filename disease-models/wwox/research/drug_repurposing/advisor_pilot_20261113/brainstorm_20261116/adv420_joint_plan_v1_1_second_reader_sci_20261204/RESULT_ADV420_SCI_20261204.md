# RESULT ADV-420 (SCI, 2026-12-04): independent second reader of the joint plan and decision sheet v1.1

Non-canonical. Hypothesis level; not medical advice; mouse-line, allele-class and cell-culture planning; no individual-level detail; no dose, regimen, titre, concentration or exposure figure. No mandate bound, mandate_watch not touched, SCI_CODEX not contacted, no spend, no outside contact, no external report, no classifier or safeguard refusal, no 403 or challenge page met (only local files read), RP-045 and the sealed ADV-174/175 material untouched, the held ADV-407 worktree and branch not read. No delegate used. No receipt and no card added, so `repurposing_view.py check` is not needed. The author's files (folder adv418_joint_plan_v1_1_partner_index_sci_20261204) are unedited.
Cost (session_model_census --json, own project folder, read before landing): 59 turns, claude-sonnet-5-5 on every turn, effort `high`, first-turn context 32,307, peak context 240,164, mean 135,579, cache read 7,769,618, cache creation 229,458, output 83,098 tokens; a few turns after the census (commit, push, message to ADV) are not counted.
Duplicate check by content (2026-12-04, grep of `*.md` and `*.tsv` under advisor_pilot_20261113 for the sheet name, "joint plan v1.1", "decision sheet v1.1", "TABLE_B_SHARING_V1_1"): the only hits outside the ADV-418 folder are the assignment itself; no second reader of the v1.1 sheet exists.

## Decision first
1. **The sheet should not go to a partner as is; it goes after the corrections of `CORRECTION_LIST_ADV420_20261204.tsv`** (12 items: four change a number, a verdict or a cost a partner would act on: C1, C2, C4, C5; five are labels, units or counts: C3, C6, C7, C8, C9; three are wording: C10 to C12). Every total reproduces: the sheet is arithmetically sound and the defects are in what is added, priced or counted as a saving.
2. **C1 is the one to fix first.** "84 to 102 null litters if one colony serves both" adds REP's one-quarter null share (REP:161) to PUP's 5.1 to 6.5 percent (PUP:117), two frequencies for a line that the premise says is one. With one frequency: 45 litters (1/4), 170 (6.5 percent), 217 (5.1 percent), 57 (19.5 percent). The sheet's range is neither a lower nor an upper bound; D21, the partner index and two result lines carry it.
3. **Sharing:** SC14 (the pup Stage 2 P17 frozen null archive as the replacement brief's older null floor) should be KEEP CONDITIONAL on D7, because REP:241 says the P20 and P30 floor "rests on stored null material of an earlier age" and the archive is the only older null material in the programme (C2). SC13 survives only as a coordination note with a net cost in litters, not as a saving, and SC15 extends SC4b, so "7 of 22 survive" is 6 distinct shares plus that note (C3).
4. **Decisions:** 23 of 32 are real; 9 are information requests, parameters, a duplicate or a pointer (D1, D17, L1, L3, L4, L5, L6, L8, L11; `DECISION_TEST_32_ADV420.tsv`). D6 names no cost; it is 148 to 172 animals and 44 to 51 litters at 20 to 24 per cell (C4).
5. **Corrections checked:** slice 19 animals CONFIRMED against ADV-403 (33 slices / 1.75; and 33, 43, 58 reproduced) but 33 carries an assumed correlation of 0.5 (27 at 0). Pup 0.74 at 20 per arm REPRODUCED under ADV-398's model (0.742), model-dependent (0.77 with the pilot animals inside the final sample); "24 per arm for 0.80" holds in both.

## (a) Independent recompute, written and run before the author's script
My script `receipts/recompute_adv420_independent.py` (inputs only from the five briefs and the ADV-398 and ADV-403 sheets) gave 93 rows; the author's script then reproduced its own recorded output exactly (MATCH 130, DIFF 1, NEW 14 of 145 rows). `RECOMPUTE_COMPARISON_ADV420.tsv`: every animal, litter, slice and preparation total of the five briefs, the three sharing cases that carry a number (SC13 84 / 102 / 49, SC5 23 to 46, the sums 127, 151, 191, 205, 215, 221, 230) and the corrections REPRODUCED. New numbers the sheet lacks: SC13 at one frequency (C1), slice litters (C5), D6 cost (C4), counted-only and scheduled sums 183 / 197 / 207 / 222 and 195 / 209 / 219 / 234 (C6).

## (b) Thirty-two decisions
Rule: a decision is real if the row names at least two live options the sources name and a consequence in animals, litters, slices, preparations or a blocker. Result per row in `DECISION_TEST_32_ADV420.tsv`: 23 real (2 bundled, L2 and L10; 1 low-stake, L7; 3 deferrable, D9, D12, D15) and 9 restatements.

## (c) Sharing candidates
Rejected, should survive conditionally: SC14 (C2). Survives, should not as a saving: SC13 (C3); SC15 duplicates SC4b. Unit mismatches found: the sums count myelin's non-counted sentinels but not replacement's non-counted spares, and slice knockouts without controls (C6); the two 1.75 values (slices per animal, knockouts per litter) are different quantities and the slice litters are missing (C5). Counterexample sought to the claim "no animal is counted in two briefs": not found.

## (d) The two corrections
Slice: ADV-403 section 2 table, rows 33 / 19, 57 / 33, 74 / 43, 100 / 58 (unit: knockout slices / animals at 1.75 slices per animal, mouse): CONFIRMED, with C7. Pup: PUP:220 and S398 (animal unit, mouse, true difference 0, margin 1.0 x pilot SD): REPRODUCED under the independence model, with C8; the superseded figures sit at PUP:123 and PUP:195.

## Predictions scored (file `PREDICTIONS_ADV420_FIXED_BEFORE_OPENING_THE_SHEET.md`, own commit 807c1f10a)
| # | Prediction | Result |
|---|---|---|
| 1 | 8 defects (5 to 13) | **Hit**: 12 items (20 if each restatement row is counted) |
| 2 | Table B 3 to 4, C 3 to 5, A 1 to 2, text 1 to 2 | **Hit** for B (C2, C3, C5, C1 premise), A (C6, C7), text (C10, C7); **Partly** for C (restatements alone are 9 rows) |
| 3 | 5 restatements (3 to 8) | **Missed**: 9 |
| 4 | at least 2 of 3 totals match, one differs by a unit | **Missed in the form predicted**: all totals reproduce; the unit problem is in what is added (C1, C6), not in the arithmetic |
| 5 | null frequency mixing | **Hit** (C1) |
| 6 | both corrections confirmed; 19 is the lowest of three sizes | **Hit**; the real caveat is the assumed correlation (C7) and the model label (C8), not only the lowest size |
| 7 | verdict: send after corrections | **Hit** |
Explanation test: E1 (faithful combination) held for every total; E2 (unit and line mismatch leaks into the sharing logic) held for SC13 and the sums. Counterexample to E2 (everything reconciles after aligning unit and line): not found.

## Validation rule (research decision only)
- Decision informed: whether the sheet goes to a laboratory partner as is. Answer: no; after C1, C2, C4, C5 at least, and C3, C6 to C9 for the index.
- Minimum useful result: dated correction list with locators and a reproduced-or-not verdict per total: delivered.
- GO action: author applies the list to v1.2 (or a dated line), re-runs `recompute_totals`, sends the index. NO-GO consequence if sent as is: a partner reads 84 to 102 litters, 7 shared preparations and 32 decisions that are 23.
- Inconclusive, UNRESOLVED and returned to the author: whether the two null lines share a null frequency (REP:62, R393:33 name different alleles); whether slice Stage 1 needs wild-type control slices (no number in any brief); whether SC14's harvest rules are compatible (PUP:97 against REP:96-101).

## Limits
Briefs read by named sections, not every line (RNA 4 to 6, 9, 14, 15; slice 0 to 2, 5, 10 to 12 and addendum 0, 1, 6; pup 4, 7, 14 to 16; myelin 4, 7, 8; replacement 4, 7, 8, 15), which covers every figure the sheet cites. Planning values only; no variance measured. Monte Carlo (seed 420, 200,000 draws) is mine, with tabulated t quantiles (no scipy).

## Files
`PREDICTIONS_ADV420_FIXED_BEFORE_OPENING_THE_SHEET.md`, `CORRECTION_LIST_ADV420_20261204.tsv`, `DECISION_TEST_32_ADV420.tsv`, `RECOMPUTE_COMPARISON_ADV420.tsv`, `receipts/` (`recompute_adv420_independent.py` and `.tsv`, `reach_smallest_n_adv420.py` and `.txt`, `author_script_rerun_after_mine.tsv`, stderr files).
