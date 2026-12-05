# ADV-553 — orphan "Source-reviewed additions of 2026-12-05" lead-in deleted on 11 cards (campaign advisor_pilot_20261113)

Measured cost (session_model_census.py --json on this window project folder, at writing): 42 turns, claude-sonnet-5-5, effort high, peak context 102,358 tokens, cache read 3.05 M, output 29.5 k, no delegate.
Window: SCI (orchestrator by stated assumption), no mandate bound, no delegate, own worktree `sci-adv553`, base main `8de54219b`. Predictions: `ADV-553_predictions.md` (written before any card link, dated note or build was opened).
No dose, concentration or amount of any drug is added or kept: only sentences are deleted (one word group is replaced on one card, section 3, F1).

## 1. Verdict in one block

The lead-in is deleted on all 11 cards (10 by plain deletion, 1 by deletion plus a forced referent repair); each of the 11 cards keeps its link to its own dated note (`reviewed_delta_20261205.md`), so no note is orphaned. **Deviation to read first:** (a) fingolimod needed a second string (F1) because its next sentence began "None of these additions...", which would have lost its referent; (b) carisbamate "initial recruitment" is NOT deleted (section 4), because it is a matching condition of the card's reopening criterion, not a pointer. Rebuilt Pages section: 242 cards, ONLY the 11 listed cards differ, each only by the deleted sentence (fingolimod: that sentence plus the F1 repair); base section hash `32b8b580d0e96cb29b884923f7cf41238eebe4fa82e69709a2db4c8252934d73` reproduced from main `8de54219b` in this window; new section hash `f2b7aac8f3be055faa116b049f3ac4b086c27285d06ed6019b732f2935f750c4`; 0 unreviewed dosing hits (base and new); HTML skeleton, link targets and Decision block text identical on all 11 cards. The decision (whether the next deploy removes the orphan lead-in from the 11 cards) is ADV's; the diff is in section 3.

## 2. Predictions against outcome

| Prediction | Outcome |
|---|---|
| 1. 11 cards, built count 11 (0.7) | Held: 11 README hits (lines 444 to 804), 11 cards in the built section (`ca-card` articles containing the sentence). Pridopidine's sentence sits in a register-row cell (README line 804) that the generator merges into the card; the card's own paragraph and links are at line 306. |
| 2. 10 or 11 of 11 keep a link to the dated note (0.75) | Held, 11 of 11 in the built card (pridopidine included: the link is in its paragraph at line 306, not in the row cell, so a README-row reading alone would have called it orphaned). |
| H1 (boilerplate, notes still linked) | Held. Counterexample sought (a card whose only route is the lead-in itself): not found. |
| H2 (some lead-ins carry content no other sentence repeats), at least two cards (fingolimod, relutrigine, pridopidine named) | Not held as predicted: all 11 lead-ins are single sentences that contain no clause found nowhere else. The pridopidine parenthesis ("conditional ex vivo SIGMAR1 probe; systemic pediatric WWOX priority not advanced; a priority for laboratory work and not advice about treating anyone") is repeated on the card in its own words ("Retain as a conditional ex vivo SIGMAR1 perturbation; no systemic pediatric WWOX priority is assigned now (a priority for laboratory work, not advice about treating anyone)"), checked in the built card. Held in a different form: fingolimod's NEXT sentence depends on the lead-in ("None of these additions"), which I had not predicted. |
| 3. "initial recruitment" deleted by KIND B (0.7) | Not held: not deleted, section 4. |
| 4. Only listed cards differ, each shorter by 100 to 250 characters, 0 dosing hits, hash changes | Held except pridopidine (-313, longer sentence with the parenthesis). |
| 5. A diff reader finds an error in my edits (0.2) | Open: this is the diff ADV reads. The weak points are F1 and the carisbamate hold. |

## 3. The diff: every deleted string

Card source: `disease-models/wwox/research/drug_repurposing/continuous_compounds/README.md` (11 lines changed, 11 insertions and 11 deletions). Strings are applied by `apply_edits.py` (each old string, extended by the first words of the sentence that follows, matches exactly once; the following words are kept). Characters are of the rendered card text (`card_compare.py`, `LOG_card_compare.txt`).

