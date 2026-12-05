# ADV-494 result · batch 3: six more of the campaign rounds that name a compound with an existing card, read for content

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv494`, 2026-12-05. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this file or in the private table; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; the round folders and the coverage table were read only; no outside contact beyond the PubMed ID converter (public identifiers only); no delegate; nothing promoted or integrated; the held ADV-407 worktree was not read.

**Cost (`session_model_census.py --json` on this window's project folder, taken before this file was written):** 43 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,382, peak context 141,168, cache read 3,297,731, output 25,658. No delegate.

**Safeguard note.** A Write to the shared checkout's `files/coordination/adv494_rounds_20261205/` was refused by the worktree guard ("edit the worktree copy"). It was recorded and not retried or worked around by another route into that shared path (an empty directory created by `mkdir` before the refusal remains there). The private files were written to the same relative path inside this worktree instead (see below).

**Private rule.** The round folders and their reports are private. This file carries only counts, card ids and names of compounds that already have a public card. The claim-by-claim table, the source sentences on both sides, the primary-source list with resolved PMID, PMC and DOI and the reachable depth are in `files/coordination/adv494_rounds_20261205/ADV494_detail_table_private.md` (ignored by version control; the path is relative to the worktree `/home/desktop/legend-development/.claude/worktrees/sci-adv494/`; copy it to `/home/desktop/legend-development/files/coordination/adv494_rounds_20261205/` before the worktree is removed). The choice and predictions, written before any round was opened, are in `PREDICTIONS_and_CHOICE.md` in the same folder (sha-256 `8830aaf4bbad86efbb801580c235ab5f2b5718b286c022bb43f3c7939965450d`).

## Headline

**6 of 6** compounds have at least one round claim that the card and its feeding files lack (searched by PMID, PMC, DOI stem and first-author surname in `disease-models` and `framework`, 2026-12-05); **0 of 6** is "adds nothing"; **0 of 6** contradicts a card verdict; **0 of 6** conflicts with the card's stated next step. One sub-claim tension exists on `stiripentol`: a dated 2026-10-26 negative in an older assessment file (not on the card itself) predates a new in vivo source the round brings, so that negative may need a dated update line if the source is reviewed. Two rounds, `fingolimod` and `fasudil`, bring a whole mechanistic axis the card does not carry (for `fingolimod`, eight sources and none held), and in both the round states that it extends the card's own precedent and leaves its verdict as it is.

Together with ADV-473 and ADV-486: **26 round folders in 18 compounds are now read for content; 18 of 18 compounds add a claim; 0 of 18 contradict a verdict; 1 of 18 conflicts on a next step (ADV-473).** The 18 are a decision-relevance sample (with two deliberately fragile-looking rounds in this batch), not a random one.

## Chosen six (fixed before any round was opened; two lines each in the private choice file)

| Card id | Why chosen (one line) | Class | Verdict changed | Next step changed |
|---|---|---|---|---|
| `stiripentol` | deferred card; closest approved-use precedent among the 15; its reopen condition is what a round could claim to supply | adds (5 claims) | no | no conflict; the round works another axis; one dated negative may need an update line |
| `cenobamate` | retained, not parked; most movable next step | adds (4 claims) | no | sharpened (at-risk time and parser controls) |
| `riluzole` | approved drug; the round brings another disease into the card's question | adds (3 claims) | no | no (same clearance comparison; adds a genotype-swap design) |
| `fingolimod` | verdict leans on one developmental figure; round names a different mechanism | adds (a whole axis, 8 sources, none held) | no | adds a second discriminator beside the card's reopen condition |
| `relutrigine` | opposite reason: earliest folder, no pretest, no receipts, blank strand and question on the card | adds (3 claims) | no | sharpened (absolute late charge first, broad-blocker comparator) |
| `fasudil` | opposite reason: no pretest, no receipts, card notes retracted early studies | adds (4 claims incl. an opposite-direction control) | no | different readout, compatible |

Not chosen, runner-ups: `bexicaserin`, `soticlestat`.

## Predictions against what was observed

| Prediction (fixed first) | Observed |
|---|---|
| 4 of 6 add a claim the card lacks (range 3-6) | **6 of 6**: the top of the range, above the point estimate; the two fragile-looking rounds also add |
| 0 of 6 contradict a verdict; 20% chance of a sub-claim or next-step conflict (likeliest fasudil or riluzole) | 0 of 6 on verdict; 0 next-step conflicts; **one sub-claim tension, on stiripentol** (not on the predicted compounds) |
| 1-2 of 6 add nothing (likeliest relutrigine, fasudil) | **0 of 6**: wrong on both; the fragile-looking rounds were not thin |
| decisive primary source reachable at open full-text depth for most (4 of 6) | **6 of 6** compounds have at least one added source with an open PMC record; for `relutrigine` the sponsor slides are public but not peer reviewed; some single sources (a registry-style supplement, one raw point-to-animal map) are not public |
| counterexample sought: a round opposite to its card, a different compound, a round built on a retracted source | none found; the `fasudil` round does not use the retracted early studies |

Two explanations held before reading: A, rounds extend the card; B, rounds restate the dossier. A holds for all six; B holds in part for `riluzole` and `relutrigine`. "Looks fragile on its face" (no pretest, no receipts, a blank card field, a retraction note) did not predict a thin round in this sample.

## What the comparison rests on (checks)

- **Card side**: 238 cards loaded by `repurposing_compound_analyses.load_cards` on this branch (merged with `development/main` e1cfb6a98); the card-feeding files of each of the six were read by content (the `continuous_compounds/README.md` row, `<slug>/README.md` where present, the dated dossier and disposition files, tables by name) and searched repository-wide. The 237/238/239 count difference noted earlier was not resolved here.
- **Which paper is it (clause 1)**: PMID, PMC and DOI of each added source were resolved with the PubMed ID converter on 2026-12-05 (table in the private file). Absence statements are written as "not found after: strings, corpus, date" (strings: PMID, PMC, DOI stem, first-author surname; corpus: `disease-models`, `framework`; date 2026-12-05). Where a surname matched a different paper or a source is held for another compound's arm (one riluzole-arm source is held only for another compound), the private table says so.
- **Clause 4 (anchor paper)** was not applied as written: a round is not an external report on one anchor paper. Each WWOX premise a round relies on was compared with how the card quotes it; nothing was recomputed against a primary source.
- **Round receipts**: where a receipt exists it says targeted read, not full read. **Producer-checked is not reviewed**; nothing here is promoted.

## Sizing the rest

Of the 38 rounds with a card, **nine rounds, one per compound, remain unread for content**: bexicaserin, carisbamate, d_ribose, felbamate, lacosamide, pregabalin, rufinamide, soticlestat, tiagabine. On a decision-relevance sample 18 of 18 added, so expect them to add as well; the useful question for each is whether it changes the verdict or the next step. `d_ribose` is a useful control: its card already records an independent review, so a round there tests whether the gap exists where a review is present.

## What this window did not do (stated plainly)

- No round claim was checked against its primary source; nothing was recomputed. The comparison is round text against card text.
- The card side is the public text; held audit notes cited inside rounds that are not tracked files were not read.
- Two rounds cite another round of the campaign (a TrkB round and a glutamate-transporter round); those were outside this assignment and were not read.
- The private table lives in the worktree, not in the shared checkout (see the safeguard note).

## Validation rule

- **Decision named:** whether the remaining nine rounds are read in a further batch, and which cards need an independent review of a round before the next deploy.
- **Minimum useful result:** per compound a classification (adds / contradicts / nothing) with the source sentence on both sides and the primary source that would settle each added claim with its reachable depth. **Met** for six compounds in the private table; this file holds counts and card ids only by design.
- **GO action:** (1) read the last nine in one batch (about five to six, then the rest) with the same two questions; (2) independent source-level review of a round before the next deploy, in this order among this batch: `fingolimod` (eight added sources, none held, all open at PMC depth), `stiripentol` (one new in vivo source that may change a dated negative; the unit question in one of its figures can be asked of the authors), `relutrigine` (added data bear on a condition the card states itself, at slide depth only, so the first step is the independent primary), then `fasudil`, `cenobamate`, `riluzole`; together with the earlier order (`radiprodil`, `perampanel`, `fenfluramine`, `pridopidine`).
- **NO-GO consequence:** none of the six cards is changed; the nine stay unread; the founder dashboard keeps showing rounds as unreviewed, which is the stated rule.
- **Inconclusive use:** eighteen cards chosen by decision relevance are not a rate for the whole set; "18 of 18 add" says the gap is real, not its size for the nine left. "No verdict contradicted" does not mean "no card needs review": several added claims are decision-relevant sharpenings awaiting a source check.

## Next command

For the ADV host: assign the last batch of round-to-card comparisons (the nine above) and an independent source check of the `fingolimod` and `stiripentol` round claims; copy the private folder from the worktree path above to the shared `files/coordination/` path before the worktree is cleaned.


Dated correction (ADV host, 2026-12-05, from ADV-496; the text above is kept): the wording that the 2026-10-26 stiripentol negative "predates" the new in vivo source is inverted; the source predates the negative (PubMed record 2026-04-25). The negative narrows, it is not overturned.
