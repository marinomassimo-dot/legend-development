# ADV-527 result · reviewed tiagabine, lacosamide and rufinamide round claims integrated into the three cards

Date 2026-12-05. Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv527`. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in any file of this increment. No delegate; no outside contact beyond public reads with a generic client string (Europe PMC open XML, the PMC page, the journal's open PDF, the PubMed tool); SCI_CODEX not contacted, woken or edited; the held ADV-407 worktree and the private ADV-525 table were not copied (the table was read in place for the claim list only).

| Header | |
|---|---|
| Outcome | checked: 13 enterable rows by content against the repo (0 present) and each entered sentence re-read against its primary source (open full text, or abstract where stated); confirmed: every row ADV-525 classed REPRODUCES reproduces; changed: one dated note per compound, three checkpoint cells of `continuous_compounds/README.md`; recomputed: the West frequency-duration product and range, the Zavalin GAT-1-sensitive subtraction |
| Build | `repurposing_shareable_package.py --pages-out` on the landed `main` **3232a91b3** (built from a `git archive` copy) and on the merged tip of this branch; 42 files each, exit 0 |
| Live | **Nothing is live.** The deploy by the Actions-authorized role is next. |

**Cost** (`session_model_census.py --json --dir` on this window's project folder, before this file was written): 80 turns, model claude-sonnet-5-5 throughout (no change mid-run), effort high, birth context 32,454, peak context 208,386, cache creation 197,680, cache read 9,877,983, output 51,505. No delegate.

## Duplicate check by content (2026-12-05; corpus tracked `disease-models/`, `framework/`, `analysis/`, `governance/` at 3b51e11a4)

Per claim, by PMID, DOI, PMC id, first author with subject words and printed values (strings in each note, section 1): **0 of 13 rows stated anywhere.** Hits that are not stated claims: two registry lines of other papers by authors with the same surnames (Song/Zavalin; Brown/Lindquist), an unrelated Abbas 2025 record (PMID 39871710, a different DOI), the Gravel PMID as a pointer in the research portfolio and in assignment text, and West (PMID 30328622) held for the slice-burst non-NMDA analysis and ADV-119 with none of the lacosamide rows stated. **Already held, not re-entered:** the Wolff radioligand source (PMID 22672303 = PMC6493415), which is the card's own contradictory-binding paragraph. No stop was needed.

## Predictions (file `ADV-527/PREDICTIONS_before_edit.md`, fixed before the grep and before any edit)

| Prediction | Outcome |
|---|---|
| P1 0 of 13 rows already stated | **Confirmed** |
| P2 0 to 1 rows not re-verifiable | **Confirmed (0)**; better than predicted: the Shakeel journal PDF is open, so the lacosamide-alone count could be read |
| P3 each card addition about 1,500 characters or less, unclipped | **Confirmed**: 1,260 (tiagabine), 1,343 (lacosamide), 1,300 (rufinamide) added; each card prints whole to its last added word and carries the link to its dated note |
| P4 242 cards, exactly three change | **Confirmed**: added none, removed none, changed `lacosamide`, `rufinamide`, `tiagabine` |
| P5 first draft carries a flagged word or digit-unit | **Refuted for the card text** (0 hits in added card text on the first check); the one slip was a word ("micromolar") in the first note draft, caught and replaced before the build |
| P6 frozen files byte-identical | **Confirmed**: the diff against `main` touches only `continuous_compounds/README.md` (three lines) plus new files |
| P7 at most one wording correction beyond ADV-525 | **Refuted**: five (below) |
| P8 new hash differs; only three cards differ | **Confirmed** |

## What entered (all as limited facts; depth and limit written beside each in the notes)

| Compound | Entered | Open or not entered |
|---|---|---|
| tiagabine | T6 primate GAT-1 occupancy (no number), **N1: the PET sentence stays true; added sentence on the human GABA-A tracer v the primate GAT-1 tracers**, T1, T2 (uptake rows, preprint), T3 (microdialysate, tonic current), T4 (evoked-current decay, drug-induced lengthening smaller), T5 (partial-loss mouse ECoG, NO-711 raises discharge load) | preprint replicate counts; the occupancy and plasma values (deliberately not written); homozygote interevent unit |
| lacosamide | L1, L2 (post-kainate crossover and schedule), L3 (slice frequency-duration product), L4 (lithium-pilocarpine, now with the lacosamide-alone count), L5 (AGTPBP1 knockout cells) | the untreated-control count and test in Shakeel (figure only); the AGTPBP1 supplement panels; slice-in-animal nesting (West) |
| rufinamide | R4 (resistant kindling negative), R-A and R5 at abstract depth only | **the three Lin figure panels stay out** (closed access; publisher route returned an HTTP 403 browser-challenge page, no PMC record; route stopped, no PDF requested from anyone); Abbas body text |

## Corrections and additions found by the source re-read (none changes a verdict)

1. **NO-711 is not tiagabine.** The Lindquist drug is another GAT-1 blocker; the card says "a tool compound and not tiagabine" so it cannot be read as a tiagabine result.
2. **Zavalin is a bioRxiv preprint**; labelled as such on the card; counts not in the text.
3. **West Table 1 column order is duration, frequency, amplitude**; the private table's "rate" is the frequency column; 74.0 / 122.6 / 103.1 confirmed at the lowest of four levels (seven slices).
4. **Shakeel**: ADV-525 had the lacosamide-alone magnitude as not checkable (HTML cut at markup). The journal's open PDF gives 2.14 ± 0.26 seizures per day for the lacosamide-alone group with many animals reaching stage 4 or 5, against 1.14 (with pregabalin) and 1.85 (with piracetam); the control count and the test are figure-only and are not entered.
5. **AGTPBP1 paper**: the text says "LCM" throughout (not "R-lacosamide"); the cell line is IMR-32 neuroblastoma; the knockout has **longer** neurites and the drug shortens them (a sign opposite to repair of a deficit), basal survival and ROS improve, survival under the glutamate challenge does not; the authors call the CRMP2 effect inconclusive. Also: Thomson Table 2 reports the highest level tested of each prototype drug (stated ordinally).

## Measured

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: landed `main` **3232a91b3** (includes ADV-526's four cards) | 242 | `613b355ae0bed5d47aed10ddeadaa409cc77c3750e2599ff7b114f0bef084ecd` | 467,918 |
| New: that main merged with this branch | 242 | `1ad64ee7360c1c5ab62ebd6e1c7a4d248a6eeab3fdcb4322f55a77b60ceac235` | 472,399 |

Added: none. Removed: none. Changed: `tiagabine` (card text 594 to 1,854 characters, added 1,260, removed 0), `lacosamide` (597 to 1,940, added 1,343, removed 0), `rufinamide` (542 to 1,842, added 1,300, removed 0). Logs: `ADV-527/LOG_section_check_final_main_3232a91b3_vs_merged.txt`, `LOG_no_dosing_check_final.txt` (added card text and the three notes: no pattern word in the added card text, no digit-unit hit; PASS), `LOG_dose_scan_final_build.txt` (ADV-476 `dose_scan.py`: 5 unreviewed hits, all outside the three cards, the same five as the base build). An earlier pair of builds on `main` 3b51e11a4 (base `033bcb86…3f94`, new `dd0135ab…9fb1`) gave the same three changed cards. If a later landing changes the section, recompute with `ADV-527/section_check.py` and compare card by card. Local checks before landing: `repurposing_view.py check` exit 0, `test_repurposing_compound_analyses.py` OK; lint and release gate are reported in the landing line.

## Limits

- The checkpoint cell is the only input of each of the three cards (no comparison row exists for them), so each card prints the whole addition; the dated note carries the table. The card carries a second link to the note.
- Full-text depths are those stated per row; this window re-read open texts and made no read receipt.
- "What the facts do not change" is written in each note; the verdict, comparison and next step of each card are ADV's decision and are untouched.

## Validation rule (research decision)

- **Decision named:** whether the tiagabine, lacosamide and rufinamide cards carry the independently reviewed round claims with their limits before the next deploy; which section hash to expect.
- **Minimum useful result:** 13 reviewed rows entered at their reviewed depth, the Lin figure panels and the other not-checkable parts listed as open with the missing access, the PET sentence kept with one added sentence, only the three cards changed, no dosing or concentration figure added, a new hash. **Met locally.**
- **GO action:** deploy `main` after this lands; compare the live section hash with `1ad64ee7…c235` (valid only if `main` is exactly the commit named in the landing line) and open `#analysis-tiagabine`, `#analysis-lacosamide`, `#analysis-rufinamide`. Then ADV may decide the three "would change" items listed in each note's section 3.
- **NO-GO consequence:** a live hash equal to the base `613b355a…` after a deploy of the landed `main` is a publishing failure, not a content failure; a different hash from other landed lines does not invalidate this integration.
- **Inconclusive use:** compare the three articles only. Abstract-depth rows (Lin, Abbas) state what an abstract says, not a verified result; "no row failed" is not "all claims safe".

## Files

`advisor_pilot_20261113/ADV-527_result.md`, `ADV-527/PREDICTIONS_before_edit.md`, `check_no_dosing.py`, `section_check.py`, `LOG_*.txt`; `continuous_compounds/{tiagabine,lacosamide,rufinamide}/reviewed_delta_20261205.md`; one paragraph per compound in the checkpoint of `continuous_compounds/README.md`.
