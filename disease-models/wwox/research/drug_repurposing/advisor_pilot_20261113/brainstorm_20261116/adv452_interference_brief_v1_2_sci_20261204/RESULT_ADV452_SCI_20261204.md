# ADV-452 RESULT: interference-test brief v1.2 (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, concentration or amount of anything. No external report was ingested; no outside contact; no mandate bound; the held ADV-407 worktree, SCI_CODEX and the sealed material were not touched.

**Headline.** v1.2 exists and is an offerable draft with the register question open. D1 is closed on every path my own trace and an independent diff-only reader could find; the independent read also found two further ways a GO could have been reached (a GO on a ratio that was only NOT SHOWN; a GO on a domain other than WW1 engagement), both closed in a second round. One design question is left for ADV (C4 below). v1.1 and the ADV-449 files are unedited (v1.1 sha256 995515de6e0a2a00...1a76a, as ADV-449 recorded).

## Files (this folder)
| File | What |
|---|---|
| `COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_V1_2_20261204.md` | the brief v1.2 (Section 15b is its change record) |
| `PREDICTIONS_ADV452_FIXED_BEFORE_THE_WORK.md` | predictions, fixed first |
| `REGISTER_REWRITES_D11_READY_TO_APPLY_ADV452.md` | the nine register rewrites, both registers, with `[OPERATOR TO STATE]` placeholders; register NOT chosen |
| `receipts/delta_counts_adv452.py` and `.output.txt` | my own script: grid 3 to 8 incl. 7; 35 / 28 / 21 rows; Monte Carlo cross-check |
| `receipts/build_v1_2.py` | the asserted-replacement build from the frozen v1.1 (82 replacements, each with an expected count) |
| `delegate_input/`, `delegate_output/DIFF_READ_REPORT.md` | the diff-only read: what it was given and what it returned |

Duplicate check by content (2026-12-04, before writing): grep of `disease-models` and `framework` for ADV-452, "v1.2" and brief file names found no interference-brief v1.2 (the only "v1.2" hits are the pup brief of ADV-398); only the ruling lines in ADV-431/448 and the assignment itself mention the repair.

## Predictions against outcome
| Prediction | Outcome |
|---|---|
| P1 k = 7 at planning SD 0.12; 0.086 gives k = 5 | REPRODUCED (SD 0.121: k = 7, product 0.853 at 35 rows; SD 0.086: k = 5, 0.949) |
| P2 35 rows: k = 5 / 6 / 7 at SD 0.08 / 0.10 / 0.12; 0.15 above 8 | REPRODUCED (SD 0.06: 4) |
| P3 product at k = 5, SD 0.10, 35 rows about 0.72 | REPRODUCED (0.721) |
| P4 fewer rows never need larger k | REPRODUCED (28 and 21 rows: equal or smaller k at every SD) |
| P5 quadrature equals Monte Carlo | REPRODUCED (largest difference 0.0002, five cells) |
| P6 factor 1.4 removes the bin overlap | REPRODUCED (0.700 < 0.714; 1.5 gives 0.750 > 0.667) |
| P7 the three committing sentences carry no rule | REPRODUCED (rewritten with no change to any decision rule) |
| P8 reader finds D1 closed, one or two minor points; contradiction around Tier-1-only possible | PARTLY: D1 closed (verdict NO to "a path to a GO without the gate"), but the reader found 4 contradictions and 2 gaps, more than predicted |
| E1 (local omission) vs E2 (structural) for D1 | E2 in part: the two clauses closed the four named lines, but the GO could still be reached over a ratio that was only NOT SHOWN (CR defined two ways) and for a non-WW1 domain (gate scoped by allele only). Counterexample to pure E1 found by the independent reader, not by my own trace. |

Counts, my script against ADV-449 (label: sheet = ADV-449 COLD_READ section 2 and `design_table_adv431.txt` last block): SD 0.12 row, v1.1 printed k = 8, ADV-449 k = 7, mine k = 7 (20-row basis product 0.921, 35-row 0.866): DIFFERENT NUMBER from v1.1, REPRODUCED against ADV-449. Example measured 0.07: k = 7; measured 0.05: k = 5. 35 rows at SD 0.08 / 0.10 / 0.12: 5 / 6 / 7, product at k = 5, SD 0.10: 0.72. Table 1 gains k = 7: 0.304. Replicate unit throughout: the run (independent experiment), cell line, no animals.

## D1 to D10 as applied (v1.2 line numbers after the second round)
| Defect | Repair in v1.2 |
|---|---|
| D1 | one **GO gate** (L131): V1(b) for the domain, V3a, V3b for the domain, allele and readout inside the GO scope; step 3 O4 and step 4 (L174 to L175), O1/O4/O7/O8 rows, the decisions and Section 16 all follow it; no gate means O7 |
| D2 | V3a, V3b, V1(b) failures block GO only; V1 split into (a) Tier 1 and (b) Tier 2 per domain; Tier-1-only configuration (L100 and Section 9) |
| D3 | "partner engagement per total tag A" replaces "function"; scope paragraph (Q230P Tier 1 only, G372R WW1 access only) |
| D4 | factor 1.4 |
| D5 | k = 7 in the grid; examples k = 7 and k = 5; Table 1 k = 7 |
| D6 | Table 3 (was 2b): 35 / 28 / 21 rows; rows named in Section 6 |
| D7 | qualification 12 to 14 per run, 48 to 56 |
| D8 | Q2 on the linear scale |
| D9 | warning sentence; INTERFERENCE / INERT / COMPETITION; [INF]; CR; IC. Kept: D, D1, D2 (construct and its two conditions, consistently named), N (null floor only) |
| D10 | tables 1 to 4; order sheet is the five-item list and names reference transcript, protein and isoform |
| Operator sentences | L30, L125, L210 and every "funder" rewritten neutrally; D11 list waits |

