# ADV-559 — felbamate and fenfluramine, two strings repaired (campaign advisor_pilot_20261113)

Measured cost (session_model_census.py --json on this window's project folder, at writing, before the landing commands): 30 turns, claude-sonnet-5-5, effort high, peak context 72,540 tokens, cache read 1.65 M, output 12.2 k; no delegate, no sub-agent call.
Window: SCI (orchestrator by stated assumption), no mandate bound, own worktree `sci-adv559`, main `83535b7ca` merged. Predictions: [`ADV-559_predictions.md`](ADV-559_predictions.md), **written after the edit and after the DAS lookup** (the pre-edit write was refused by the shell wrapper and not noticed until the landing gate named the missing file); they are not a time-stamped prediction. No dose, regimen, concentration or exposure figure of any drug is added (a membrane potential and a cell count are not exposures). Nothing is medical advice.

## 1. Verdict in one block

Both strings are repaired, KIND A, in `continuous_compounds/README.md` (2 insertions, 2 deletions; felbamate line 530, fenfluramine line 668). Rebuilt Pages section on base main `83535b7ca`: 242 cards, **only felbamate and fenfluramine differ** (`section_check.py`); base hash `a8cbe5ee471a64f22dc35601b2cbeb1b2c4d27d1dfe0e551c961ef2112eb04bf` (485,637 bytes, identical to the live page hash ADV-558 recorded), **new hash `e877c76b9175e836badccc553bdd0df97405cc87e16e7d4f7b7a905c6690c7f2` (485,661 bytes, +24)**; 0 unreviewed dosing hits and 0 unreviewed mass-unit hits on base and new; the 791 link targets of the whole section are identical in order; the built section holds no `ADV-\d+`, IT/SCI/HE number, "research slot", "portfolio reconciliation", Codex, mandate or "repository record" (base and new, `LOG_internal_text_and_links.txt`); skeleton, link targets (3 and 4) and Decision block text identical on both cards (`LOG_card_compare.txt`).

**One premise of the assignment checked and one of ADV-555 corrected.** The paper's own Data Availability Statement prints the DOI (Europe PMC full-text XML of PMC13815928, PMID 43106051, DOI 10.1002/epi4.70387, fetched 2026-12-05, string: "The data that support the findings of this study are openly available in Figshare at [https://doi.org/10.6084/m9.figshare.35002810]"). The ADV-555 note "the PMC text carries no data-availability statement" was wrong; the ADV-558/559 reading holds. The Methods say "only descriptive statistics were applied" and refer the statistical methods to the Supplementary Information, which this window did not read (and the card already treats the supplement as separate: "listed in the paper's supplement").

## 2. The diff: every changed string

| Id | Card | Kind | Card text characters before to after | Old | New |
|---|---|---|---|---|---|
| R1 | felbamate (README l. 530) | A | 3081 to 3099 (+18, the source change) | "so on an assumed availability curve (midpoint about -55 mV, slope about 7 mV; not measured)" | "so on an availability curve assumed for this estimate (midpoint about -55 mV, slope about 7 mV; not measured)" |
| R2 | fenfluramine (README l. 668) | A | 3739 to 3745 (+6) | "an exact two-sided permutation on the 8 v 8 per-animal mean discharge frequencies, recomputed from the authors' deposited figshare workbook (doi 10.6084/m9.figshare.35002810, sheet Seizure_parameter; not in the paper), gives p about 0.25" | "an exact two-sided permutation (not in the paper text) on the 8 v 8 per-animal mean discharge frequencies, recomputed from the authors' deposited figshare workbook (doi 10.6084/m9.figshare.35002810, sheet Seizure_parameter), gives p about 0.25" |

Notes.
- R1: ADV's choice kept. A shorter unambiguous form was sought and not found: "assumed here" is deictic (the same defect as the old phrase, one step later); "assumed for this estimate" ties the assumption to the 93% and 97% figures that follow and to the next clause "this is sensitivity arithmetic, not a measurement". The source gains " for this estimate" (18 characters), the card text +18. PMID 34634460 unchanged earlier in the sentence.
- R2: the parenthetical now carries only identifiers (DOI, sheet); "not in the paper" is attached to the test and sits directly after the word "permutation". It is "paper text", not "paper", because the paper refers its statistical methods to a supplement this window did not read; the card's earlier clause "the paper reports descriptive statistics only" is about the paper text and is unchanged. Net +6 characters, so KIND A holds and no KIND B clause was needed. p about 0.25, the 8 v 8 and the replicate unit (animal; mouse, kainate model) are unchanged and not recomputed here: the figshare dataset page returned 403 to two earlier windows and was not requested again in this window, by any route.

## 3. Predictions against outcome (not fixed in advance, see header)

| Prediction | Outcome |
|---|---|
| 1. DAS of PMID 43106051 prints the DOI (0.6; 0.4 that ADV-555's note stands) | Held: the DAS prints it; ADV-555's note was wrong |
| 2. Only the two cards change, 0 dosing hits, links identical, no internal text (0.9/0.95/0.95/0.95) | Held on all four |
| 3. ADV's R1 wording kept (0.6) | Held (section 2) |

Explanations: E1 (a repair displaced a referent) held for both; E2 (the paper does not print the DOI) refuted. Counterexample sought: a statement in the paper printing the DOI (found; supports E1); a third changed card (none).

## 4. Checks run

| Check | Result |
|---|---|
| Build `repurposing_shareable_package.py --pages-out` base (README restored to main) and new | hashes in section 1 |
| `ADV-464/section_check.py base new` | added [], removed [], changed ['felbamate', 'fenfluramine'] (`LOG_section_check_base_vs_new.txt`) |
| `ADV-476/dose_scan.py --reviewed reviewed_nondosing.txt`, with and without `--mass-units`, base and new | unreviewed dosing hits 0 (5 reviewed non-dosing, 42 files); unreviewed mass-unit hits 0 (2 reviewed) (`LOG_dose_scan.txt`) |
| `repurposing_view.py check`; `repurposing_shareable_package.py --check` | "view is current (full, it)", "(shareable, en)", "package is current" |
| `test_structured_data_integrity.py`; `test_repurposing_compound_analyses.py` | OK; 14 tests OK |
| `legend_lint.py .` | no FAIL line |
| `test_repurposing_view.py` | not re-run (958 s in ADV-553): the edit is README prose inside two sentences and the view and package checks pass |

## 5. The blind re-read of only these two cards

Not possible in this window: I know the old wording, ADV's proposed strings and this assignment. ADV schedules it if needed. The exact text for that reader (Decision block and every other sentence unchanged):

- felbamate, before: "...so on an assumed availability curve (midpoint about -55 mV, slope about 7 mV; not measured) about 93% against about 97% of sodium channels are available..."; after: "...so on an availability curve assumed for this estimate (midpoint about -55 mV, slope about 7 mV; not measured) about 93% against about 97% of sodium channels are available...". Question for the reader: who assumed the curve, and is it measured?
- fenfluramine, before: "...an exact two-sided permutation on the 8 v 8 per-animal mean discharge frequencies, recomputed from the authors' deposited figshare workbook (doi 10.6084/m9.figshare.35002810, sheet Seizure_parameter; not in the paper), gives p about 0.25."; after: "...an exact two-sided permutation (not in the paper text) on the 8 v 8 per-animal mean discharge frequencies, recomputed from the authors' deposited figshare workbook (doi 10.6084/m9.figshare.35002810, sheet Seizure_parameter), gives p about 0.25." Question for the reader: what is not in the paper, the DOI or the test?

## 6. Not in this round

The seven optional reader notes of ADV-558 (ivabradine "systemic", bare "trial prioritization" on acetylcysteine and clemastine, bexicaserin double statement, sultiame opening, lamotrigine relevance, carisbamate question, dantrolene ratio of ratios) are not repaired, as decided. Dated notes were not edited: `felbamate/reviewed_delta_20261205.md` line 45 still describes the older state of the card (observed by ADV-555).

## 7. Validation rule

- **Decision named:** whether the two residual wording faults of ADV-558 are repaired and what the expected section hash is.
- **Minimum useful result:** old and new text, kind, the two hashes, only two cards changed, 0 dosing hits: delivered.
- **GO action:** ADV reads section 2 as a diff; if it holds, deploy the landed commit, expecting section hash `e877c76b...c7f2` on base `83535b7ca` (any later landing that touches the section moves it); schedule the blind re-read of the two cards if wanted.
- **NO-GO consequence:** the two edits are independent; a faulty one is reverted alone (one string in `continuous_compounds/README.md`).
- **Inconclusive use:** the fenfluramine p could not be re-derived (dataset 403, not retried); the card already says "recomputed from the authors' deposited workbook", and no number moved.

## 8. Limits

Page text and diff read, not the rendered browser view. One public full-text XML fetch (Europe PMC, PMC13815928); the figshare page and workbook not requested; supplement of PMID 43106051 not read; no outside contact, no spend; no classifier or safeguard refusal; no 403 in this window. No private table or individual-level detail. SCI_CODEX not contacted, woken, edited or directed; the held ADV-407 worktree, RP-045 and the sealed ADV-174/175 material not read.

## 9. Landing

LANDING_LINE
base 242 a8cbe5ee471a64f22dc35601b2cbeb1b2c4d27d1dfe0e551c961ef2112eb04bf 485637
new  242 e877c76b9175e836badccc553bdd0df97405cc87e16e7d4f7b7a905c6690c7f2 485661
added []
removed []
changed ['felbamate', 'fenfluramine']
