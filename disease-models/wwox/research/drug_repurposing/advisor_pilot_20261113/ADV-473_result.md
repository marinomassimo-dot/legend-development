# ADV-473 result · six of the 38 campaign rounds that name a compound with an existing card, read for content

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv473`, 2026-12-04. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in this file or in the private table; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; round folders and the coverage table read only; no outside contact; no delegate; nothing promoted or integrated; the held ADV-407 worktree was not read.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 77 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,416, peak context 217,416, cache read 8,669,798, output 53,501. No delegate was used.

**Private rule.** The round folders and their reports are private. This file carries only counts, card ids and names of compounds that already have a public card. The claim-by-claim table, the source sentences on both sides, and the primary-source list with resolved PMID, PMC and DOI are in `files/coordination/adv473_rounds_20261204/ADV473_detail_table_private.md` (gitignored, absolute path under `/home/desktop/legend-development/files/`). The choice and predictions, written before any round was opened, are in `PREDICTIONS_and_CHOICE.md` in the same folder (sha-256 `2b9735b1b0aa50b65831e22abfc78003be1e2d9d337daf382354d126daf602c9`).

## Headline

All six chosen cards are **ADDED TO** by their producer rounds: **6 of 6** compounds have at least one round carrying a claim that the card and its feeding files lack, and **0 of 6** has a round that adds nothing. **No round contradicts a card's verdict.** One compound (radiprodil, card id `radiprodil`) has a round whose recommended next step conflicts with the card's stated next-step design; the card's verdict (conditional comparator, pediatric priority deferred) is unchanged by it. That card goes first on the review list. The gap is not uniform: for acetazolamide about half of the round's evidence table repeats the card's dossier in the same numbers, so the part that is new is small.

## Chosen six (fixed before reading; two lines of reason each are in the private choice file)

| Card id | Why chosen (one line) | Rounds read | Classification |
|---|---|---:|---|
| `perampanel` | the only card in the "priority" group | 3 | adds (3 of 3 rounds); no contradiction |
| `radiprodil` | most rounds on one card (4), reopen condition in the kind a round could claim to meet | 4 | adds (4 of 4); **one conflict on the card's next-step design, not on its verdict** |
| `lithium` | rendered card has no question or verdict sentence of its own: widest gap | 3 | adds (3 of 3); no contradiction |
| `acetazolamide` | "deferred" card with a stated missing bridge | 1 | adds a small set; roughly half of the round's table repeats the dossier |
| `topiramate` | "deferred" card with the strongest clinical negatives | 1 | adds a second, independent mechanism route and a source discrepancy; no contradiction |
| `metformin` | conditional comparator with explicit reopen triggers; two mechanisms | 2 | adds (2 of 2); one scope flag on ranking wording (not a contradiction as written) |

14 round folders were read for content (decision file in full for all 14; the pre-registration file in the 4 folders that have one; the tables by name). Not chosen: `creatine` and `ganaxolone` (a reviewed delta of 2026-12-04 already feeds those cards).

## Predictions against what was observed

| Prediction (fixed first) | Observed |
|---|---|
| 5 of 6 add a claim the card lacks (range 4-6) | **6 of 6**: slightly above range top |
| 0 of 6 contradict on the verdict; 25% chance of a sub-claim contradiction | 0 of 6 on the verdict; **one** next-step-design conflict (radiprodil): the 25% case happened |
| 1 of 6 adds nothing | **0 of 6**: acetazolamide came nearest |
| primary source reachable at abstract or open full text for the added claims: most (4 of 6) | a decisive primary source is at open full-text depth for **5 of 6** compounds; acetazolamide's decisive one has no PMID/PMC returned by the ID converter (route unestablished here); perampanel has two sub-claims at abstract-only depth or behind a 403 |

Two explanations were held before reading: A, rounds extend the card (a verdict-bearing sentence with no counterpart in card, dossier or reviewed delta); B, rounds restate the dossier. A holds for five compounds; B holds in part for acetazolamide only. Counterexample sought (a round pointing the opposite way to the card on reopen/defer or priority up/down): none on a verdict; the radiprodil conflict is on the preparation design.

## What the comparison rests on (checks)

- **Card side**: the 237 compound cards were regenerated on this branch (merged with `development/main` b88ded5f2) with `repurposing_compound_analyses.load_cards`; ADV-464 counts 239 on its build, so a 2-card difference is unexplained here. For each of the six, every card-feeding file was read or searched by identifier and topic words (programme-table row, `<slug>/README.md`, dossier notes, reviewed deltas); the rendered `lithium` card carries no question or verdict text, so its feeds were the programme row, the figure-quantification folder and the reviewed delta.
- **traxoprodil**: ADV-464's 38 includes a round naming traxoprodil, but no compound card of that name exists among the 237 (only a class card names it). So the set with a compound card is probably 37 and 23 remain after this window's six compounds; not resolved further here.
- **Which paper is it (clause 1)**: PMID, PMC and DOI of each decisive source were resolved through the PubMed ID converter on 2026-12-04 (table in the private file). Repository-wide search (`disease-models`, `framework`; md, tsv, json) by PMID, DOI stem and surname for the added sources: not found after those strings, that corpus and that date, for most; found elsewhere (not on the cards) for five: one source is held with a complete-read receipt from 2026-10-23, one is in the paper registry, one panel of another is on a different compound's card, and two appear in an earlier cross-check table and an earlier screen receipt. A negative here is a date-stamped search result, not "never".
- **Round receipts**: the in-text read receipts of the rounds say targeted read, not full read; nothing here verified a round against its primary source. **Producer-checked is not reviewed**; no claim in this file is promoted.

## Sizing the rest

Fourteen of the 38 rounds are read; **24 remain, one per compound, in 24 other compounds** (one of which has no compound card). On a sample chosen by decision relevance, not at random, every card had something added; so the 24 should be expected to carry added claims too, and the useful question for each is not "does the round add" but "does it change the verdict or the next step". Only reading answers that.

## What this window did not do (stated plainly)

- No round was checked against its primary source; no claim was recomputed. The comparison is round text against card text.
- The card side is the public text; the held audit notes that the rounds themselves cite (an RP-059 audit of the radiprodil subtype question) were not tracked files on `main` and were not read.
- The perampanel, radiprodil and lithium cards already carry reviewed-delta notes from earlier external-report checks; the rounds were compared against those too, not against the bare card.

## Validation rule

- **Decision named:** whether the remaining 24 rounds are read in further batches, and which cards need an independent review of a round before the next deploy.
- **Minimum useful result:** per compound, a classification (adds / contradicts / nothing) with the source sentence on both sides, and the primary source that would settle each added claim with its reachable depth. **Met** for six compounds in the private table; the public file holds counts and names only by design.
- **GO action:** read the remaining 24 in batches of about six, one round-to-card comparison each, with the same two questions (verdict changed? next step changed?). Put `radiprodil` first on the independent-review list (a source-level check of the round's added claim against its open full-text sources, listed in the private file), then `perampanel` (priority-group card with three rounds adding claims; one of them rests on a reading of a published figure that the open figure can settle).
- **NO-GO consequence:** none of the six cards is changed; the 24 stay unread and the founder dashboard keeps showing the rounds as unreviewed, which is the stated rule.
- **Inconclusive use:** six compounds chosen for decision relevance are not a rate for the 38; "6 of 6 add" says the gap is real, not its size for the rest; the acetazolamide result shows a round can be mostly redundant. Do not read "no verdict contradicted" as "no card needs review": two of the six cards have a decision-relevant added claim awaiting a source check.

## Next command

For the ADV host: assign the next batch of six round-to-card comparisons, putting an independent source check of the `radiprodil` conflict first; the private detail path is above.
