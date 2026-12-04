# ADV-449 result: cold read of the interference-test brief v1.1, and the organoid reading time (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, concentration or amount of any drug, vector or plasmid.

**Header.** Order `assignments/ADV-449.md` (main dc0dcbd07). No mandate bound, mandate_watch untouched; no delegate; no outside contact; no spend; no Codex dossier opened; the held ADV-407 worktree not read; no external report involved (no sha256 to record). Predictions: `PREDICTIONS_ADV449_FIXED_BEFORE_THE_READ.md`, written before the brief, its receipts or the organoid lines were opened. Depth: the brief read in full; PubMed metadata and abstracts for its seven PMIDs plus the organoid paper; the held accepted manuscript of Steinberg 2026 at the Fig 6, Fig 1 and Results lines named. Measured cost (`session_model_census.py --json --dir` on this window's project folder, taken before this file and the landing were finished): 40 turns, claude-sonnet-5-5, effort read back high, peak context about 164k, output about 58.5k tokens, cache read about 3.58M tokens, cache creation about 154k; no delegate.

## Deliverables

| File | What |
|---|---|
| `COLD_READ_V1_1_ADV449_SCI_20261204.md` | day one / could not do / would misread; every printed count re-derived; ADV-436 and register check; 12 classified defects |
| `ORGANOID_TIMING_AND_CORRECTION_LISTS_ADV449_SCI_20261204.md` | week 7 vs week 16 settled at primary level; five dated correction lists |
| `PREDICTIONS_ADV449_FIXED_BEFORE_THE_READ.md` | predictions |
| `receipts/rederive_counts_adv449.py` and `.output.txt` | my own re-derivation, written from the brief alone (`python3 -I`, numpy only) |

## Answer first

1. **The brief is not yet a ready draft: one BLOCKING defect (D1).** A "qualified GO to R\*" is reachable through O4 and O8 with no condition that the interference positive control (V3b) passed, although V3b says it is required for any GO and ADV-436 says the brief is NO-GO-capable only until the readout is qualified (lines 127, 158-159, 177, 234). Repair is two short clauses. Eleven further defects are WORDING or LEFT-TO-LAB; none changes the design.
2. **Counts: everything re-derives except one grid hole.** Conditions (11, 8, 12, 48, 19, 35, 27, 138, 230), Tables 1, 2 (12 cells), 2b and 4 reproduce to the printed digit, with three exceptions that share one cause: the author's grid for k skips 7. At planning SD 0.12 the smallest k is **7** (product 0.92; k = 6 gives 0.76), not 8; the worked example (measured 0.07 -> planning 0.12) gives k = 7; measured 0.05 -> planning 0.086 gives k = 5, not "4 or 5". Table 2b also covers 20 of the 35 rows that O1 needs (Q4 rows missing): with 35 rows k is 5 / 6 / 7 at SD 0.08 / 0.10 / 0.12.
3. **Function-readout wording:** the title, section 1, Q3 and O3 say "function" where ADV-436 allows "equivalence of partner engagement per total tag A" (WW1); no sentence scopes a GO by allele (Q230P Tier 1 only).
4. **Register:** the brief takes the run register in every operative sentence and has no assess sentence. "Funds the work" (L28), "the funder acknowledges it in writing" (L122) and "Without it no work starts" (L194) commit the operator; an invitation register needs one new opening paragraph and about nine rewrites (list in the cold-read file).
5. **Organoid timing, settled from a held body:** replacement arm = infection at **week 10**, six weeks of culture, reading at **week 16** (Results and Fig 6 legend of the accepted manuscript). **Week 7 is a separate, untreated baseline cohort (Fig 1)**, not a second reading. ADV-412 does not print two conflicting reading times; its item 5 sentence is ambiguous and ADV-445 K11/P17 misread it. **No sentence of ADV-428 or ADV-435 changes** (neither prints the time). The pointer in the assignment to tx007 lines 134-136 and ADV-140 line 48 is for the arm's genotype, not for timing.

## Predictions scored

| Prediction | Outcome |
|---|---|
| P-A1 one BLOCKING defect survives | HELD in kind (D1); the sentence is not the one I guessed (I guessed a no-signal read as evidence against; it is a GO on a no-signal read) |
| P-A2 every count re-derives; if not, convention not slip | PARTLY: three printed numbers differ, all from the skipped k = 7 (a grid convention, not arithmetic): the cause part held, "every count" did not |
| P-A3 registers mixed in at least two sentences | NOT HELD in kind: one register throughout (run), no assess sentence |
| P-A4 ADV-436 limit stated once, not at the GO/NO-GO sentences | HELD in substance: V3b is stated at V3b, O1/O7 and the validation rule, but not on the O4/O8 paths (that is D1); the phrase "NO-GO-capable only" is absent |
| P-A5 LEFT-TO-LAB items (tag, expression matching, host) | HELD, plus a gap I did not predict: no reference transcript or accession for the variant numbering |
| E1 (two events) vs E2 (transcription slip) | E1 HELD; E2 NOT HELD; a third context (2021 arm at week 7) was found and left unopened |
| held notes carry one value each with a context word | NOT HELD: the pointed lines hold no timing; the timing lines carry week 10 and week 16 together, with week 7 as the baseline |
| consequence limited to a clause | HELD (zero sentences in ADV-428/435; two wording items in ADV-412 and ADV-445) |

## Validation rule (research decisions only)

| Element | Statement |
|---|---|
| **Decision named** | Whether the interference-test brief (ADV-431 v1.1) can be offered to the operator as a ready draft. |
| **Minimum useful result** | An independent reading of the repaired text with: counts re-derived by a separate script; every sentence checked against ADV-436; register sentences listed; defects classified. Delivered here for v1.1. |
| **GO action** | If D1 is repaired (two clauses) and the printed counts D5/D6 are corrected, the ADV host offers the brief to the operator with the register question open and the D11 list attached; a diff-only check of the changed lines is enough, not a third full read. |
| **NO-GO consequence** | If D1 stands, the brief is held back from the operator: a GO on a no-signal reading would be written in the programme's name. The one-clause repair is then the only action. |
| **Inconclusive use** | If the author disputes D1 (for example, that O4/O8 are meant to be read only after V3b), the sentence is amended to say so; the ten WORDING items are applied or declined individually and none blocks. |
| **What it does not decide** | Whether to run the test, who funds it, the register the operator chooses, or any statement about a person. |

## Limits

One reader, one pass; abstracts and metadata for the PubMed check; sources S1 to S10 other than PubMed abstracts not opened; the 35-row figure assumes independence as Table 2b does; the preprint and the 2021 organoid paper were not opened; the repaired brief has not been re-read.
