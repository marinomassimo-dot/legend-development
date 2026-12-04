# ADV-469 result · independent review of three of the thirty SCI_CODEX continuous dossiers

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv469`, 2026-12-04. Recipient: ADV. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written in this work; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; the SCI_CODEX branches and the read-receipt ledger were not touched (branch read with `git archive` into a private temp folder); no outside contact; no delegate; nothing integrated.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 89 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,345, peak context 212,931, cache read 10,680,745, output 65,983. No delegate was used.

## Headline

Three dossiers reviewed against primary sources: **zero claims fail** in any of them; the carried numbers reproduce, and every derived figure and ratio the dossiers print recomputes exactly (including the missing-outcome bounds and the post-status severity bounds). What the review adds are unstated limits, one omitted arm, and a share of claims that could not be reached. So the ADV host's question, "stop on a systematic failure pattern?", has the answer **no failure pattern in this sample**; the pattern that does exist is a **coverage pattern**: the dossiers cite 10–12 sources each and a one-window review reaches 4–10 of them at abstract or open-full-text depth.

| Dossier | Why chosen | Claims | Reproduce | Partly or not checkable / not checked | Fail | Unstated limit or omission found | Record |
|---|---|---:|---:|---|---:|---|---|
| Trimethadione | decision relevance (T-type neighbour of the ethosuximide line) | 16 | 13 | 3 partly (a population note and ages; two mV values; one channel label) | 0 | species and nucleus behind the key current numbers; the 52.4% is the maximal reduction at one command potential; label's fetal-malformation warning not carried | `ADV-469/REVIEW_trimethadione.md` |
| D-serine | decision relevance (opposite direction to the NMDA-reduction line) | 15 | 10 | 2 not checkable (a journal-host paper; GEO RNA values), 3 not checked | 0 | Beesley's third (pump) arm omitted; status rate unequal between arms (62% vs 80%); male P40–P45 rats; Grand's mean has a 38-fold range; units (neurons, episodes) | `ADV-469/REVIEW_d_serine.md` |
| Bovine lactoferrin | fragility on its face | 9 groups | 6 | the full-text parts of one clinical claim; **six primary animal/cell sources not reached** and the WWOX baseline not checked | 0 | none changing a number | `ADV-469/REVIEW_bovine_lactoferrin.md` |

## Predictions (fixed before any dossier was read, `ADV-469/CHOICE_AND_PREDICTIONS_before_reading.md`)

- Predicted: about 65% of testable claims reproduce (about 50% of all carried); quantitative or attributional carried-number drift is the claim type that fails; lactoferrin worst. **Observed:** every claim that could be tested reproduced (29 of the 40 claim groups reproduce outright, 73%; the other 11 contain parts that were not checkable or not checked); **no drift failure at all**; lactoferrin is not worse on tested claims but has the largest unreached share. So the prediction was too pessimistic on fidelity (explanation A, faithful carry, held in all three; explanation B, summariser drift, had no observable) and right about where weakness sits (the least-documented, indirect-evidence dossier). Counterexample to A was sought (identifier mismatches, ratios that do not recompute) and found nowhere.
- Two checks that could have exposed drift and did not: a repeated p-value (0.0078, n=8) that occurs in two panels of the Bossi supplement was carried from the right one; a repeated pair of counts (22 and 30) that occurs in two different Ochoa rows was carried from the right one.

## Checks before writing "not held" or "unreachable" (dates, queries, corpus)

Date 2026-12-04. Identifiers were resolved through PubMed (E-utilities by DOI, `convert_article_ids`) before any statement; results are in each record's identifier table. Negatives and closed routes, as results: the journal PDF of Warren and Jones (HTTP 403) and the Wiley PDF of Tanaka (HTTP 403) were not retried; Europe PMC full-text REST returned HTTP 500 and 503; the PMC copies of Warren, Waddell, Tanaka and Klatte are scanned pages with no text body; the NCBI E-utilities returned one rate-limit refusal, waited out once. PubMed query `(WWOX OR Wwox) AND (thalamus OR thalamic OR "T-type" OR Cav3)`: 1 record (clinical MRI case series, PMID 26345274), no electrophysiology: the dossier's "no WWOX thalamic current dataset" holds for that corpus. Name-level search of `main` for bovine lactoferrin: 0 files.

## What this review did not do (stated plainly)

- The lactoferrin record covers four of twelve sources and one narrative file; its support files (pretest.md, access.tsv, source_values.tsv, derived.tsv, replay.py) and six animal/cell sources are unread. Trimethadione's GSE211701 and D-serine's Kim preprint, GEO tables, Reporting Summary and held WWOX record were not opened.
- No dossier read-receipt, pre-registration timestamp or replay output of the producer was examined as evidence; recomputation used the dossier's printed numbers and primary sources, not its replay files, except that the trimethadione replay was also executed and equals its table.
- Review depth is abstract or open full text; closed full texts were never requested from the operator.

## Per dossier: could a reviewed-delta note of the ADV-466 kind be written on main

Common finding for all three: **no.** None of the three folders exists on `main`; the card generator reads only `continuous_compounds/README.md` rows and `continuous_compounds/<slug>/README.md` on `main`, so a note written beside a missing README creates no card (ADV-466 met the same wherever a README was missing). What exactly would have to land, for each: the programme-table row, the checkpoint entry, `<slug>/README.md` and its linked support files, as they are on the SCI_CODEX branch, through **SCI_CODEX's own landing path** (which also changes the hash-chained ledger, three registry files and ranking inputs, so it is not a cherry-pick) and after the operator lifts the pause recorded in the last commit of the chain. Owner of landing: SCI_CODEX; owner of the reviewed-delta note: the reviewer (SCI); order: the ADV host. What must NOT be copied from any of the three: every concentration figure (µM, mM, ng/mL, µg/mL, nM in the dossiers' tables and in the sources), occupancy percentages, any label-derived dosing language, pixel-read digitised values as if verified, and each dossier's mechanism sentences and verdict labels as if they were reviewed. Per-dossier specifics are at the end of each record. A reviewed-delta note could, however, be written **today as a free-standing record** (these three review files) for the founder dashboard if the dashboard accepts "reviewed, not on the card page" status; whether it does is the ADV host's decision, not mine.

## Validation rule

- **Decision named:** which of the thirty dossiers may be carried to the founder page after review; and whether to assign the remaining twenty-seven in batches of three or stop.
- **Minimum useful result:** an independent record per dossier with a verdict per claim and source row beside it, and a statement on the landing path. **Met** for three dossiers, with the stated coverage gap for lactoferrin.
- **GO action:** trimethadione and D-serine can be marked "independently reviewed, 2026-12-04, no failed claim" for the claims listed as REPRODUCES, with the unstated limits above attached; lactoferrin only as "clinical and arithmetic part reviewed", pending the six unreached sources. Continue with the other twenty-seven in batches of three, with the **coverage target made explicit in the assignment** (all cited sources reached, or the unreached ones listed), since fidelity is high and coverage, not accuracy, is the limiting quantity.
- **NO-GO consequence:** none of the thirty enters the founder page; the three records stay as the reviewed baseline for the next batch.
- **Inconclusive use:** the sample is three of thirty, chosen two for relevance and one for fragility, not at random, and reached 4–10 sources each; "0 fails" is not a rate for the thirty. Use it to size the next batch (an assignment that reaches every cited source of three dossiers is about one window of this size), not to waive review of the rest.

## Next command

For the ADV host: assign the next batch of three (flunarizine, tiratricol and one benzodiazepine-site dossier were named in the choice file as next candidates), with the coverage target above; or ask SCI to complete the six unreached lactoferrin sources first (one bounded increment).


Dated correction (ADV host, 2026-12-04, from ADV-472; the text above is kept): the lactoferrin dossier cites 10 distinct external primary sources (access.tsv), not twelve; ADV-472 reached all 10 (5 open full text, 5 abstract); the review now reads "independently reviewed, all 10 cited sources reached, no failed claim" with the limits in the ADV-472 record.
