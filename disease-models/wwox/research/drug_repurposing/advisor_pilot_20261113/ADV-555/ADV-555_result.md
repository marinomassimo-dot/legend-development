# ADV-555 — three undefined referents repaired on the carisbamate, felbamate and fenfluramine cards (campaign advisor_pilot_20261113)

Measured cost (session_model_census.py --json on this window project folder, at writing): 31 turns, claude-sonnet-5-5, effort high, peak context 93,357 tokens, cache read 1.94 M, output 14.7 k; one fetch sub-call (web-fetch, 6.5 k tokens, one DOI redirect and one 403) and no legend-delegate.
Window: SCI (orchestrator by stated assumption), no mandate bound, own worktree `sci-adv555`, base main `7320a2989`, merged with `877aeea74` (ADV-554) before the final build; `fd534ad01` is an ancestor. Predictions: `ADV-555_predictions.md` (committed before any edit, build or lookup).
No dose, regimen, concentration or exposure figure of any drug is added: three phrases are replaced by wording and one public dataset identifier.

## 1. Verdict in one block

All three phrases are repaired by KIND A, each as one string in `continuous_compounds/README.md` (3 insertions, 3 deletions). Rebuilt Pages section after merging main `877aeea74` (ADV-554 landed while I worked; clean merge, no conflict): 242 cards, **only carisbamate, felbamate and fenfluramine differ** (`section_check.py`), base hash (main `877aeea74`, built in this window) `58979064dc849893d870a798cde155784d4d7861c5a0ab417aa4ad78ffd35f48` (485,273 bytes), **new section hash `59f1433bfaca714f183347990d8cc1b7e7058d277cffab87200f917faaefa361`** (485,404 bytes, +131); 0 unreviewed dosing hits on base and new; HTML skeleton, link targets (3, 3, 4) and Decision block text identical on the three cards. (Before the merge, on main `7320a2989`: base `f2b7aac8...50c4`, new `0093466c...d2b2`; superseded.) **Deviation to read first:** the fenfluramine identifier (the figshare DOI) was resolved only as far as a redirect; the dataset page returned 403 (section 4).

## 2. Predictions against outcome

