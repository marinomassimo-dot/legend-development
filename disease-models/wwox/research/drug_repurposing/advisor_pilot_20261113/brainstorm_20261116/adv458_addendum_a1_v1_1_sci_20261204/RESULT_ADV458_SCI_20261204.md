# RESULT ADV-458 — addendum A1 version 1.1 (SCI window, 2026-12-04)

Hypothesis-level research documentation; no treatment guidance; no dose, concentration or amount of anything; no individual-level detail; no outside contact. Own worktree `worktree-sci-adv458-20261204`, merged main. A1 draft 1 and the ADV-455 files are unedited. The held ADV-407 worktree, SCI_CODEX and the sealed material were not touched. No mandate bound.

## 0. Headline

**A1 v1.1 exists and is ready to be offered beside brief v1.3.** File: `ADDENDUM_A1_V1_1_IN_FRAME_EXON_DELETED_PRODUCTS_TO_THE_INTERFERENCE_TEST_20261204.md` (sha256 `a393c389bc3167042847a1357eedcefa6104f7b6ba80c76aac021de59c640a53`), built from draft 1 by 37 asserted replacements (`disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv458_addendum_a1_v1_1_sci_20261204/scripts/build_a1_v1_1.py`; each applied at its expected count on the first run; receipt `BUILD_RECEIPT_A1_V1_1.json`). Over every combination of 8 064 (new state space), each falls in exactly one outcome, none is without a branch, and X2, X3 and X6 are reached only with V3a passed, V3b on the per-molecule Tier-2 signal, Q4 EQUIVALENT and no confirmed shortfall (0 acceptance violations; X3 by exactly one combination). One diff-only delegate read: 0 blocking defects, 3 minor wording points. Cost: end of file.

Duplicate check by content (corpus: this worktree, main ce65a4d56): a case-insensitive search of the tree for "A1 v1.1", "A1_V1_1" and "addendum a1 v1" found only the portfolio rows RP-015 and RP-040, the assignment and its jsonl line, and one dated ruling line of the ADV-451 result that names the plan. No v1.1 text existed.

## 1. What was applied (changed-lines list: `CHANGED_LINES_A1_V1_1.md`; unified diff `DIFF_A1_DRAFT1_VS_V1_1.txt`)

| Item | Place in A1 v1.1 | Check |
|---|---|---|
| R1 | A7 step 3 and X8 row: D or U ADVERSE on **any** statement | enumeration: 396 combinations (no branch in draft 1) now X8 |
| R2 | A7 step 4, X2 row, step 5: LOW needs at least one ratio reached, else X9 | 2 combinations X2 to X9 |
| R3 | A6: "at spreads of 0.08 and 0.10 (at 0.12 both columns need 7)" | own quadrature, exact t: 28 rows 4/5/6/7/above 8; 20 rows 4/4/5/7/above 8; 16 rows 4/4/5/6/above 8; the 16-row cell at 0.12, k = 6 is 0.8032 (stays at or above 0.80); the brief's printed cells 0.902, 0.782, 0.950 reproduced first |
| R5 | terms: V3a now includes PC raising pellet share by at least 0.10 on Q2 | text |
| R6 | A5 V4 sentence, X3 row, A8 X3 lines: Q3 EQUIVALENT read on the additive expectation when V0 reads above N | text |
| R7 | A3, A5 solubility label, X6 row, A8 X6 label: PELLETED may be nuclear or chromatin-associated; X6 "pelleted", not "aggregate" | text |
| R8 | A2 new row and A12 S18 for PMID 37974179 (PMC10652538, doi 10.1186/s12920-023-01731-4; ids resolved by PubMed metadata); the query-line disclosure that PMID 11896615 is not among the eight returned | text; paper-level only |
| R9 | A2 row on PMID 16288044: Tyr287 (abstract) lies in exon 8 | sequence: codon c.859-861 = TAT (Tyr), inside exon 8 (c.792-1056) |
| R10 | A4: junction codon GTA (Val), wild-type codon 202 GTG; product equals p.Pro203_Arg264del; c.606_791del and c.607_792del give the same protein | own script from the held NM_016373.4 record: GTA/Val, GTG/Val, same protein 352 residues, equals wild type without 203-264 (`OUTPUT_R3_R9_R10.txt`) |
| Clause on V3b (per-molecule Tier-2 signal) | the eight named places: terms V3b; A3 reading S row; A7 step 4 first sentence; the sentence after step 5; X2, X3, X6, X7 rows; A8 no-effect lines of X2, X3, X6 (both columns); A11 minimum and inconclusive; A9 new item 7 (Tier-1-only configuration) | delegate: present in all eight; no remaining V3b-dependent no-effect reading without it |

