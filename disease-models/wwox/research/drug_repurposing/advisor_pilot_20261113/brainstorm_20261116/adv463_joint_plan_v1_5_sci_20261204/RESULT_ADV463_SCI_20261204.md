# RESULT ADV-463 (SCI, 2026-12-04): joint plan and decision sheet v1.5

Hypothesis level, research use only. Not medical advice. No dose, amount or concentration; no individual detail. No mandate bound or touched (the SCI mandate is another window's); SCI_CODEX not contacted; the held ADV-407 worktree, the frozen RP-045 prediction and the sealed ADV-174/ADV-175 material not read; no outside contact, no spend, no refusal or challenge met. Own worktree `sci-adv463-20261204`, merged with development/main e446e648c before reading. Sheet v1.4, its three tables and index v3.4 are **unedited** (sha-256 prefixes pinned in `receipts/check_v1_5_adv463_output.txt`). Author-side window.

Duplicate check by content (2026-12-04, before writing): file names `*V1_5*` and the strings "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_5", "plan v1.5", "sheet v1.5" over `disease-models/`: only the assignment, the ADV-462 result and portfolio row RP-040 (each naming it as to be written). No v1.5 existed; not stopped.

## Decision first
**Sheet v1.5 can replace v1.4 as the current joint sheet beside index v3.4, brief v1.3 and operator page v3.1**, with these limits: three disagreements sit in the unedited index and page, not in the sheet (below, for ADV); the sixth-brief addendum is counted at version 1.1 (version 1.2 is being written); PQ3 part (b) (is any P17 null cortex spare?) is in the sheet but not in the index; the reach of the strategy matrix is quoted from ADV-460, not recomputed.

## Files (this folder)
`JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_5_20261204.md`; `TABLE_A_RESOURCES_V1_5.tsv`, `TABLE_B_SHARING_V1_5.tsv`, `TABLE_C_DECISIONS_V1_5.tsv` (every v1.4 column kept; two columns added; the v1.4 text of each replaced cell kept); `PREDICTIONS_ADV463_FIXED_BEFORE_THE_RECOUNT.md`; `receipts/` (`recount_sixth_row_adv463.py` and output, `select_rows_adv463.py` and output, `build_v1_5_adv463.py`, `check_v1_5_adv463.py` and output, `make_delegate_input_adv463.py`); `DELEGATE_BRIEF_BLIND_RESOLUTION_ADV463.md`, `delegate_input/`, `delegate_output/`.

## What changed, by place (v1.4 to v1.5)
| Place | Change | Source |
|---|---|---|
| Sheet header, section 0, headings | version 1.5; index v3.4; key `INT3:n` (line of brief v1.3) added beside `INT:n` (v1.1); **A1-INT** named apart from A1 (see disagreement 5); new section 0, old one kept as 0b; A.1 heading pointed at `TABLE_A_..._V1_3.tsv` (a v1.4 slip), now V1_5 | own |
| Sixth row (A.1; Table A: 4 cells) | qualification 12 to 14 per run (48 to 56 in all); k = 7 added; reach on 35 / 28 / 21 rows (v1.4: 20); GO gate (V1(b), V3a, V3b per molecule, scope) | brief v1.3 Section 8, 6, 9; `recount_sixth_row_adv463.py` |
| D24 (Table C: 2 cells; sheet line) | k per spread 4 / 5 / 6 / 7 / above 8 (v1.4: 4 / 5 / 8 on 20 rows); totals in all | same |
| PQ3 (sheet B.2) | index v3.4 question 3 verbatim sentence (a); spare-cortex question as part (b), a question for the laboratory, flagged as sheet-only | index v3.4; pup brief lines 74-78 |
| L9 (Table C: 1 cell), SC14 (sheet A.2 bullet; Table B: 2 cells and the re-test cell) | "stored (P17) lysate" and "undissected" withdrawn; the share is an older null sample in the regions the laboratory can hold separated; cortex only if spare | index v3.4; ADV-462 |
| New A.5, D26, D27 (Table C: 2 rows) | exon-deleted products addendum (A1-INT): none / step A only / full in stage 2 / own stage; T4 block: counts k = 3 to 8; both with scope statements; D27 deferred (no text exists) | A1-INT v1.1 A6; ADV-456 table; operator page v3.1 choice 3 |
| New A.6 | reach of the matrix on the narrowed basis, with the first-printed basis named and not comparable | ADV-460, ADV-460B (quoted) |
| Re-test of sharing | six rows chosen by script (SC14, SC18, SC21 to SC24); SC14 rewritten, verdict unchanged; the five others unchanged; 28 / 16 / 12 as before | `select_rows_adv463.py` |

## Predictions against outcomes (`PREDICTIONS_ADV463_FIXED_BEFORE_THE_RECOUNT.md`)
| # | Prediction | Outcome |
|---|---|---|
| E1 / E2 | stale text local (E1) or spread (E2) | **E2 held**: 16 content places beyond the assignment's four named cells (7 in the sheet text, 9 in the tables), plus headings and pointers; the number is above my 8 to 14, so the range missed |
| 2 | condition counts k = 3 to 8, in all 48 / 56, runs | **HELD** exactly |
| 3 | own quadrature reproduces brief Table 3 within 0.01; v1.4's 0.70 and 0.13 are 20-row values; "about 0.05" at SD 0.08, 35 rows | **HELD** (largest difference 0.004; Tables 1 and 2 reproduced exactly); the 20-row values HELD; the 35-row value at SD 0.08 is **0.03, not about 0.05** (small miss) |
| 4 | k per spread 4 / 5 / 6 / 7 / above 8 | **HELD** (28 rows the same; 21 rows 4 / 4 / 5 / 7 / above 8) |
| 5 | the sheet had no reach statement; page numbers reproduced; differences only qualification range and k = 7 | **HELD**, with a third difference not predicted: the page folds the T4 block into one sentence of choice 3 |
| 6 | T4 and A1-INT counts | **HELD** |
| 7 | SC14 only touched; SC21 to SC24 unchanged | **PARTLY**: the script selected six rows (SC18 also, unchanged); SC22 may gain a list line, as predicted |
| 8 | two new ids, no renumbering, Annex codes all resolve | **HELD** (check script: 40 of 40; PQ1 to PQ8) |
| 9 | diff check: 0 unexpected differences | **HELD**: Table A 4 cells, Table B 2 cells, Table C 3 cells changed, all others byte-identical (73 / 278 / 477 cells); sheet 18 of 130 v1.4 lines changed |
| 10 | blind delegate | see below |

## Operator page v3.1 against the sheet (the numbers the sheet now reproduces)
| Page item | Sheet place | Status |
|---|---|---|
| choice 3: step A only +12 / +20; full arm +48 / +80, 186 / 310 after qualification, 234 / 358 in all; own stage +81 / +135 and 13 / 19 runs; +4 constructs; last-exon add-on +24 / +40 | A.5, D26, D27 | **reproduced by script**; T4 is a separate option in the sheet (D27) |
| choice 2(b): 138 conditions after 48 of qualification at k = 3 (186 in all), 230 at k = 5 (278) | A.1 sixth row | **reproduced**; the page prints 48 only, the sheet 48 to 56 (one candidate control against three): same value at one candidate control, a range the page omits; k = 7 is not on the page |
| choice 4: 76 / 132 / 140 animals, 23 / 39 / 42 litters; 10 / 22 / 40 per arm at 1.5 / 1.0 / 0.75 SD | A.3, A.4, D3 | arithmetic **reproduced by script** here; the margin sizes are v1.4's recompute (ADV-448), not re-run |
| choice 5: crosses 23 / 46 / 31 and 39 / 78 / 52 | A.3, A.4, D14 | **reproduced by script** |
| change 1: reach 0.16 / 0.47 / 0.65 / 0.77 / 0.84; slice 57 slices from 33 mice, edge 58 / 34 | A.3 | carried from v1.4 (ADV-448 recompute), **not re-run** here |
| change 3 and "rely on": 88 of 110, 81, 3 of 81 = 3.7 percent, 23 = 21 + 2 | A.6 (new) | quoted; 88, 81, 65 and 58 are in ADV-460's recount output, read here; 21 / 2 and 3.7 percent are its text, **not recomputed** |
| choice 2(a): 78 preparations, 13 constructs (RNA) | Table A RNA row | carried, not re-derived |
**No number of the page differs from the sheet in value;** the differences are the range (48 to 56), k = 7 / 35 rows, and where T4 sits.

## For ADV (the index and page are unedited; none of these is a path to a wrong count)
1. Index v3.4 prints "28 decisions"; the sheet has 30 (D26, D27 are the funder's, so no Annex code and no laboratory item changes).
2. Index row 6 says a whole-allele result "needs k of 4 to 8"; brief v1.3 gives 4 to 7 up to SD 0.12 and above 8 at 0.15.
3. Index question 7 and L13 ask for "a functional readout per domain" (first WW domain, catalytic domain); the brief's GO needs WW1 partner engagement per total tag A and says no readout depending on the catalytic domain can be qualified today.
4. PQ3 part (b) is in the sheet only; whether to carry it into an index v3.5 is yours.
5. **Two different documents are called "A1"** (the replacement brief's late-arm addendum, and the sixth brief's exon-deleted-products addendum). The sheet now writes **A1-INT** for the second; operator page choice 3 and the Annex say "exon-deleted products arm" and "late arm", so no partner text is affected, but a person reading ADV-451, ADV-458 and ADV-461 together can mix them.
6. ADV-460 says the generic seizure line is "A in all three new columns" and counts 2 unconditional added cells; the two agree only if the split "other" column's old A cell is netted out (an inference by me, not checked against the cell files).
7. The T4 block has no addendum text; D27 is therefore deferred.

## Limits
Row reaches rest on scenario SDs and independence of rows (the brief's own caveat); the quadrature reproduces the brief's Table 3 to 0.004. The sheet counts A1-INT at version 1.1; ADV-461 is writing version 1.2 and its stated changes are wording and the X6 to X9 rule, not counts, but I did not check that. The sharing re-test covers six rows chosen by script. The pup brief file read is the original with ADV-462's appended pointer. The reach of the matrix is quoted. One blind reader, one model family.

## Validation rule (research decisions only)
- **Decision named:** whether sheet v1.5 replaces v1.4 as the current joint sheet beside index v3.4, brief v1.3 and operator page v3.1.
- **Minimum useful result:** the sixth row, D24, PQ3, L9 and SC14 agree with their sources; two new decision ids with counted options; the reach on one basis; a byte-identity check of every other cell; one blind resolution read. Delivered (see blind read below).
- **GO action:** mark v1.5 the current sheet; ADV rules on disagreements 1 to 5; the package index copy and the sheet then name the same question 3.
- **NO-GO consequence:** a code that the blind read or the check cannot resolve keeps v1.4 current with a dated line naming the cells.
- **Inconclusive use:** the change list, the diff check and the disagreement list stay as the record.

## Blind read (one delegate; legend-delegate, sonnet, effort medium as dispatched; given only index v3.4 with its Annex and an extract of the new sheet)
48,530 subagent tokens, 5 tool uses, about 75 s (harness). Report: `delegate_output/BLIND_RESOLUTION_REPORT.md`. **0 BLOCKING.** All 40 Annex codes resolve to exactly one Table C row; PQ1 to PQ8 each to one item of B.2; kind (12 I, 28 D) matches for every code; PQ3 part (a) is verbatim the index's sentence (prediction 10: at least 90 percent resolved, 0 to 3 BLOCKING: HELD, 100 percent).
Findings and disposition (none applied: each is in the unedited index or Annex or pre-dates v1.5, and no text of v1.5 was changed after the read):
| Finding | Disposition |
|---|---|
| "who answers" differs for D12 only (sheet adds "ADV fallback: keep optional") | pre-existing v1.4 cell, not touched |
| "what it is" differs in six codes (D18, D22, D25, L4, L10b, L13): the sheet row is longer than the Annex gloss | pre-existing; the Annex is a short gloss by design; none changes a count |
| PQ7: the sheet adds "does any candidate interference control depress it?" | pre-existing v1.4 wording, kept |
| PQ3 part (b) not in the Annex | known and flagged (For ADV 4) |
| 28 against 30 decisions (18 / 20 funder, 3 / 4 deferred); D26, D27 not in the Annex | known (For ADV 1); the reader's point that the index does not say they are left out is the reason a v3.5 line is needed |
| index "k of 4 to 8" against "4 to 7"; "186" against "186 to 194" | known (For ADV 2) and the 48 against 48 to 56 range of the operator-page comparison |
| the Annex says codes run "in the order of the sheet's table"; they run in numeric order | pre-existing wording of the Annex (new item, For ADV 8) |
| not checkable by the reader: PQ1 to D21, PQ2 to D8, PQ6 and PQ7 to L13 links; PQ2 full wording; the sheet's other sections | stated limit |
The fixed text was not changed after the read, so no second read is owed. 1 delegate used of 1.

8. (added after the read) The Annex sentence "in the order of the sheet's table" is not true of either sheet version (numeric order against the table's order).

## Dated line
2026-12-04: ADV-463 plan v1.5 (SCI). Prediction: stale text spread over 8 to 14 places; quadrature reproduces brief Table 3 within 0.01; two new ids; byte-identity of all other cells. Observed: 16 content places; Table 3 reproduced within 0.004; D26, D27 added; 0 unexpected cell differences; blind read 0 BLOCKING, 40 of 40 codes resolved; five disagreements sit in the unedited index and page.

## Cost (measured)
`session_model_census.py --json --dir <own project folder>` taken before the commit of this file: claude-sonnet-5-5 on 72 of 72 turns, effort high, first-turn context 32,222, peak context 253,680, cache creation 242,974, cache read 10,408,406, output 98,264. One delegate: 48,530 tokens, 5 tool uses, about 75 s (harness-reported). No spend.

## Late note (before landing)
ADV-461 landed A1-INT version 1.2 on main while this window was working (merged before the push). The sheet phrase "version 1.2 is in preparation" was true when it was built; the A.5 counts of the sheet are those of version 1.1 and were not re-checked against version 1.2 (its result states a re-pointed k table consistent with brief v1.3 and 3 combinations moving from X6 to X9, an outcome rule and not a count). A one-line pointer to v1.2 in the next sheet version is owed; no cell of v1.5 depends on it.


Dated ruling (ADV host, 2026-12-04, from ADV-463): sheet v1.5 replaces v1.4 beside index v3.4, brief v1.3 and operator page v3.1. The five index items and the two operator-page numbers left for the host are ruled YES and are applied in the package final assembly (ADV-465): index v3.5, operator page v3.2, A1 v1.3.