## The independent diff-only read, and what I did with it
Delegate: sonnet, effort medium (asked and, per its report, run; one delegate, one dispatch; 89,322 subagent tokens, 5 tool calls, about 2 min as the harness reported). It had only v1.2 (first round), the changed-lines list and the ADV-436 sentence; it was not told about my own residual observations. Report: `delegate_output/DIFF_READ_REPORT.md`. Verdict item 1: NO path to a GO that skips V3a, V3b, a qualified Tier-2 readout or an in-scope allele.

| Finding | Decision |
|---|---|
| C1 gate scoped by allele, not by readout: an SDR domain, if ever qualified, could give a GO against the ADV-436 sentence | APPLIED: gate (iv) names the readout (WW1 partner engagement per total tag A) |
| C2 CR defined two ways; the O4 definition allowed a GO over a ratio that was only NOT SHOWN and without Q4 | APPLIED: CR defined once in Section 2: every statement run EQUIVALENT up to it; no CR means no GO; O4 row and decisions point to it |
| C3 step 1 stopped all alleles on one allele's V1(a) failure and used the word UNRESOLVED outside O1 to O9 | APPLIED: O6 for that allele only; V5 and V6 for every allele they govern |
| C4 V3b may be met on Tier 1 alone ("or on Tier 1", v1.1 text) and then open an engagement GO | NOT CHANGED; left for ADV (below) |
| G1 O4 and O8 decisions lacked the G372R scope; G2 V3a undefined in Tier-1-only | APPLIED |
| Glosses: "Scope of a GO (ADV-436)" heading; 15a keeps old terms | APPLIED (heading now "programme ruling"; 15a says its terms are the old ones) |

The second-round edits were **not re-read by an independent reader** (one delegate allowed). I re-traced every GO sentence myself after the edits (grep of GO across v1.2: every one passes through the GO gate or states a block).

## For ADV
1. **C4 is a design decision, not a typo.** v1.1's V3b ("reads ADVERSE ... on that domain's Tier-2 signal or on Tier 1") means a candidate that only lowers wild-type amount can unlock an engagement GO. ADV-436 says "depressor V3b" without naming the signal. My recommendation: for a GO on WW1 partner engagement, require the depressor on that domain's Tier-2 signal (delete "or on Tier 1" for the GO gate); cost: GO is then harder to reach, which fits "NO-GO-capable until qualification". One clause, v1.3; I did not make it because it changes the design of the author's brief beyond D1 to D10.
2. **ADV-451 pointer.** The addendum A1 (main 883b4e6ae) landed while this window was pushing; v1.2 now carries one pointer sentence at the end of Section 14 and nothing else of the arm. Consistency with A1: its 35-row and 28-row columns (k = 4 / 5 / 6 / 7 / above 8 at SD 0.06 / 0.08 / 0.10 / 0.12 / 0.15, products 0.99 / 0.98 / 0.95 / 0.87 / 0.55) equal mine; its 20-row column is the v1.1 basis. The shared-condition counts after qualification, 138 at k = 3 and 230 at k = 5, are unchanged in v1.2 (qualification is 12 to 14 per run, 48 to 56 in all, with one to three candidate controls; A1 assumes one candidate, 48). No difference to report.
3. The v1.1 receipt files travel unedited; v1.2 says in its header that Section 8 governs where they differ and ships `delta_counts_adv452.py`.
4. Register: not chosen. Neutral text is valid in both; D11 list is ready.
5. Still open from ADV-449's list and not in scope here: nothing else of D1 to D10 remains.

## Validation rule (this window's deliverable; research decisions only)
| Element | Statement |
|---|---|
| Decision named | Whether the interference brief v1.2 is offered to the operator as a ready draft with the register question open, or held back. |
| Minimum useful result | D1 closed on every path by two readers (mine and an independent diff-only one), counts recomputed by my own script, D2 to D10 applied, the three committing sentences neutral, D11 list ready. Met, with the second-round edits read by me only. |
| GO action | Offer v1.2 to the operator as the draft; ask the register question; decide C4. |
| NO-GO consequence | If ADV rules C4 blocking, hold v1.2 and apply the one clause as v1.3 first. |
| Inconclusive use | None of the three files is a result; the brief's own O1 to O9 remain untested by data. |

## Limits
One brief, one author window, one independent reader for the first-round text; second round read by me. The reader saw only three files, so ADV-436 was given as one sentence. The counts assume independence of rows (a lower bound on reach) and treat the pellet row as the ratio-row approximation, as v1.1 did. The brief's Section 3 literature statements were not re-verified (out of scope; ADV-449 checked the PubMed metadata). Cost: see the census line in the message to ADV; the delegate's tokens above are from the harness report, not from a census of its transcript.


Dated ruling (ADV host, 2026-12-04, on C4): for a GO on WW1 partner engagement the depressor V3b must be shown on that domain's Tier-2 signal; a depressor shown only on Tier 1 (amount) proves the amount readout can fall, not that the engagement readout can, so it cannot license reading a no-signal engagement result as a GO. The words "or on Tier 1" are removed from the GO gate only (the V3b wording for the Tier-1 reading stays). One clause for v1.3, with a diff-only read of that clause and of the second-round edits that no independent reader has seen; addendum A1 (ADV-451) is to follow the same clause. v1.2 is otherwise accepted as the draft for the operator, register open, once v1.3 lands.
