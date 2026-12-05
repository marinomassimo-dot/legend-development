# ADV-519 result · batch 4: six more of the campaign rounds that name a compound with an existing card, read for content

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv519`, 2026-12-05. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this file or in the private table; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; the round folders and the coverage table were read only; no outside contact beyond the PubMed ID converter (public identifiers only); no delegate; nothing promoted or integrated; the held ADV-407 worktree was not read.

**Cost (`session_model_census.py --json` on this window's project folder, taken before this file was written):** 41 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,459, peak context 154,294, cache read 3,355,683, output 44,005. No delegate.

**Safeguard note.** A Write to the shared checkout's `files/coordination/adv519_rounds_20261205/` was refused by the worktree guard ("edit the worktree copy"). It was recorded and not retried or worked around by another route into that shared path. The private files were written to the same relative path inside this worktree instead (see below). A second refusal, on a scratch file under a wrongly typed job path, was my path error and was corrected to the job tmp folder.

**Private rule.** The round folders and their reports are private. This file carries only counts, card ids and names of compounds that already have a public card. The claim-by-claim table, the source sentences on both sides, the primary-source list with resolved PMID, PMC and DOI, the "not found after" strings and the reachable depth are in `files/coordination/adv519_rounds_20261205/ADV519_detail_table_private.md` (ignored by version control; the path is relative to the worktree `/home/desktop/legend-development/.claude/worktrees/sci-adv519/`; copy it to `/home/desktop/legend-development/files/coordination/adv519_rounds_20261205/` before the worktree is removed). The choice and predictions, written before any round was opened, are in `PREDICTIONS_and_CHOICE.md` in the same folder (sha-256 `8aa08c1f5e33df222af4f483909c288e7af0f0edc28eefc90e6135a08c68dcf4`).

## Headline

**6 of 6** compounds have at least one round claim that the card and its feeding files lack (searched by PMID, PMC, DOI stem and first-author surname in `disease-models` and `framework`, 2026-12-05); **0 of 6** is "adds nothing"; **0 of 6** contradicts a card verdict; **0 of 6** conflicts with the card's stated next step. Two notes for a reviewer, neither a contradiction: `bexicaserin` (the round states a ranking direction the card does not carry, and a public clinical-programme event dated after the card makes one card sentence about absent outcomes date-dependent) and `soticlestat` (the round adds a second depletion magnitude from a different model beside the card's own). The control, `d_ribose`, whose card already records an independent review, also adds a claim (one source absent from the repository, on a different axis); the reviewed statement itself is untouched.

Together with ADV-473, ADV-486 and ADV-494: **32 round folders in 24 compounds are now read for content; 24 of 24 compounds add a claim; 0 of 24 contradict a verdict; 1 of 24 conflicts on a next step (ADV-473).** The 24 are a decision-relevance sample (two deliberately fragile-looking rounds in this batch), not a random one. Three rounds with a card remain unread: lacosamide, rufinamide, tiagabine.

## Chosen six (fixed before any round was opened; two lines each in the private choice file)

| Card id | Why chosen (one line) | Class | Verdict changed | Next step changed |
|---|---|---|---|---|
| `carisbamate` | comparison card whose park verdict rests on one unmatched control; a round on spontaneous seizures could move its reopen condition | adds (3 claims) | no | compatible; adds an in vivo event-structure readout |
| `felbamate` | comparison card whose own sentence says the sign depends on assay | adds (3 claims) | no | sharpened (a resting-potential and sodium-availability confound for any sodium-active comparator) |
| `pregabalin` | comparison card, newest folder of the nine, open reopen condition | adds (4 claims; 2 restated) | no | compatible; adds a spontaneous-event endpoint |
| `d_ribose` | control: the only one of the nine with a recorded independent review | adds (1 new source, 2 claims) | no | compatible (cross-line functional replication named as the independent step) |
| `bexicaserin` | opposite reason: no pretest, no receipts; verdict rests on a negative a thin round could contradict | adds (5 claims) | no | sharpened (cell-class recruitment arm and a comparator); one ranking-wording difference, one date-dependent update |
| `soticlestat` | opposite reason: no pretest, no receipts; depletion statement rests on one source figure | adds (3 claims) | no | compatible; adds a tonic-current readout and a receptor-side arm |

Not chosen, still unread: `lacosamide`, `rufinamide`, `tiagabine` (deferred cards with README dossiers, least movable next steps). A second carisbamate folder not matched by the coverage table was skimmed for its decision paragraph only and is not counted.

## Predictions against what was observed

| Prediction (fixed first) | Observed |
|---|---|
| 5 of 6 add a claim the card lacks (range 4-6); `d_ribose` most likely adds nothing | **6 of 6**: the top of the range; `d_ribose` added too, so the specific guess was wrong |
| 0 of 6 contradict a verdict; about 25% chance of a sub-claim or next-step conflict (likeliest bexicaserin, soticlestat) | 0 on verdict; **0 next-step conflicts**; the two compounds I named carry a reviewer note each (see Headline), neither a conflict |
| 0-1 of 6 add nothing | **0 of 6** |
| decisive primary source reachable at abstract or open full-text depth for most (4 of 6) | **6 of 6** have at least one added source with an open PMC record; for `felbamate` the in vivo source is publisher or abstract level and for `soticlestat` one source's full text was not tested; one added source in `bexicaserin` is a sponsor release (public, not peer reviewed) |
| counterexample sought: a round opposite to its card, or built on a retracted source | none found; the `bexicaserin` round repeats the card's own negative; no retraction check beyond ID resolution was run |

Two explanations held before reading: A, rounds extend the card; B, rounds restate the dossier. A holds for all six; B holds in part for `pregabalin` (trial numbers equal the card feed's), `d_ribose` (exposure arithmetic) and `bexicaserin` (registry records, the negative). "Looks fragile on its face" (no pretest, no receipts) did not predict a thin round for the third batch running.

## What the comparison rests on (checks)

- **Card side**: 238 cards loaded by `repurposing_compound_analyses.load_cards` on this branch (merged with `development/main` 11c33efc6); the card-feeding files of each of the six were read by content (the `continuous_compounds/README.md` row, `<slug>/README.md` where present, the dated dossier files, tables by name) and searched repository-wide.
- **Which paper is it (clause 1)**: PMID, PMC and DOI of each added source were resolved with the PubMed ID converter on 2026-12-05 (table in the private file; two sources returned no PMID or PMC). Absence statements are written as "not found after: strings, corpus, date" (strings: PMID, PMC, DOI stem, first-author surname; corpus: `disease-models`, `framework`; date 2026-12-05); `files/` was not searched beyond the round folders. Two added sources turned out to be held elsewhere in the repository (one at abstract-only depth, one at full-text depth, both in an ADV-354 receipt package) but not in the card's feed; the private table says so. Generic surnames were matched to the right paper by identifier only.
- **Clause 4 (anchor paper)** was not applied as written: a round is not an external report on one anchor paper. Each WWOX premise a round relies on was compared with how the card quotes it; nothing was recomputed against a primary source.
- **Round receipts**: where a receipt exists it says targeted read, not full read. **Producer-checked is not reviewed**; nothing here is promoted.

## What this window did not do (stated plainly)

- No round claim was checked against its primary source; nothing was recomputed. The comparison is round text against card text.
- The card side is the public text; held audit notes cited inside rounds that are not tracked files were not read.
- No outside contact beyond the ID converter: a time-bound item named inside the `bexicaserin` round (a dated baseline presentation) was not verified; it is in the private table as the round's claim.
- The private table lives in the worktree, not in the shared checkout (see the safeguard note).

## Validation rule

- **Decision named:** whether the remaining three rounds are read, and which cards need an independent review of a round before the next deploy.
- **Minimum useful result:** per compound a classification (adds / contradicts / nothing) with the source sentence on both sides and the primary source that would settle each added claim with its reachable depth. **Met** for six compounds in the private table; this file holds counts and card ids only by design.
- **GO action:** (1) the last three (lacosamide, rufinamide, tiagabine) in one short batch, or leave them as the stated remainder; (2) independent source-level review of a round before the next deploy, in this order among this batch: `bexicaserin` (a dated programme event after the card and a time-bound item named in the round; four added sources open at PMC depth), `soticlestat` (a source-internal discrepancy checkable at open depth, plus an acquired-epilepsy source held only at abstract depth elsewhere), `carisbamate` (two adult spontaneous-seizure sources with opposite results, both open), `felbamate`, `pregabalin`, `d_ribose` (independent step named by the round itself: a cross-line functional replication); together with the earlier order (`fingolimod`, `stiripentol`, `relutrigine`, `fasudil`, `cenobamate`, `riluzole`, `radiprodil`, `perampanel`, `fenfluramine`, `pridopidine`).
- **NO-GO consequence:** none of the six cards is changed; three stay unread; the founder dashboard keeps showing rounds as unreviewed, which is the stated rule.
- **Inconclusive use:** 24 cards chosen by decision relevance are not a rate for the whole set; "24 of 24 add" says the gap is real, not its size for the rest. "No verdict contradicted" does not mean "no card needs review": several added claims are decision-relevant sharpenings awaiting a source check, and two cards (`bexicaserin`, `soticlestat`) carry a reviewer note.

## Next command

For the ADV host: decide whether the last three rounds are read, and assign an independent source check of the `bexicaserin` and `soticlestat` round claims first; copy the private folder from the worktree path above to the shared `files/coordination/` path before the worktree is cleaned.
