# ADV-556 — Decision box on bare-verb comparison labels (rule a) and on slugs with several checkpoint lines (rule b) (result)

Window: SCI, one bounded increment, 2026-12-05, own worktree `sci-adv556`, branch `worktree-sci-adv556`. No delegate, no mandate bound, SCI_CODEX not contacted, the held ADV-407 worktree not read. **Main was merged before the final build** (development/main 8001abadd, ADV-555 included, merge commit 325cee9f6). No dose, regimen, concentration or exposure figure of any drug is written here or gained by any card. Cost: in the message to ADV (`session_model_census.py --json --dir` on this window's project folder).

## 1. Result in six lines

1. **Rule (b) is applied as ordered; rule (a) needed a scope the order does not state.** The literal rule ("a bare-verb label shows the lead's first sentence") reaches **seven** cards, not two: sultiame and sodium dichloroacetate (group comparison) and five deferred cards (ascorbic acid, glycine, carnosine, taurine, creatine; `LOG_bare_verb_labels.txt`). Glycine's first sentence is "All six human libraries passed input integrity checks." and taurine's is a recording result: printing them as the Decision would state a decision the register does not make. Rule (a) is therefore applied to the **comparison group only** (the tag of a deferred card already says "Follow-up deferred", which is why ADV-539 found the bare verb adds nothing there) and **only when the first sentence itself states a trial decision** (`DECISION_SENTENCE`: "no/not ... trial ... proposed/assigned/planned/recommended"). Exactly two cards qualify.
2. **Sultiame needed one more choice.** Its first sentence is already the first sentence of its found box, so the existing skip-when-restated rule would hide the new box and change nothing. The sentence **moves** from "What the analysis found" to "Decision" (no copy, no new text); the other two sentences stay in the found box. Sodium dichloroacetate has a comparison-table "Why it matters" box, so it gains the box and the sentence stays, as for every card, in the collapsed block.
3. **Clemastine (rule b):** the Decision box gets "Parked for trial prioritization." from the second checkpoint line; nothing else on the card changes. Building the card from the second line would change much more (section 3), so only the box is taken.
4. **Rebuild (after merging main 8001abadd):** 242 cards before and after, **3 changed: clemastine, sodium_dichloroacetate, sultiame**; none added or removed. **New section hash `a8cbe5ee471a64f22dc35601b2cbeb1b2c4d27d1dfe0e551c961ef2112eb04bf`** (base, the same build of 8001abadd: `59f1433bfaca714f183347990d8cc1b7e7058d277cffab87200f917faaefa361`). Tag, title, strand, role, link targets and details block are identical on all three; boxes added: Decision on each; the only other box changed is sultiame's found box (loses its first sentence).
5. **Tests:** two new regression tests fail on the old generator (`LOG_test_on_old_generator.txt`: 2 failures of 14) and pass on the new (`Ran 14 tests ... OK`).
6. **Checks:** 0 unreviewed dosing hits (5 reviewed non-dosing); 0 internal-text hits in the built section (the only grep match is "Mol Cell Biomed Sci 2021", a journal name that is in the base too); `repurposing_view.py check` current; structured-data integrity OK; the view test suite (241 tests) passes.

## 2. Predictions scored (`predictions_before_change.md`, fixed before the first build)

| # | Predicted | Found | Score |
|---|---|---|---|
| 1 | the literal rule (a) would change 7 cards and print findings as Decision; a scope on group and on a decision sentence is needed; with it exactly 2 change | scan: 7 bare-verb labels, 5 of them deferred, with first sentences that are findings (glycine, carnosine, taurine), empty (ascorbic acid) or a recommendation (creatine); with the scope, 2 cards change | hit |
| 2 | sultiame needs the sentence to move (skip-when-restated would otherwise hide the box); DCA gains the box and keeps the collapsed block | as predicted; sultiame's found box now begins "A low nominal sodium-current bath ..." | hit |
| 3 | clemastine: E1 (first line only) holds; the Decision box is the only change | E1 holds; only the Decision box changed | hit |
| 4 | building clemastine from the second line changes group/tag, text and collapsed block | tag changes from Targeted comparison to Follow-up deferred (group comparison to deferred), the found text is a different paragraph, and the link to the callosal propagation audit is lost (`LOG_clemastine_second_line.txt`) | hit |
| 5 | the section differs only on the three cards; no internal text; 0 unreviewed dosing hits | as stated in section 1 | hit |
| 6 | counterexample to the scoped rule: a comparison card with a bare verb and a finding as first sentence | none exists in the register; a test builds one and expects no box (passes) | not met (guarded by test) |
| 7 | counterexample to rule (b): the register says the first line supersedes | not found: the "parked for trial prioritization" line is the **older** (2026-11-23, dc7635dfb) and the line the card is built from the **newer** (2026-11-27, 30f6b33b7), but the newer line says "stays a preclinical comparator" and withdraws nothing; no roadmap, ledger or portfolio row names a clemastine decision | not met |

## 3. Facts the order did not have

- **Which line is newer is in git, not in the register.** ADV-554 §3.3 wrote "nothing in the register says which line is newer". `git log -S` dates the parked line 2026-11-23 and the first line 2026-11-27. Rule (b) as ordered ("first line that yields a phrase") therefore takes the **older** statement. It is safe here because the newer line does not retract it; if a future slug has an older "parked" line and a newer line that reopens the compound, rule (b) would show a stale Decision. Not guarded: only one slug of 233 has two lines, and the register has no field for a date.
- **Building clemastine from line 2** (not applied): group and tag change (Targeted comparison to Follow-up deferred), the "found" paragraph becomes the older neuronal-comparator text instead of the newer N1-latency text, and the link to the callosal propagation audit is lost because only the first line's links are shared (`LOG_clemastine_second_line.txt`).
- **Deferred bare-verb cards.** Glycine, carnosine, taurine, ascorbic acid and creatine keep no Decision box; their tag says "Follow-up deferred". If ADV wants a box there too, the first sentence is a finding on three of the five (ascorbic acid has none and creatine's is a recommendation), so it would need a different source (not a rule on the lead).

## 4. Regression tests (`test_repurposing_compound_analyses.py`)

- `test_a_bare_verb_label_in_the_comparison_group_shows_the_leads_decision_sentence_once`: a comparison card with a bare verb and a decision sentence gets the box and loses the sentence from the found box (counted once); a comparison card whose first sentence is a finding gets none; a deferred bare-verb card gets none.
- `test_the_first_checkpoint_line_of_a_slug_that_yields_a_decision_gives_the_box`: a slug with a first line with no decision and a later one that has it gets the box and keeps the first line's group and text; with two lines that both have one, the first wins.

## 5. Checks (logs in this folder)

- Section check, base vs new (final, after merge): `LOG_section_check_final_after_merge.txt`; card comparison, 3 of 3 cards with tag/title/strand/links/details identical and no internal text: `LOG_card_compare_final_after_merge.txt` (the first build before the merge, base e728ecdf2 with hash `58979064...5f48` to `e6919322...375d`, gave the same three cards: `LOG_section_check_before_merge.txt`).
- Dose scan (`ADV-476/dose_scan.py`, `reviewed_nondosing.txt`): `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42`.
- `test_repurposing_compound_analyses.py`: 14 tests OK. `scripts/test_structured_data_integrity.py`: 5 tests OK. `repurposing_view.py check`: current (full, it) and (shareable, en).
- `test_repurposing_view.py`: `Ran 241 tests in 928.284s` then `OK` (after the merge; `LOG_test_repurposing_view.txt`).

## 6. Pattern, not a recommendation

A display rule written for the cards ADV named reaches every card with the same register form; the scan of the form (seven bare verbs, not two) is what shows how far a rule written from two examples goes. For rule (b) the order assumed no way to tell which line is newer; the commit history answers it for the one slug, and says the generator takes the older line.

## 7. Validation rule

- **Decision named:** the display rule for bare-verb labels and for multi-line slugs, and the expected section hash.
- **Minimum useful result (met):** the three cards show the parked decision in the visible Decision box; 239 cards byte-identical; no internal text, no dose.
- **GO action:** land (`safe_push.py` once); the Pages deploy should carry section hash `a8cbe5ee...04bf` (if another build-affecting change lands first, merge and rebuild). Then ADV chooses whether the scope of rule (a) (comparison group, decision-stating first sentence) is accepted, and whether the sultiame sentence should move (applied) or be repeated in both boxes (alternative, needs an exemption from skip-when-restated).
- **NO-GO consequence:** sultiame (decision unlabelled), sodium dichloroacetate (decision only in the collapsed block) and clemastine (no decision visible) keep cards with no visible "parked" statement.
- **Inconclusive use:** the clemastine Decision comes from a line older than the card's own text; it is not evidence that the newer callosal-propagation work leaves the trial decision unchanged beyond what the register line says ("stays a preclinical comparator").