| Id | Card | Kind | Characters before → after | Old (deleted) | New |
|---|---|---|---|---|---|
| S1 | soticlestat | B | 3008 → 2882 (-126) | "Source-reviewed additions of 2026-12-05, each at its stated depth and none changing the disposition, comparison or next step." | (deleted) |
| F1 | fingolimod | B + referent repair | 4971 → 4872 (-99) | "Source-reviewed additions of 2026-12-05, each at its stated depth and none changing this disposition. None of these additions is a WWOX preparation: they come from" | "None of the findings below is a WWOX preparation: they come from" |
| B1 | bexicaserin | B | 2980 → 2857 (-123) | "Source-reviewed additions of 2026-12-05, each at its stated depth, none changing the disposition, comparison or next step." | (deleted) |
| R1 | relutrigine | B | 4000 → 3898 (-102) | "Source-reviewed additions of 2026-12-05, each at its stated depth and none changing this disposition." | (deleted) |
| C1 | carisbamate | B | 3143 → 3017 (-126) | "Source-reviewed additions of 2026-12-05, each at its stated depth and none changing the disposition, comparison or next step." | (deleted) |
| E1 | felbamate | B | 3221 → 3095 (-126) | same wording as S1 | (deleted) |
| T1 | stiripentol | B | 4029 → 3927 (-102) | same wording as R1 | (deleted) |
| N1 | fenfluramine | B | 3750 → 3651 (-99) | "Source-reviewed additions of 2026-12-05, each at its stated depth, do not change that disposition." | (deleted) |
| U1 | rufinamide | B | 2079 → 1943 (-136) | "Source-reviewed additions of 2026-12-05 (one paper in open full text, one at abstract depth) do not change this card's deferred status." | (deleted) |
| A1 | lacosamide | B | 2052 → 1952 (-100) | "Source-reviewed additions of 2026-12-05 (open full text) do not change this card's deferred status." | (deleted) |
| P1 | pridopidine | B | 4582 → 4269 (-313) | "Source-reviewed additions of 2026-12-05 (the full table is the dated note beside the dossier), none changing the disposition (a conditional ex vivo SIGMAR1 probe; systemic pediatric WWOX priority not advanced; a priority for laboratory work and not advice about treating anyone), the comparison or the next step." | (deleted) |

Quoted passage for each deletion: none (a deletion; no sentence named a paper). Route to the dated note after the edit, per card (link label and target in the built card, identical before and after): soticlestat "Reviewed additions, 2026-12-05" → `soticlestat/reviewed_delta_20261205.md`; fingolimod, relutrigine, stiripentol, fenfluramine, rufinamide, lacosamide, pridopidine "Reviewed additions of 2026-12-05" → `<compound>/reviewed_delta_20261205.md`; bexicaserin, carisbamate, felbamate "Reviewed additions, 2026-12-05" → `<compound>/reviewed_delta_20261205.md`. All 11 files exist in the folder and are unchanged. The built section no longer contains the string "Source-reviewed additions" at all.

**F1, the one deviation from "delete the sentence and change nothing else".** On fingolimod the sentence after the lead-in read "None of these additions is a WWOX preparation: they come from healthy or non-WWOX mouse and rat cultures and animals and from one small patient series." Without the lead-in "these additions" points at nothing, which is the defect class this round removes. I replaced only "None of these additions" with "None of the findings below"; the rest of the sentence is untouched. If ADV prefers the strict reading, the alternative is to restore the fingolimod lead-in and leave that card out of the series; F1 alone cannot be reverted without recreating the dangling "these additions".

## 4. Carisbamate "initial recruitment": held, with the replacement ready

