# ADV-486 result · batch 2: six more of the campaign rounds that name a compound with an existing card, read for content

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv486`, 2026-12-05. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this file or in the private table; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; the round folders and the coverage table were read only; no outside contact beyond the PubMed ID converter; no delegate; nothing promoted or integrated; the held ADV-407 worktree was not read.

**Cost (`session_model_census.py --json` on this window's project folder, taken before this file was written):** 61 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,420, peak context 155,054, cache read 5,365,570, output 42,636. No delegate.

**Private rule.** The round folders and their reports are private. This file carries only counts, card ids and names of compounds that already have a public card. The claim-by-claim table, the source sentences on both sides, the primary-source list with resolved PMID, PMC and DOI and the reachable depth are in `files/coordination/adv486_rounds_20261205/ADV486_detail_table_private.md` (ignored by version control; absolute path under `/home/desktop/legend-development/files/`). The choice and predictions, written before any round was opened, are in `PREDICTIONS_and_CHOICE.md` in the same folder (sha-256 `fb14ec7b1ec57c872650ceb6cd4f743bc368841b8f223c6f02f16d37c69da1df`).

## Headline

All six chosen cards are **added to** by their producer rounds: **6 of 6** compounds have at least one round claim that the card and its feeding files lack, **0 of 6** is "adds nothing", and **no round contradicts a card's verdict**. **No round conflicts with a card's stated next step either** (ADV-473 found one such conflict in six; this batch found none). The added claims are not minor: for each of the six the round brings between two and five primary sources that no card-feeding file, dossier or reviewed delta holds (searched by PMID, PMC, DOI, first-author surname and topic words, 2026-12-05); for most of them an independent reviewer can reach open full text. Two label differences exist and neither is a conflict: the `triheptanoin` round words its position more actively than the card's "park", and the `fenfluramine` round's label differs from the card's group "deferred"; in both the round makes no trial claim and its stated gate equals the card's reopen condition.

Together with ADV-473: **20 round folders in 12 compounds are now read for content; 12 of 12 compounds add a claim; 0 of 12 contradict a verdict; 1 of 12 conflicts on a next step.** The 12 are a decision-relevance sample, not a random one.

## Chosen six (fixed before any round was opened; two lines each in the private choice file)

| Card id | Why chosen (one line) | Class | Verdict changed | Next step changed |
|---|---|---|---|---|
| `fenfluramine` | only card of the remaining 21 with a controlled pediatric antiseizure precedent; its stated blocker is what the round targets | adds (4 claims) | no | softly: the round defers one test the card still lists |
| `zonisamide` | verdict rests on a figure whose independent review is open; the round changes compartment | adds (3 claims, on a branch the card does not carry) | no | adds one measurement the card does not list |
| `brivaracetam` | queue rank 2; lowered priority with a reopen condition a round could claim to meet | adds (2 claims) | no (supports the park; does not meet the reopen condition) | no; fills part of a gap the card names |
| `pridopidine` | card is a conditional probe; the round names a different mechanism | adds (5 absent sources, one nuance on a summary sentence) | no | adds a control the design lacks |
| `triheptanoin` | explicit reopen trigger whose wording the round echoes | adds (3 claims) | no | no (same gate, a baseline deficit first) |
| `acetylcysteine` | queue rank 4; the round brings in another disorder | adds (2 claims) | no | no (restates the card's own prediction) |

Not chosen, runner-up: `riluzole`. Excluded as the assignment required; ADV-466 and ADV-481 results name none of the 21 remaining compounds. `traxoprodil` has no compound card among the 237 loaded by `repurposing_compound_analyses.load_cards` (checked 2026-12-05).

## Predictions against what was observed

| Prediction (fixed first) | Observed |
|---|---|
| 5 of 6 add a claim the card lacks (range 4-6) | **6 of 6**: one above the range top (as in ADV-473) |
| 0 of 6 contradict a verdict; 25% chance of a sub-claim or next-step conflict | 0 of 6 on the verdict; **0** next-step conflicts: the 25% case did not occur |
| 1 of 6 adds nothing | **0 of 6**: the nearest were `acetylcysteine` (round largely restates the card's own prediction and held question; what is new is two primary studies) and `triheptanoin` (same gate as the card) |
| a decisive primary source reachable at open full-text depth for most added claims (4 of 6 compounds) | **5 of 6** compounds have at least one added source at open full-text depth; `acetylcysteine` only at abstract plus public registry/protocol depth, and for one source an institutional PDF was not tested; some sources inside other compounds are behind a publisher page or lack an ID in the converter |
| likeliest contradiction: `acetylcysteine` or `zonisamide` | **wrong on both**: neither contradicts; the second explanation held (rounds extend the card) |

Two explanations held before reading: A, rounds extend the card; B, rounds restate the dossier. A holds for all six; B holds in part for `acetylcysteine` and `triheptanoin`. Counterexample sought (a round opposite to its card on defer/reopen or priority; a round whose compound differs from the card's): none found.

## What the comparison rests on (checks)

- **Card side**: the 237 compound cards regenerated on this branch (merged with `development/main` afa427ad0) with `repurposing_compound_analyses.load_cards`; the card-feeding files for each compound were read by content (the `continuous_compounds/README.md` row, `<slug>/README.md`, decision, disposition and comparator notes, tables by name) and searched repository-wide. The 237 vs 239 count difference noted by ADV-473 was not resolved here.
- **Which paper is it (clause 1)**: PMID, PMC and DOI of each added source were resolved with the PubMed ID converter on 2026-12-04/05 (table in the private file). Absence statements are written as "not found after: strings, corpus, date" (strings: PMID, PMC, DOI stem, first-author surname; corpus: `disease-models`, `framework`; date 2026-12-05). Where a source appears elsewhere in the repository (a held paper not used on the card, a dataset held in an earlier note but not on its compound card, search-hit or abstract-sentence lines in earlier recheck tables) it is stated in the private table.
- **Clause 4 (anchor paper)** was not applied as written: a round is not an external report on one anchor paper. What was done instead: each WWOX premise a round relies on was compared with how the card quotes it (the same papers, no mismatch seen at that level); nothing was recomputed against a primary source.
- **Round receipts**: every round's in-text read receipt says targeted read, not full read. **Producer-checked is not reviewed**; nothing here is promoted.

## Sizing the rest

Of the 38 rounds with a card (30 compound names, 29 compounds with a compound card): 14 folders were read by ADV-473, 6 are read here, ganaxolone and creatine have a reviewed delta, traxoprodil has no card, and **15 rounds, one per compound, remain unread for content**: bexicaserin, carisbamate, cenobamate, d_ribose, fasudil, felbamate, fingolimod, lacosamide, pregabalin, relutrigine, riluzole, rufinamide, soticlestat, stiripentol, tiagabine. On a decision-relevance sample, 12 of 12 added; so expect the 15 to add as well, and the useful question for each is whether it changes the verdict or the next step. The assignment's "32 remain" is not the count from the table (it gives 15 plus the three excluded for stated reasons).

## What this window did not do (stated plainly)

- No round claim was checked against its primary source; nothing was recomputed. The comparison is round text against card text.
- The card side is the public text; held audit notes cited inside rounds that are not tracked files were not read.
- A second round folder exists for one of the six compounds (a different question); it was outside the table's matched rows and was not read.

## Validation rule

- **Decision named:** whether the remaining 15 rounds are read in further batches, and which cards need an independent review of a round before the next deploy.
- **Minimum useful result:** per compound a classification (adds / contradicts / nothing) with the source sentence on both sides and the primary source that would settle each added claim with its reachable depth. **Met** for six compounds in the private table; this file holds counts and card ids only by design.
- **GO action:** read the remaining 15 in batches of about six with the same two questions (verdict changed? next step changed?). Independent source-level review of a round before the next deploy, in this order: `radiprodil` (ADV-473), `perampanel` (ADV-473), then `fenfluramine` (an exposure-relevant decision with four added sources, three at open full-text depth, one with a public workbook that a reviewer can recompute) and `pridopidine` (five added sources and a nuance on one summary sentence of its card).
- **NO-GO consequence:** none of the six cards is changed; the 15 stay unread; the founder dashboard keeps showing rounds as unreviewed, which is the stated rule.
- **Inconclusive use:** twelve cards chosen by decision relevance are not a rate for the whole set; "12 of 12 add" says the gap is real, not its size for the 15 left. "No verdict contradicted" does not mean "no card needs review": several of the added claims are decision-relevant sharpenings awaiting a source check.

## Next command

For the ADV host: assign the next batch of six round-to-card comparisons from the 15 unread, and an independent source check of the `fenfluramine` and `pridopidine` round claims; the private detail path is above.