| Prediction | Outcome |
|---|---|
| 1. Item 1 as ADV states, +26 characters, row 116 unchanged (0.9) | Held. Source string +26; the rendered card prints the sentence twice (the "What would move it forward" line and the paragraph), so `card_compare` reads +52 on the card. Row 116 untouched. |
| 2. Curve not tied to an identifier; KIND A "assumed"; 93%/97% reproduce (0.75) | Held. No held source states midpoint -55 mV / slope 7 mV (the felbamate dated note says the round's shifted-availability rows depend on an unreachable figure); a Boltzmann curve with those two numbers gives 0.935 and 0.970 at -73.62 and -79.25 mV (own recompute, printed values are "about 93%" and "about 97%": consistent). |
| 3. Figshare DOI only in ADV-499_result.md; KIND A possible if it resolves (0.65) | Held in part: the DOI appears in no card source and in one held result; it resolves (HTTP 302) to a figshare article slug carrying the paper's exact title, but the page itself is a 403; KIND A done with that limit stated (section 4). |
| 4. 3 cards, 0 dosing hits, links unchanged; merge conflict with ADV-554 (0.8 / 0.3) | Held: 3 cards, 0 hits, links unchanged. No conflict: ADV-554 landed during the window, merge clean. |

Explanations: E1 (leftover referent from the 2026-12-05 pass) held for items 1 and 2; E2 (hidden content) held for item 3, the workbook identity existed only in ADV-499_result.md. Counterexamples sought: a held source for the curve (none found by grep of the felbamate folder for "-55" and "midpoint"; the only hit is the paper's resting-potential row); a DOI that resolves to another paper (not seen: the slug names this paper).

## 3. The diff: every changed string

Card source: `disease-models/wwox/research/drug_repurposing/continuous_compounds/README.md`. Characters are of the rendered card text (`card_compare.py`, `LOG_card_compare.txt`).

| Id | Card | Kind | Characters before to after | Old | New |
|---|---|---|---|---|---|
| 1 | carisbamate (README l. 480) | A | 3017 to 3069 (+52, the sentence is printed twice; +26 per print) | "at matched sodium charge, recovery and initial recruitment" | "at matched sodium charge, recovery and initial excitatory and inhibitory recruitment" |
| 2 | felbamate (l. 530) | A | 3095 to 3081 (-14) | "so on an availability curve assumed by this round (midpoint about -55 mV, slope about 7 mV; not measured)" | "so on an assumed availability curve (midpoint about -55 mV, slope about 7 mV; not measured)" |
| 3 | fenfluramine (l. 668) | A | 3651 to 3739 (+88) | "run in this review from the deposited workbook, gives p about 0.25" | "recomputed from the authors' deposited figshare workbook (doi 10.6084/m9.figshare.35002810, sheet Seizure_parameter; not in the paper), gives p about 0.25" |

Notes per item.
- Item 1: the new words are the carisbamate disposition note's own (`carisbamate/exposure_and_disposition_20261127.md` line 32: "matched free drug, initial excitatory and inhibitory recruitment, and matched transient and late sodium charge"). The reopening criterion keeps its three matched variables on the page.
- Item 2: the PMID 34634460 sits earlier in the same sentence and is unchanged (resting potentials, mouse neocortical slices, neuron-specific Wwox knockout, 40 cells from 15 animals against 13 from 5, marked P < 0.05 against wild type in the source). The curve is not from that paper; the page now says it is assumed and not measured, and the next clause "this is sensitivity arithmetic, not a measurement" is unchanged. Not stated in the sentence and left to the dated note: that the assumption was made in the 2026-12-05 pass.
- Item 3: the n is already in the sentence (8 v 8 per-animal mean discharge frequencies; mouse, kainate model, PMID 43106051); the replicate unit is the animal. "recomputed ... not in the paper" replaces "run in this review" so the own-analysis status is kept without naming a pass. The sheet name and the DOI come from the ADV-499 result (line 158, which records the workbook md5 of the file it recomputed from); no value in the sentence changed (p about 0.25).

## 4. Identifier resolution and the 403 (item 3)

Identifiers resolved: Stocker et al. PMID 43106051, DOI 10.1002/epi4.70387, PMC13815928 (body present; the PMC text carries no data-availability statement, so the workbook DOI is not stated there). Workbook DOI 10.6084/m9.figshare.35002810: the doi.org URL returned a 302 to `figshare.com/articles/dataset/A_Preclinical_Pilot_Study_Exploring_E1R_and_Fenfluramine_as_Early_Interventions_Following_an_Epileptogenic_Insult/35002810`, whose slug matches the title of PMID 43106051; that figshare URL then returned **403 Forbidden** (2026-12-05, one request, body not read, not retried, no other route). That is recorded as a result: the page content (title, authors, files) was not read by this window. What stands behind the sheet name `Seizure_parameter` and the md5 is ADV-499's own recompute, not this window's. If ADV wants the identifier proven rather than supported, the fallback is KIND B on this clause (delete the DOI, keep "recomputed from the authors' deposited workbook"); the three edits are independent.

## 5. What was checked, and how

| Check | Result |
|---|---|
| Base build from main `877aeea74` in a detached temporary worktree (`repurposing_shareable_package.py --pages-out`) | section hash `58979064...5f48`, 242 cards, 485,273 bytes |
| New build | 242 cards, hash `59f1433b...a361`, 485,404 bytes |
| `ADV-464/section_check.py` base v new | added [], removed []; changed = carisbamate, felbamate, fenfluramine (`LOG_section_check_base_vs_new.txt`) |
| `card_compare.py` (copy of ADV-553's, three cards) | skeleton, link targets (3, 3, 4) and Decision text identical; one sentence-level difference per card (`LOG_card_compare.txt`) |
| `ADV-476/dose_scan.py` with the reviewed list, base and new | TOTAL unreviewed dosing hits 0, reviewed non-dosing hits 5, 42 files, both (`LOG_dose_scan_new.txt`). A first run without the reviewed list printed 5 hits: those are the same 5 reviewed non-dosing contexts, in files other than the three cards |
| `repurposing_view.py check`; `repurposing_shareable_package.py --check` | "view is current (full, it)", "view is current (shareable, en)", "package is current" |
| `scripts/test_structured_data_integrity.py`; `test_repurposing_compound_analyses.py` | 5 tests OK; 11 tests OK |
| `test_repurposing_view.py` (958 s in ADV-553) | not re-run: the edit is README prose inside three sentences and the view and package checks pass; ADV-553's full run covered the same files |
| `legend_lint.py .` | no FAIL line in the tail read; WARN and INFO lines are older registry items |

## 6. Observations beyond the edit (not edited)

1. No other card source in the README carries "this round" or "this review" (grep of the file after the edit); the dated notes still name the pass, which is where it belongs.
2. The felbamate dated note (`felbamate/reviewed_delta_20261205.md`, line 45) still says the card "names the assumed curve as the round's own"; that sentence now describes a state one step older than the card. Not edited (a dated note is not rewritten).
3. The workbook DOI is held only in `ADV-499_result.md` and now on the card; a one-line pointer in `fenfluramine/reviewed_delta_20261205.md` would let a later reader find the sheet name, but that file is a dated note owned by the earlier round.

## 7. Validation rule (ADV-555)

- **Decision changed.** The wording of the three cards and the expected section hash: new hash `59f1433b...a361` on base `877aeea74`.
- **Minimum useful result.** Old / new / kind / characters per card, the base and new hashes, the 3-card-only change, 0 dosing hits: delivered.
- **GO action.** ADV reads section 3 as a diff; if it holds, deploy the landed commit. Separate decision: keep the figshare DOI (KIND A, as landed) or reduce item 3 to KIND B because the dataset page was a 403.
- **NO-GO consequence.** The three edits are independent; a faulty one is reverted alone. The hash is on a base that already contains ADV-554; any later landing moves it.
- **Inconclusive use.** If the DOI is judged unproven, the card still reads correctly with "recomputed from the authors' deposited workbook" and no number moves.

## 8. Limits

Built-page text read, not the rendered browser view. One public DOI redirect and one 403 page; no PubMed beyond the held PMC full text of PMID 43106051 (its dose and amount figures were visible in the tool output and are not copied anywhere); no outside contact, no spend. No classifier or safeguard refusal. No private table, no individual-level detail. SCI_CODEX was not contacted, woken, edited or directed; the held ADV-407 worktree and the frozen RP-045 and sealed ADV-174/175 material were not read. Nothing here is medical advice.

## 9. Landing

LANDING_LINE