Old: "Reopen for age-relevant free exposure and a selective WWOX benefit at matched sodium charge, recovery and initial recruitment." Not edited.
Reason (read in `carisbamate/exposure_and_disposition_20261127.md`, line 32, "Discriminating test"): the note's matching list is "matched free drug, initial excitatory and inhibitory recruitment, and matched transient and late sodium charge over the full train and after recovery". "Initial recruitment" is therefore one of the three matched variables of the reopening criterion (it is also in the hypothesis row of the same README, the question of row 116 "At matched sodium availability and initial recruitment..."), not a pointer and not the exposure qualifier that "late recruitment" was in ADV-551 C1. Deleting it leaves a grammatical decision line but a weaker criterion (two matched variables instead of three), so "the decision line stays complete" is not met in substance.
Candidate for ADV, if the unresolved referent is to be removed: KIND A, old "matched sodium charge, recovery and initial recruitment" → new "matched sodium charge, recovery and initial excitatory and inhibitory recruitment" (the note's own words, +26 characters), or KIND B, new "matched sodium charge and recovery" (-21 characters). Either is one string, and both leave row 116 unchanged. I recommend KIND A. Neither was applied.

## 5. What was checked, and how

| Check | Result |
|---|---|
| Base build from main `8de54219b` (`repurposing_shareable_package.py --pages-out`) | section hash `32b8b580...2934d73` (486,325 bytes), equal to the hash the assignment names |
| New build after the 11 edits | 242 cards, hash `f2b7aac8f3be055faa116b049f3ac4b086c27285d06ed6019b732f2935f750c4` (484,863 bytes) |
| `ADV-464/section_check.py` base v new | added [], removed []; changed = bexicaserin, carisbamate, felbamate, fenfluramine, fingolimod, lacosamide, pridopidine, relutrigine, rufinamide, soticlestat, stiripentol (`LOG_section_check_base_vs_new.txt`) |
| `ADV-553/card_compare.py` on the 11 cards | HTML skeleton identical, link targets identical (3 to 5 links per card), Decision block text identical on all 11; exactly one sentence-level difference per card, the one in section 3 (`LOG_card_compare.txt`). Card title, tag, strand and role sit in the identical skeleton and text outside that sentence |
| `ADV-476/dose_scan.py` on both builds with the reviewed list | TOTAL unreviewed dosing hits 0, reviewed non-dosing hits 5, 42 files, base and new (`LOG_dose_scan_new.txt`) |
| `repurposing_view.py check`, `repurposing_shareable_package.py --check` | "view is current (full, it)", "view is current (shareable, en)", "package is current" |
| `scripts/test_structured_data_integrity.py` | Ran 5 tests, OK (read before committing) |
| `framework/scripts/test_repurposing_compound_analyses.py` | Ran 11 tests, OK |
| `framework/scripts/test_repurposing_view.py` | Ran 241 tests in 958 s, OK (`LOG_test_repurposing_view.txt`; the "FAIL (1 violation)" line in that log is the test's own negative case) |

## 6. Observations beyond the edit (not edited; ADV decides)

1. **Two more phrases with an undefined referent**, same class, not in this assignment: felbamate "on an availability curve assumed by this round (...; not measured)" and fenfluramine "run in this review from the deposited workbook". "This round" and "this review" mean the 2026-12-05 review pass; the dated notes carry it. Both are candidates for the next KIND B/A round (the replacement would be "assumed here" and "run here", or a name for the pass).
2. The "initial recruitment" string occurs only on the carisbamate card paragraph (README line 480) and in hypothesis row 116 (line 122); the three-variable matching list is also in the dated disposition note.
3. The pridopidine card's text is assembled from two README places (register row, line 804, and the paragraph with the links, line 306). A future edit of that card needs both lines; a check of "does the card still link its note" must be run on the built card.
4. After this round no card prints "Source-reviewed additions" in the Compound Analyses section. A further lead-in pattern was searched by the strings "this additions", "these additions" in the built section: none.

## 7. Validation rule (ADV-553)

- **Decision changed.** Whether the next deploy removes the orphan lead-in from the 11 cards. Answer from this window: it can; the diff of section 3 is the whole change, no card loses its route to its dated note, no number, link target or Decision text moved.
- **Minimum useful result.** The old / new / kind / characters table for each of the 11 cards, the rebuilt section hash against the named base hash, the 11-card-only change and the zero dosing hits: delivered.
- **GO action.** ADV reads section 3 as a diff; if it holds, deploy the landed commit. Separate one-line decisions: F1 (keep the fingolimod referent repair, or keep that card out), carisbamate "initial recruitment" (KIND A recommended, section 4).
- **NO-GO consequence.** If the diff reader finds a fault in one string, that string is reverted alone (the 11 edits are independent; F1 is the only one with two parts).
- **Inconclusive use.** The H2 prediction (lead-ins carrying unique content) did not hold on any card, so no deleted sentence needs to be restored; if ADV reads the "none changing the disposition" clause as a statement worth keeping, the dated notes still carry it.

## 8. Limits

Built-page text read, not the rendered browser view. No new literature, no PubMed or GEO query, no outside contact, no delegate. No classifier or safeguard refusal and no 403 or challenge page occurred. No private table, no individual-level detail. SCI_CODEX was not contacted, woken, edited or directed; the held ADV-407 worktree and the frozen RP-045 material were not read. Nothing here is medical advice.

## 9. Landing

LANDING_LINE
