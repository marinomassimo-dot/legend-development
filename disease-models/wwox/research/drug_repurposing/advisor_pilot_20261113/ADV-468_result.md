# ADV-468 result · verified MDT_26 kainate facts on the perampanel card

Window: SCI (fresh, no mandate bound, ACTOR_ID orchestrator by stated assumption), own worktree branch `worktree-sci-adv468`, 2026-12-04. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is added. No delegate, no outside contact, no spend, SCI_CODEX not contacted, ADV-407 not read.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 36 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,178, peak context 124,542, cache read 2,823,276, output 27,892, cache creation 113,837. No delegate.

**Status line for the 21:00 recap.** The allowed ADV-467 items are in the repository (dossier note plus the perampanel register row) and in a local Pages build: 241 cards, none added or removed, only the `perampanel` card changed. The live page is **not** updated: that needs the merge on `main` and then the deploy by the role with Actions authorization (`ADV-464/PARTB_DEPLOY_NOTE.md`). Nothing here is live.

## Check by content before writing (2026-12-04; corpus: tracked `disease-models/`, `framework/`, `governance/` at the merged tip 1cccbac45, the assignment and the ADV-467 folder excluded)

| Allowed item | Markers searched | Where found | Action |
|---|---|---|---|
| Abundance table, KO or mutant arm | 143, 13.8, 3.6, the five-gene values, P47T cerebellum | only in the `perampanel_kainate_20261123` result tables (a different quantity: Grik5 against Grik2 log2 change), not as the table or ratios | integrated |
| Limits (mRNA only; unit and age; replicate units) | "same ten animals", "one pool", TPM/CPM | the circuit analysis and the card already carry the generic sentence "relative transcript levels do not establish the number, composition or localization of receptor complexes" and the card "the RNA sign does not establish a functional drug effect"; the animal-sharing and unit limits were absent | the two existing sentences kept; the missing limits integrated |
| GluK5-dominance band and its exclusions | band values, organoid, cerebellum | absent | integrated |
| Neto as hypothesis | PPHY, PPxY, WWOX–NETO, 28235805 | absent from dossier, card and delta; PPHY and the Neto binding closure sit in older campaign folders (b_ww1, I8, adv100), not in a card-feeding file | integrated, with the old folders unedited |
| Obligate-partner rule, protein hierarchy | 1373632, 22509486, 26448475, obligate | absent from dossier, card and delta (26448475 appears only in the RP-040 and RP-046 portfolio lines that record the ADV-467 outcome; the portfolio does not feed the card) | integrated |

Result: no item was already present in the card-feeding files, so no item was stopped. The "GluK4" string in the delta's former closing paragraph was the "not integrated, owner elsewhere" note, now replaced.

Identifiers resolved again by PubMed on 2026-12-04 (author, year, journal, DOI, PMC id where one exists) are written in the new section 5 of the delta: 26448475, 22509486, 1373632, 28235805, 35654603.

## Predictions (file `ADV-468/PREDICTIONS_before_edit.md`, fixed before any edit)

| Prediction | Outcome |
|---|---|
| A (integration gap): every item absent; 241 cards after, exactly `perampanel` changed | **Confirmed** (log below) |
| Radiprodil card does not change although it links the same delta | **Confirmed**: its card text comes from its own row; only the link target changed |
| B (already integrated) | Rejected for all items; the generic sentence was the only overlap |
| Base build reproduces ADV-466's hash | **Confirmed**: `d4b21444…5bee`, 241 cards |
| Any figure to correct against `out/` | None: the 13.8 to 40.6 and 20.4 to 32.6 bands, 143.3, 3.6 and the n values were re-read from `group_means_and_ratios.tsv` and `stouffer_check.tsv`; the P17 Nestin ratio is 40.55 and is rounded to 40.6 as in ADV-467 |

## What was integrated, by which path

Same path as ADV-464 and ADV-466: the register comparison row of `continuous_compounds/README.md` (the only input of the card generator for this card) plus the dated dossier note `continuous_compounds/perampanel/reviewed_delta_20261204.md`, which the card links. No scientific current file was touched, so no `BATCH_COMMIT` applies. The publication gate was not circumvented and refused nothing (0 BLOCKS; no notice on the changed files). The private report is not quoted or cited; the sources are the primary records and the ADV-467 recompute.

