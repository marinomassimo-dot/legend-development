# ADV-704 — BATCH_20261219_002 (record)

Orchestrator, 2026-12-19. Starter: this assignment, recorded MANUAL (LEGEND_CORE 17, sentence added this morning). All three candidates PROPAGATED. The four parked candidates and the two MAJOR Part 2s were not touched; with this batch the open-candidate backlog is 4 (below the threshold of 5).

## What was applied
| Candidate | Applied | Held or varied |
|---|---|---|
| LACTATE-PYRUVATE-SPLIT | the `U14` caveat now splits the three claims (the paper reports fly lactate; the held assignment table lists L-lactate as an identified row with no per-sample values for the experimental samples and no pyruvate row; the supplementary tables carry only significant metabolites); `E04` packet and card reworded; qualifier on `PAPER 567`, `LIT-0838` and the `PMID42909904.json` gap note | **variant**: the candidate (and my message to ADV) named `units.tsv` as the plain-text source; it is an output. The input is `unit_caveats.tsv` (read at line 179 of `ranking_it8.py`); my first edit of `units.tsv` was overwritten by the rebuild, so the edit was redone in the input and `units.tsv`, `ranking.json` and the views follow. Corrected in the candidate's disposition |
| JOHANNSEN-FIGURES-VERIFIED | dated verification note after the old clause in `PMID33916893.json` (clause kept as history), relationship qualifier in `entries[15]`, one dated sentence on `CLAIM 019` | none |
| ADV-ROWCITES | the cell of `f237l_placement_it55_20261207/RESULT.md` names Oliver 2023 (PMID 36779245) and carries the as-of date (received 24 August 2022, published 11 March 2023); "not stated" clause and original phrase unchanged | none; ADV's as-of amendment applied |

On ROWCITES, ADV's amendment asked whether "the oldest living patient on record in the held source" inherits the as-of confusion. The cell's column already reads "Age at report" and the source's own words are "the oldest living patient", so the phrase is the source's, as of its report; it is still a present-tense phrase beside a current-looking row, so the date is carried with it. No other cell of the table was touched.

## Verification
* **Second reader (the Orchestrator, own scripts on the held files):** table facts, both Johannsen verifications, the Oliver sentence and dates.
* **One blind verifier** (legend-delegate, sonnet, effort high) on a **self-contained packet** of copies in a job folder with a written rule to open nothing outside it. **No forbidden-file lapse**: it reports no read outside the packet; its one departure is writing the PDF's converted text to `/tmp` (a write, not a read). Nothing is partly independent this time.
* **Re-derived blind and equal to the second reader and to the candidates:** table 14 rows, 81 columns, 12 distinct metabolites, `reliability` MSI:1 only, no pyruvate row, no `C3H4O3`, 0 non-empty cells in the 40 experimental columns and in the 3 abundance columns, 252 (18 per row) in the 18 blank and pooled-QC columns; the Johannsen statements as in the candidate, cousin relationship, zero "sister", received 31 March 2018; Oliver: the sentence, received 24 August 2022, accepted 9 February 2023, published online 11 March 2023 (the history also shows a revised date of 8 February 2023, not used).
* **Not blind, stated:** the choice of wording of every record edit; whether the ROWCITES phrase "inherits the confusion" is my judgement.

## Gates and checks
Drift FRESH before; snapshot `backup/20261219_1400`; LINT WARN before and after (pre-existing warnings only); `growth_anchors.py check` PASS. Suites: structured data, documented commands, section references, release surface, deep-dive manifests (208, 5 skipped), cards-early, ranking (74), repurposing view, all rc 0. Regeneration order: card bridge, join (1 card changed), coverage, ranking (order digest unchanged), views in five languages for both sources, package.