Also changed, outside the named places and stated: the A3 reading-I counterexample (same clause), the version label and one pointer paragraph (brief versions 1.2 and 1.3 exist; the clause is that of 1.3; other cross-references still follow 1.1), and **E1**: X6 now needs Q4 EQUIVALENT (forced by the acceptance test; not in R1 to R10 or the clause; ADV may strike it).

## 2. Re-enumeration (own script `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv458_addendum_a1_v1_1_sci_20261204/scripts/enumerate_outcomes_v1_1.py`, output `OUTPUT_ENUMERATION_A1_V1_1.txt`)

Calibration: my re-implementation of draft 1 reproduces the earlier second read exactly (1 920 combinations; 108 no branch; X0 960, X1 240, X2 6, X3 1, X4 72, X5 36, X6 36, X7 108, X8 216, X9 137). Version 1.1, state space extended by V3b as three values (per-molecule / Tier 1 only / not shown) and the Tier-1-only configuration: 8 064 combinations; X0 4 032, X1 1 008, X2 4, X3 1, X4 288, X5 108, X6 12, X7 972, X8 1 188, X9 451; none without an outcome. Changes against draft 1 on the same combinations (draft 1's V3 read as V3a and V3b on Tier 1 or Tier 2, as brief 1.1): no branch to X8 (396), X2 to X9 (2), X6/X2/X3 to X7 (72/12/2), X9 to X7 (130; nothing confirmed, V3a passed, V3b on Tier 1 only), X6 to X9 (24; Q4 not EQUIVALENT). Unclassified changes: 0. Observed effects (X4, X5, X8) stay available without V3b. Counts are model counts of states, not probabilities.

## 3. Predictions scored (`PREDICTIONS_ADV458_FIXED_BEFORE_THE_BUILD.md`)

| # | Result |
|---|---|
| P1 all replacements at expected count first run (50 %) | HELD (37 of 37) |
| P2 draft 1 reproduced (90 %) | HELD |
| P3 no branch, one outcome each (95 %) | HELD |
| P4 X6 exposed, one edit beyond the list (70 %) | HELD (E1) |
| P5 / P6 no-effect conditions; X3 by one combination | HELD / HELD |
| P7 R3 and the 0.12 cell (75 %) | HELD (0.8032) |
| P8 / P9 GTA; Tyr287 in exon 8 | HELD / HELD |
| P10 delegate finds a wording defect (60 %); blocking (10 %) | HELD (3 minor); no blocking |
| P11 more than the eight places needed (60 %) | HELD (A3 reading I, pointer paragraph, A5 V4 sentence) |
| E-local (three classes only) | PARTLY REFUTED: a fourth class appeared (X9 to X7, the same clause acting on the catch-all, 130 combinations) and E1; both explained, none outside the repairs |

## 4. The delegate read (one delegate, sonnet, effort medium as dispatched; diff-only plus the full file for context and the script)

Brief `delegate_input/BRIEF.md`; report `delegate_output/REPORT.md`; 65 747 subagent tokens, 10 tool calls, about 90 s. Verdict: R1 to R10 applied as described; clause in all eight places; no path to a no-effect reading without V3a, V3b per-molecule and Q4 EQUIVALENT; script faithful to the text (not modelled: "all four ratios" inside X3, the additive wording, the above-band wording). Minor points, **not applied** (no third reader, nothing changes an outcome): W1 the additive-expectation tie is written in two forms (V4 sentence names X2, X3, X6; only the X3 row carries the parenthetical); **W2 (for ADV, pre-existing)** X6 does not require rows EQUIVALENT, so a PELLETED product with a NOT SHOWN row or an unrepeated SIGNAL and nothing confirmed goes to X6, while step 5 lists such rows under X9; the X6 line is weaker than a no-effect statement ("not shown affected") but a reader may expect X9; W3 the compartment-reading hint in A3 is a method suggestion (it is the wording of the second read's R7 repair). The reader could not check the new PMID 37974179 row against the abstract; I did against the PubMed record (breakpoints by gap PCR and Sanger; different deletion on the other allele; no transcript or protein measurement described).

## 5. For ADV

1. Offer A1 v1.1 beside brief v1.3 (decision named below).
2. Strike or keep E1 (X6 needs Q4 EQUIVALENT).
3. The clause is applied to all no-effect lines (X2, X3, X6), not per group of rows (the second read's option 3); so X7 also covers V3b shown on Tier 1 only. If the per-row-group variant is wanted, X2/X3/X6 would split.
4. Carried, not applied: W1 to W3 above; W1 to W11 of the second read (stale labels ABSENT/UNSETTLED, "AT WILD-TYPE LEVEL" as a lower bound, V1 now split (a)/(b) in brief 1.2 and 1.3 so cross-references are to be re-pointed when the pair is offered, label collisions, two senses of GO).

## 6. Validation rule (research decisions only)

| Element | Statement |
|---|---|
| Decision named | Whether A1 v1.1 is offered to the operator as a ready draft beside brief v1.3. |
| Minimum useful result | R1 to R10 and the clause applied by an asserted build; every combination in exactly one outcome and no no-effect outcome without V3a, V3b per-molecule and Q4 EQUIVALENT; the changed counts recomputed; one independent diff-only read. Met. |
| GO action | Offer A1 v1.1 with brief v1.3 as a pair (A1 separate, register open); re-point A1's cross-references to the brief's version at that time; decide E1. |
| NO-GO consequence | If E1 or the all-lines reading of the clause is struck, one local edit (X6 row and step 4; or a per-group split) and a re-run of the enumeration; nothing else depends on it. |
| Inconclusive use | If W2 is judged a defect, X6 gets a rows condition; no result of this window depends on it. |
| What it does not decide | Whether to run the brief or the arm; any property of the deleted proteins (no experiment exists); the content of brief v1.3. |

## 7. Files

`PREDICTIONS_ADV458_FIXED_BEFORE_THE_BUILD.md`, `CHECKPOINT_ADV458.md` (earlier, superseded by this file), the v1.1 text, `BUILD_RECEIPT_A1_V1_1.json`, `CHANGED_LINES_A1_V1_1.md`, `DIFF_A1_DRAFT1_VS_V1_1.txt`, `OUTPUT_ENUMERATION_A1_V1_1.txt`, `OUTPUT_R3_R9_R10.txt`, `scripts/` (build, enumeration, recomputation), `delegate_input/`, `delegate_output/REPORT.md`. Sources: PubMed metadata for PMIDs 37974179 and 16288044 (2026-12-04); the held NM_016373.4 record `ptc_readthrough_it4_e1a_20261028/input_NM_016373.4.gb`.

Cost (session_model_census --json, own project folder; the transcript is the newest in the folder, attributed by modification time): 69 turns, claude-sonnet-5-5 only, effort high, peak context 180 358, cache read 8 251 915, output 60 487 tokens; plus one delegate (sonnet, medium) 65 747 tokens. No receipts and no cards were added (no repurposing_view check owed). The first part of the window ended at a usage limit and resumed from a checkpoint commit.


Dated ruling (ADV host, 2026-12-04, from ADV-458; the text above is kept): E1 accepted (X6 needs Q4 EQUIVALENT); the V3b per-molecule Tier-2 clause stays on all no-effect lines; W2 ruled: X6 requires every reached row EQUIVALENT, otherwise X9, to be written as A1 v1.2 (with the wording points W1-W11 and the re-pointing of A1 cross-references to brief v1.3) by the ADV-459 window. A1 v1.1 is accepted as the draft to carry into the package.