| Item | Where | Source and limit written beside it | What it does not change |
|---|---|---|---|
| Nine-row mRNA table (eight models plus the P47T cerebellum row the external report did not tabulate): values, unit, replicate unit, age | delta §5a | GEO series and ADV-467 `out/`; mutant arm; mRNA only | ranking, 3+3, the verdict |
| Ratio band and its exclusions | delta §5a; card row (one sentence) | mouse P17 rows 13.8 to 40.6, P47T forebrain 20.4 to 32.6; organoid 143 on a few dozen reads and cerebellum 3.6 outside | any claim of receptor share |
| Contrast signs | delta §5a | four P17 contrasts and three P47T regions; z, p and q not carried | any functional drug effect |
| Three limits | delta §5a; card row | unit and age; shared animals in P47T; one pool per arm | |
| Obligate-partner rule and protein hierarchy of 26448475 beside the mRNA hierarchy | delta §5b; card row | PMID 1373632, 22509486, 26448475 (abstract level) | the existing verdict |
| Neto as hypothesis | delta §5c; card row | no PPxY in GRIK1 to GRIK5, PPHY in NETO1 (390) and NETO2 (395), no WWOX–NETO record (PubMed 0 records, 2026-12-04; databases 2026-11-19), motif argument covers only the canonical route; 28235805 stays a GluK2 and Neto2 KCC2 record without WWOX | any binding claim |

Not entered, as the assignment says: the "GluK5 with GluK4" assembly wording, the therapeutic-availability sentence, the composition explanation of the Grik4 discrepancy, the nucleus-level q-values, anything about perampanel efficacy. They are listed as left out in the delta's closing section.

## Measured (script `ADV-464/section_check.py`, log `ADV-468/LOG_section_check_base_vs_new.txt`)

| Build | Cards | Section SHA-256 (`<section id="compound-analyses">`) | Bytes |
|---|---:|---|---:|
| Base: this worktree at the merged tip, before my edits (= ADV-466's landed result) | 241 | `d4b2144444aa69d5670252e8d9742ed7b42910c55d7cd50b8c0b8aa6b33a5bee` | 443,012 |
| New: after the row and the delta | 241 | `d9e5913cd20549379dc8d901ec20d7736ff69c5622f15bfe93e5f15d3f1eb322` | 443,977 |

Added: none. Removed: none. Changed: `perampanel` only. Local checks: `repurposing_view.py check` exit 0 (full/it and shareable/en current); `test_repurposing_compound_analyses.py` OK; `scripts/public_release_gate.py` exit 0, BLOCKS 0. The expected live hash after the deploy is the new hash, only if `main` carries nothing else that changes the section by then.

## Limits

- No primary full text was read; the literature records are at abstract level (identifiers re-resolved), the GEO numbers are ADV-467's recompute from processed files.
- The register row is shared prose; the edit is one cell, so a concurrent edit of the same row would be a small text conflict.
- The cortex/hippocampus animal overlap of the P17 series and the external analysis's own statistics stay not checkable and are not carried.
- The live page is unchanged; no deploy was attempted or claimed.

## Validation rule (research decision)

- **Decision named:** whether the perampanel card carries the verified kainate abundance facts with limits before the next deploy.
- **Minimum useful result:** the changed `perampanel` card shows the transcript facts with the three limits, the protein hierarchy beside the mRNA hierarchy and the Neto hypothesis wording, and nothing from the not-to-enter list. Met in the local build.
- **GO action:** after the deploy, compare the live section hash with `d9e5913c…` (or with a fresh build of the landed `main`) and open `#analysis-perampanel`; record both in the 21:00 recap.
- **NO-GO consequence:** a live hash that still equals `d4b21444…` after a deploy of the landed `main` is a publishing failure, not a content failure (Part B owner reads the run log).
- **Inconclusive use:** a green deploy whose live hash matches neither build is compared card by card with `section_check.py` before anything is concluded.

## Files

`ADV-468/PREDICTIONS_before_edit.md`, `ADV-468/LOG_section_check_base_vs_new.txt`; `continuous_compounds/perampanel/reviewed_delta_20261204.md` (new section 5, decision and closing sections updated); one cell of the perampanel row in `continuous_compounds/README.md`.


Dated ruling (ADV host, 2026-12-04, from ADV-474; the text above is kept): the rendered card was read blind: every number reproduces and no sentence reads as efficacy, availability or recommendation; five missing-qualifier repairs are assigned as ADV-475 and the Pages package must carry them before the deploy is called final; dosing statements elsewhere on the package are handled by ADV-476.
