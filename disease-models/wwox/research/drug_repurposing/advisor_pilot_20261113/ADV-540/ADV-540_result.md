# ADV-540 result (SCI window, 2026-12-05; own worktree `worktree-sci-adv540`; no delegate, no outside contact, no mandate bound)

Predictions were fixed first: [`PREDICTIONS_before_change.md`](PREDICTIONS_before_change.md). Baseline = landed main 6b0829225; my rebuild of its Pages section reproduces the live hash exactly (`ccadac40…dbdc6`, 242 cards), so the comparison base is the deployed page.

## Headline
1. **No definition of "parked" / "Follow-up deferred" exists in the repository** (content grep, below). No glossary sentence is written into the page; a proposal with its pre-computed section hash is below for ADV to decide.
2. **No card repeats the Decision box word for word** (0 of 63 in the generator's own cards). ADV's premise ("ambroxol repeats the first sentence verbatim") is a restatement, not a copy: box "Parked for pediatric WWOX trial priority." versus first sentence "No pediatric WWOX trial priority is assigned now." A verbatim-only rule would be a no-op, so the rule landed also skips the register's bare restatement `No … priority … assigned now.` Three cards change: **ambroxol, caffeine_citrate, stiripentol**. Fenfluramine (box "Parked for WWOX disease-modification trial priority."; first sentence "Parked: not advanced as a priority for a WWOX disease-modification pediatric trial (this concerns disease modification, not seizure control); follow-up is not scheduled.") is the same kind of repeat but its sentence carries words of its own, so it keeps the box. ADV may widen or narrow the rule.
3. **Magnesium: one more consumer than the assignment named.** Besides `decision_lines.tsv` line 34, the IT6 card `P11_magnesium_nmdar_gate` (four copies + `build_packet.py`) says "No magnesium manipulation, magnesium measurement or NMDAR current exists for any WWOX system" (field `functional_evidence_available`); the "magnesium measurement" clause is false for mouse serum. Dated pointers added; no history edited.

## Item 1a, the definition search
Two explanations: (1) the repository never defines the word, the tag comes from a regex rule; (2) a definition exists unprinted. Prediction (1): confirmed. Counterexample that would have rejected it (a sentence "parked means …"): not found.
Not found after: grep of `parked|deferred|park` with "means / defined as / denotes / is when / =" in `drug_repurposing/*.md`, `continuous_compounds/*.md`, `cycle_20261123/`, `framework/protocols`, `framework/instruction`, `framework/master`, `governance`, 2026-12-05, this worktree at 6b0829225; plus the register's "Current checkpoint" preamble and the roadmap bullets. What exists:
- The generator rule: `PARKED_OR_DEFERRED = \b(park(ed|ing)?|defer(red|ring)?)\b` over the bold lead plus the first sentence puts a card in the group labelled "Follow-up deferred" (`repurposing_compound_analyses.py`, `programme_cards`). It is a classification rule, not a meaning.
- Usage: of 237 register checkpoint lines, 106 carry park/defer in their first 200 characters; 20 of those state "no pediatric … priority … assigned" (88 of the other 131 lines, the "Retain …" ones, state it too). So the clause "no pediatric WWOX trial priority is assigned now" is how the register says it in plain words, but it is not tied to the word "parked".
- One repository sentence about deferral: roadmap_current.md ("Turn compound decisions back into research"): "A deferred intervention can still be an informative probe."
**Proposal for ADV (not written into the page):** in the existing method paragraph at the head of "All compound analyses" (the smallest rendering the generator allows, one sentence, printed once): *"In the deferred group, "parked" means the register assigns the compound no pediatric WWOX trial priority now; a deferred intervention can still be an informative probe."* Each half is a repository statement (usage count above; roadmap sentence). Its use of "means" is ADV's choice, since the repository does not define the word. Section hash if ADV says GO on top of this landing: **`e5637cb14960b9074ee777e0efc27e0a223af7d13aae879118d3feecdf36fbce`** (test build of mine, not landed). Not asserted: that parked means "not effective" or "set aside for later"; the register supports neither reading.

## Item 1b, the duplicate rule
Generator: `decision_is_repeated(decision, found)` in `framework/scripts/repurposing_compound_analyses.py`; `render_card` prints no Decision box when it is true. The card data keeps `decision`; only the printed box is skipped, and the sentence stays visible in "What the analysis found".
Test: `test_the_decision_box_is_not_printed_when_the_first_sentence_under_it_already_says_it` (word-for-word repeat, bare restatement, fenfluramine-type kept, unrelated kept, empty kept, end to end render).
Rebuild from landed main (Pages publication, `repurposing_shareable_package.py --pages-out`): 242 cards before and after; added 0, removed 0; **changed 3** (ambroxol, caffeine_citrate, stiripentol), each with tag, title, strand, links and every other box identical; the new section equals the baseline section minus those three `Decision` boxes byte for byte (checked by string replacement). **New section hash `0bd121f54fb18d969a827bfc9c0ea60e830e16ca88be4be197ff9c5d04cab8f1`** (base `ccadac4061db…dbdc6`). Only `index.html` and `manifest.json` differ in the 42 published files.
Dose scan: the new page adds no text, only removes three boxes, so the unreviewed dose-hit count stays at the baseline's 0.

## Item 2, magnesium consumers
Content grep, 2026-12-05, `drug_repurposing/` excluding `view/` (derived): phrases `omit magnesium`, `magnesium row`, `no magnesium`, `lack… magnesium`, `without magnesium`, `magnesium measurement`, plus the whole repository for `WWOX serum panels|omit magnesium|magnesium measurement`.
Held-source check by me (not carried from ADV): `files/deepening_downloads/magnesium_chloride_loop_20261124/wwox_chemistry_supplement.pdf` (sha256 prefix d105b7bb2c1b0b4b), pdftotext, p. 2 **Table 3 "KO / HET / WT", rows "Mg mmol/L"**: a magnesium row exists, lower in KO than in HET and WT, in **one pooled mouse serum sample per genotype at 3 weeks** ("a representative analysis"; sodium and potassium shifts of the same KO sample are very large). Replicate unit: pooled sample, n = 1 per genotype; species: mouse; so it does not establish a deficiency. Ludes-Meyers 2009 (PMID 19936220): its receipt FTR-20261124-19936220-86 "No magnesium row" concerns that paper and stays true.

| File | Content | Action |
|---|---|---|
| `brainstorm_20261116/adv213_unmapped_phenotypes_sci_20261124/decision_lines.tsv` line 34 | "WWOX serum panels omit magnesium" (snapshot of a register paragraph) | TSV untouched (59 rows, all 5 columns). Dated note beside it: `CORRECTION_POINTER_decision_lines_ADV540_20261205.md`; names `FTR-20261124-18487609-86` as history, never rewritten |
| `cards/P11_magnesium_nmdar_gate.{card,packet}.json`, `supplement_diet_it6_p11_20261029/card/…` and `build_packet.py` | "No … magnesium measurement … exists for any WWOX system" | Not edited; dated pointer appended to `cards/README.md` and `supplement_diet_it6_p11_20261029/README.md`. The pointer covers only the serum magnesium row; the clauses on magnesium manipulation and NMDAR current were not re-examined |
| `continuous_compounds/magnesium_chloride/csf.md` line 34 | "no … magnesium row" | Already has ADV's dated correction line 43; nothing to add |
| `research_portfolio.tsv` (RP-046, RP-040), ADV-538, ADV-539 folders, `ADV-540.md`, FTR-…-18487609-86 receipt | quote the false claim as history or as the correction | History; untouched |
| `continuous_compounds/README.md` line 630 | "Ludes-Meyers … has no magnesium row" | True statement; unchanged |
| `lamotrigine` receipt, ketamine pilot, MgSO4 trial "without magnesium" (comparator), memantine oocyte "without magnesium" | different meaning (bath or comparator without Mg) | Not stale, unchanged |

## Tests (final line of each)
- `test_repurposing_compound_analyses.py`: `Ran 8 tests … OK`
- `repurposing_view.py check`: `view is current (shareable, en)`
- `cards/check_cards.py`: `30 packets checked, 0 problem(s)`
- `test_repurposing_view.py` (complete, 955 s): `Ran 241 tests in 954.952s` then `OK`

## Validation rule
Decision named: whether a glossary sentence is printed, and the deployed section hash. Minimum useful result: the definition search result (none) and the deploy-ready 3-card change. GO action: land this branch (hash `0bd121f5…8f1`); if ADV wants the sentence, a follow-up one-line change gives `e5637cb1…bce`. NO-GO consequence: the three cards keep one redundant box and the word "parked" keeps its two readings. Inconclusive use: none; the search corpus and date are stated above.
