# ADV-554 — lamotrigine wording (item A) and the Decision box on parked Targeted-comparison cards (item B) (result)

Window: SCI, one bounded increment, 2026-12-05, own worktree `sci-adv554`, branch `worktree-sci-adv554`, main merged at e06935ccf (the assignment commit). No delegate, no mandate bound, SCI_CODEX not contacted. No dose, regimen, concentration or exposure figure of any drug is written here or kept on any card by this change. ADV-553 landed while this window worked (d2e31fd01); **main was merged before the final build** (merge commit 25fca2bb9), and the final section check below is against a build of d2e31fd01 itself. The first build (against e06935ccf, sections 2 to 4) gave the same six changed cards; its hashes are kept in `LOG_section_check.txt`.

Cost: see the message to ADV (measured with `session_model_census.py --json --dir` on this window's project folder; no delegate).

## 1. Result in five lines

1. **Generator (item B):** the Decision box is now printed for every card whose register label states a parked or deferred decision, not only for "Follow-up deferred" cards (`DECISION_GROUPS = ("deferred", "comparison")` in `framework/scripts/repurposing_compound_analyses.py`; `decision_phrase()`, tag stripping and the skip-when-restated rule unchanged). **Five Targeted-comparison cards gain a box: acetylcysteine, cenobamate, dantrolene, ivabradine and bexicaserin.** Four of the seven cards ADV named are among them; **sultiame, sodium dichloroacetate and clemastine do not (section 3.3)**.
2. **Lamotrigine (item A):** S1 rewritten at abstract depth (KIND A), S2 deleted (KIND B). The found paragraph is 161 characters before and 154 after (not longer). The card no longer prints a concentration of the drug.
3. **Rebuild (after merging main d2e31fd01, ADV-553 included):** 242 cards before and after, 6 changed (the five above plus lamotrigine); **new section hash `58979064dc849893d870a798cde155784d4d7861c5a0ab417aa4ad78ffd35f48`** (base `f2b7aac8f3be055faa116b049f3ac4b086c27285d06ed6019b732f2935f750c4`, build of d2e31fd01). Tag, title, strand, role, link targets and the details block are identical on all six; no card gains internal text; 0 unreviewed dosing hits.
4. **Tests:** a new regression test fails on the old generator (section 2.3); the two compound-analyses tests I touched pass; see section 6 for the final lines.
5. **Open for ADV (section 3.3):** the "same decision_phrase() rule" does not reach three of the seven cards; why, and the two small options.

## 2. Predictions scored (`predictions_before_change.md`, fixed before the first build)

| # | Predicted | Found | Score |
|---|---|---|---|
| 1 | exactly the 7 named cards change, plus 0 to 5 more; 7 to 12 changed cards | 4 of the 7 change, plus bexicaserin; with lamotrigine 6 changed | **refuted** (3 of the 7 are not reachable by the stated rule) |
| 2 | no card gains internal text | none (`LOG_card_compare.txt`: internal-text scan on every changed card) | hit |
| 3 | a comparison card whose label is not parked gets no box | the new build has 146 Targeted-comparison cards and exactly 5 carry a Decision box (all five are parked-and-retained cards); the other 141 keep none, and the section check changed only the six cards | hit |
| 4 | the new test fails on the old generator | with `DECISION_GROUPS` set back to `("deferred",)` the new test and the updated assertion fail (2 failures) | hit |
| 5 | lamotrigine card shorter | 161 to 154 characters in the found paragraph | hit |
| 6 | counterexample: a retained card whose label says "deferred" about something other than the trial decision would receive a false box | none found: the six cards that gain or would gain a box (`LOG_decision_candidates.txt`) all say "parked for ... trial prioritization/priority" | not met |

## 3. Item B — the Decision box

### 3.1 Rule and change

Before: `decision = decision_phrase(label) if group == "deferred" else ""`. A card is in the "comparison" group when its register line also states it is retained (`RETAINED_COMPARISON`), even if the same line parks it, so the parked decision was computed for none of them. After: `decision_phrase(label) if group in DECISION_GROUPS` with `DECISION_GROUPS = ("deferred", "comparison")`. `decision_phrase()` returns "" unless the label has a parked or deferred verb followed by at least one more word, so a retained card whose label is not parked still gets no box (no new claim). The skip when the first sentence restates the decision (`decision_is_repeated`) applies as before.

### 3.2 Cards that change by construction (old / new first block)

The first block is the Decision box plus the first sentence under it. Everything else on each card is byte-identical (`LOG_card_compare.txt`).

| Card | Old first block | New first block |
|---|---|---|
| acetylcysteine | (no Decision) "Across three untreated WWOX bulk datasets, SLC1A1, SLC7A11 and SLC1A2 all declined; ..." | **Decision: "Parked for trial prioritization, retained as a mechanistic probe."** then the same sentence |
| cenobamate | (no Decision) "Retained for symptomatic circuit comparison. ..." | **Decision: "Parked for pediatric WWOX trial priority."** then the same sentence |
| dantrolene | (no Decision) "Retained as a calcium probe. ..." | **Decision: "Parked for pediatric WWOX trial priority."** then the same sentence |
| ivabradine | (no Decision) "The active metabolite had weaker HCN1 potency and lower barrier-model permeability than parent. ..." | **Decision: "Parked for systemic WWOX trial priority."** then the same sentence |
| bexicaserin | (no Decision) "Keep as an exposure-conditional 5-HT2C comparator; no pediatric WWOX trial priority is assigned now. ..." | **Decision: "Parked for pediatric WWOX trial prioritization."** then the same sentence. The first sentence already says "no pediatric WWOX trial priority is assigned now", but it is a longer sentence with words of its own ("Keep as an exposure-conditional 5-HT2C comparator;"), so `decision_is_repeated` keeps the box, as it does for fenfluramine (ADV-540). A mild repetition; ADV may want the restated-clause rule widened, I did not |
| lamotrigine | Decision unchanged; found box "At 3 µM the juvenile cortical field response ..." | item A, section 4 |

Not changed although they carry a parked label and are Targeted comparison: N-acetylneuraminic acid (the first sentence restates the decision, so the box is skipped by the existing rule).

Every Decision phrase is the register label's own words (public_text(): tags and internal parentheses stripped); no new claim is introduced, no card gains internal text (`LOG_card_compare.txt`, internal-text scan on each new card and each new Decision: false).

### 3.3 Why three of the seven named cards are not reached, and what would reach them (ADV decision)

`scan_decision_candidates.py` (`LOG_decision_candidates.txt`) applies `decision_phrase(label)` to every programme card outside the deferred group; `scan_multiline_slugs.py` (`LOG_multiline_slugs.txt`) checks the one structural case. Findings:

| Card | Why the same rule gives no box | What the reader sees now |
|---|---|---|
| sultiame | the register label is the bare verb ("Sultiame parked."); ADV-539 decided a bare verb "adds nothing to the tag and gives no phrase" | the found box begins "No unselected pediatric WWOX trial is proposed now, and it is retained as a mechanistic comparator.": the decision **is visible, in other words** (it had no disposition word, which is why ADV-552's word list counted it silent) |
| sodium dichloroacetate | the same bare verb | the same sentence is **only in the collapsed "Evidence and scientific detail"** because the card's own comparison-table row supplies the visible "Why it matters" box |
| clemastine | the card is built from the **first** checkpoint line of its slug ("Completed targeted follow-up: clemastine."), which states no decision; the line that says "Clemastine parked for trial prioritization." is a second line for the same slug. Clemastine is the only one of 233 slugs with a checkpoint line that has more than one | no decision visible; the register has two statements and the generator reads the first |

Two small options, **neither implemented** (the order says the same rule; each needs an ADV choice): (a) when the label is a bare verb, show the lead's own first sentence as the Decision (fixes sultiame, DCA; no new text, but "Parked." plus a sentence is a second display rule); (b) for a slug with several checkpoint lines, take the decision phrase from the first line that has one (fixes clemastine; it assumes the second line is not older than the first, and nothing in the register says which line is newer). Without either, these three keep a card without a "parked" word; sultiame's decision is readable in its first sentence, DCA's in the collapsed block, clemastine's nowhere on the card.

### 3.4 Regression test

`test_repurposing_compound_analyses.py`: new `test_a_targeted_comparison_card_shows_a_parked_decision_and_never_invents_one` (a parked-and-retained card gets the box with the register's own words; a retained card whose label is not parked gets none; a card whose first sentence restates the decision keeps the data but prints no box) and one assertion in `test_a_deferred_card_shows_the_decision_its_register_lead_states` updated from the old behaviour (the "kept" card used to assert an empty decision and two boxes; it now asserts the decision and three boxes). Run on the old rule (`DECISION_GROUPS = ("deferred",)`): 2 failures. Run on the new rule: `Ran 12 tests ... OK` (`LOG_test_compound_analyses.txt`).

## 4. Item A — lamotrigine

Card text before and after (the Decision box and the forward box are unchanged). Source: Huang et al. 2006 (PMID 16498613, abstract from PubMed through the MCP reader; no body opened).

| | Sentence | Kind | Source locator | Characters |
|---|---|---|---|---:|
| S1 old | "At 3 µM the juvenile cortical field response falls with the number of detectable sites." | | the dossier's reading of Fig. 3A/B (`circuit.md`, `cortical_field.tsv`); body not opened by this window | 87 |
| S2 old | "Direct evidence on recruited inhibition is at 25 µM in adult hippocampus." | | the dossier's reading of Pothmann Fig. 9B; not opened by this window | 73 (together with the joining space: 161) |
| **S1 new** | "In rat prefrontal-cortex slices, lamotrigine inhibited field-potential amplitude and propagation concentration-dependently (PMID 16498613, abstract only)." | **KIND A** | PMID 16498613, abstract: "inhibited the amplitude and propagation of fEPSP and PrV in a concentration dependent manner" (the tested range printed in the abstract is not copied here) | 154 |
| **S2 new** | deleted | **KIND B** | see below | 0 |

Found paragraph: **161 characters before, 154 after** (does not lengthen). Card visible text otherwise unchanged.

- **Why S1 changed:** "falls with the number of detectable sites" read as an explanation, whereas the dossier says "an anatomical spread effect, a synaptic effect and a change in signal detectability remain unresolved". The new sentence says what the abstract says, with the species, preparation and the identifier in the sentence. "field-potential" covers both of the abstract's measures (field excitatory postsynaptic potentials and presynaptic fibre volleys). The Fig. 3A/B counts (summed amplitude down 16.5%, responsive sites 34 to 28.5, n = 8) are the dossier's reading and are **left out**. "juvenile" is dropped: the abstract does not give the age (the dossier's table says 2–3 weeks from the Methods; not checked by this window).
- **Why S2 is deleted (KIND B):** Pothmann Fig. 9B could not be opened by a route that is not a refusal or a challenge. Routes: the publisher page for PMID 25031410 is not allowed as XML (ADV-552); the PubMed MCP full-text reader for PMC6608323 today returned "PMC sent no full text ... Some publishers do not let PMC give out their full text as XML" with an empty body (a result: no body); the PMC article pages returned a reCAPTCHA challenge for ADV-548 and were not tried again; the academia.edu copy was refused by the classifier in ADV-552 and is not retried. The abstract of Pothmann names carbamazepine and "additional commonly used Na+ channel-acting anticonvulsants", not lamotrigine. **Dated note (2026-12-05):** the sentence that left the card said where direct evidence on recruited inhibition sits (adult rat hippocampal slices, lamotrigine, Fig. 9B) and not what it shows; the dossier's reading is held in `continuous_compounds/lamotrigine/circuit.md` (table row "Hippocampal CA1, adult rat": feedback inhibitory peak currents no significant change, n = 7 in the panel and n = 6 in the text, no equivalence bound; unverified by this window at body level), so nothing is lost from the repository.
- **The two concentration figures:** the assignment says to leave them (operator decision open) and also says no concentration is added or kept. S2 goes under KIND B with its figure; S1's figure (3 µM) is a Fig. 3 reading that the abstract does not support as "the lowest tested" without the body, so the KIND A sentence does not carry it. The card therefore prints **0** concentration figures of a drug (was 2); the page-wide count of figure-bearing cards (42 in ADV-552, not re-counted here) should fall by one. I took the stricter of the two instructions; if ADV wants the 3 µM back it is a dossier reading, not a source fact.
- **No generator work was needed for item A.** The register line (`continuous_compounds/README.md`, the lamotrigine checkpoint line) is the card's text; the other fields (bold lead, links) are unchanged.

## 5. Rebuild

`repurposing_shareable_package.py --pages-out` on the landed main d2e31fd01 (extracted with `git archive`, built outside the repository) and on this branch after merging that main (`LOG_section_check_final_after_merge.txt`):

```
base 242 f2b7aac8f3be055faa116b049f3ac4b086c27285d06ed6019b732f2935f750c4 484863
new  242 58979064dc849893d870a798cde155784d4d7861c5a0ab417aa4ad78ffd35f48 485273
added []   removed []
changed ['acetylcysteine', 'bexicaserin', 'cenobamate', 'dantrolene', 'ivabradine', 'lamotrigine']
```

First build, before ADV-553 landed (base on e06935ccf, `32b8b580...4d73`, new `e2dfed4d...6d46`), same six cards. By item: B only: acetylcysteine, bexicaserin, cenobamate, dantrolene, ivabradine; A only: lamotrigine. Tag, strand, role, title, link targets and the details block are identical on all six and the other 236 cards are byte-identical (`LOG_card_compare_final_after_merge.txt`, 6 of 6 lines true). Dose scan (`ADV-476/dose_scan.py` with `reviewed_nondosing.txt`, final build, `LOG_dose_scan_final_after_merge.txt`): `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42`. **Deploy hash to expect after landing: `58979064...5f48`** (if another build-affecting change lands first, merge and rebuild).

## 6. Checks

- `test_repurposing_compound_analyses.py`: `Ran 12 tests ... OK`
- `test_repurposing_view.py`: `Ran 241 tests in 1014.710s` then `OK` (complete run before merging ADV-553, `LOG_test_repurposing_view.txt`; ADV-553 edits register text only; not re-run after the merge, the quick suites and the view check were)
- `repurposing_view.py check`: `view is current (full, it)` and `view is current (shareable, en)` (`LOG_view_check.txt`).
- Structured-data integrity (`scripts/test_structured_data_integrity.py`), read before committing: `Ran 5 tests ... OK`, final run read in `LOG_structured_data_integrity.txt`. (A first run during the view test failed one case because my own empty log file existed at that moment: `no public file is empty`; it passes with the log filled, final run below.)

## 7. Pattern, not a recommendation

Both items come from the same property of the generator: the display of a decision depends on which of several conditions a register line satisfies (group by retained/parked wording, bare verb, first line of a slug), not on whether the register states a decision. ADV-552's silent-card count (7) came from a word list on the page text; the generator reaches 4 of them and 1 more. Reaching the other 3 needs one of the two options in section 3.3; I did not pick one.

## 8. Validation rule

- **Decision named:** the display rule for the Decision box on Targeted-comparison cards, and the expected section hash.
- **Minimum useful result (met):** 5 cards show a decision the register already states; lamotrigine says what its source says; nothing else on 236 cards changes.
- **GO action:** land (`safe_push.py` once); then ADV chooses option (a), (b), both or neither of section 3.3, and whether the bexicaserin repetition is acceptable.
- **NO-GO consequence:** sultiame, DCA, clemastine (and, if this is not landed, the other five) keep cards with no visible "parked" decision.
- **Inconclusive use:** the lamotrigine KIND A sentence is abstract depth only; Huang Fig. 3A/B and Pothmann Fig. 9B stay unopened, so no claim about these cards may rest on them.
