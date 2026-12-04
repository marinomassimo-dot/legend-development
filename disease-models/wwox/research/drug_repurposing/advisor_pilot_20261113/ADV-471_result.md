# ADV-471 result · independent review of three further SCI_CODEX continuous dossiers (prazosin, ethyl pyruvate, lonafarnib)

Window: SCI (fresh, no mandate bound), own worktree branch `worktree-sci-adv471`, 2026-12-04. Recipient: ADV. Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this work; no individual-level detail; SCI_CODEX not contacted, woken, edited or directed; its branches and the read-receipt ledger were not touched (the branch was read with `git archive` into a private temp folder); no outside contact other than public read-only bibliographic and data endpoints (PubMed/PMC E-utilities, Ensembl REST, GEO, DailyMed, publisher pages); no delegate; nothing integrated; the held ADV-407 worktree was not read.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 121 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,416, peak context 217,814, cache read 15,087,036, output 79,950. No delegate was used.

## Headline

Three dossiers reviewed against primary sources, with every cited source reached or listed. Across 57 testable claim groups **no carried number fails**: all identifiers resolve to the papers the dossiers say; every derived figure recomputes; both replays that could be run equal their printed tables; mouse RNA values were recomputed from fresh public GEO tables by an independent route and match. **39 of 57 reproduce outright; 9 reproduce with a stated unstated-limit or an unreached part; 3 partly; 4 not checkable/not checked; 1 is a number the source itself states two ways; 1 is a citation that does not support its sentence as read.** The review adds, per dossier, unstated limits and unreached sources. Coverage is again the limiting quantity, and this time it is not uniform: lonafarnib has the most unreached sources, ethyl pyruvate the fewest.

| Dossier | Why chosen | Claim groups | Outright | With limit / part unreached | Partly | Not checked or checkable | Other | Fail | Record |
|---|---|---:|---:|---:|---:|---:|---|---:|---|
| Prazosin | decision relevance (adrenergic-seizure line on `main`) | 20 | 15 | 2 | 1 | 1 | 1 number the source states two ways | 0 | `ADV-471/REVIEW_prazosin.md` |
| Ethyl pyruvate | fragility on its face | 18 | 14 | 2 | 1 | 1 | – | 0 | `ADV-471/REVIEW_ethyl_pyruvate.md` |
| Lonafarnib | mechanism class not yet covered (enzyme inhibitor) | 19 | 10 | 5 | 1 | 2 | 1 citation not supporting its sentence | 0 | `ADV-471/REVIEW_lonafarnib.md` |

Choice and predictions fixed before any dossier was opened: `ADV-471/CHOICE_AND_PREDICTIONS_before_reading.md` (two-line reason each; exclusion list applied).

## What the review found that the dossiers did not state

- **Prazosin:** the Harati paper gives two different values for the same juvenile comparison (Results vs Discussion); the dossier carried the Results value without saying so (direction unchanged). The cited label is one repackager's old-format text. The expression contrasts have no sample numbers beside them in the README (hippocampus controls n = 2). Hillman's panel n values differ from the README's "n=5 for Figs. 1–2".
- **Ethyl pyruvate:** two rows are correct but selective: the Moro salt-over-ester difference is the single region in a paper whose conclusion is ester equivalence for neuroprotection, and the Zeng abstract's cell-injury result (favouring the ester) is in the first-pass file but not in the README. The retraction notice itself calls total-HMGB1 ELISA data reliable; the dossier excludes more than the notice requires (conservative).
- **Lonafarnib:** the sentence on peripheral target-engagement in the progeria trial (a count out of 25) is not in the open main text of the paper it cites (string search, below). The central Hernandez paper has no identifier in the README, and the folder has no access table. Two claim groups depend on the final published text, which the open author manuscript lacks. Rodent groups are mixed-sex, which the README does not say.

## Predictions vs observed (fixed before values)

- Predicted: ~85% of testable claims reproduce; ~65% of all claim groups reproduce outright. **Observed:** 48 of the 53 groups that could be reached reproduce outright or with a limit (91%); 39 of 57 outright (68%). Prediction fair.
- Predicted failing type: a carried number whose species/unit label is broader than the source row, or a "no WWOX data" negative that a search contradicts. **Observed:** none of either. The two exceptions are of a different kind: a source that disagrees with itself, and a citation that does not carry its sentence (explanation B's observable, "a cited PMID resolving to something that does not say it", appears once, as a content mismatch, not an identifier mismatch; B is not held as a pattern, A holds for 56 of 57).
- Predicted most fragile on source reach: ethyl pyruvate. **Observed the opposite:** ethyl pyruvate is the best-covered of the three; lonafarnib the worst. Fragility "on its face" was not a predictor of review outcome; reliance on journal-hosted final texts and supplements was.

## Checks before writing "not found", "not held" or "unreachable" (dates, queries, corpus)

Date 2026-12-04.

- **13/25 sentence (lonafarnib claim 17):** NOT FOUND in PMC3478615 (open PMC XML of the progeria trial; main text, no supplement). Strings searched: HDJ, farnesylation, "one or both", "13 of", "inhibition of"; 0 hits for each. It may be in the supplement or another report; no second reader was used and no decision rests on it.
- **Sugiura 2022 (J Neurosci), panel-level numbers:** PubMed resolved the paper (PMID 35121635) only on the third query (two earlier title-word queries returned 0 records); the publisher PDF returned HTTP 403 (a challenge page; recorded, not retried); the PMC copy holds the abstract only. Panel numbers: NOT CHECKABLE.
- **Zeng 2007 (ethyl pyruvate):** publisher PDF HTTP 403 for the dossier's route; this review read the indexed abstract only.
- **Closed or unreached:** lonafarnib pharmacokinetic supplement (CloudFront PDF) and EMA assessment report not opened; Otvos 1994 not opened; the final Hernandez text not fetched (the author manuscript was read); GEO GSE156243 (organoids) and GSE158684 (nuclei) not reached in any of the three reviews; prazosin Supplementary Fig. S13 not opened.
- **Identifiers** for every cited paper were resolved before any statement (tables in each record). `consumer_count.py` was not run: the dossiers are not on `main`.
- **Replays:** prazosin `replay.py` (workbook SHA-256 equal to the dossier's) and ethyl pyruvate `replay_comparison.py` and lonafarnib `replay.py` each equal their printed tables (diff empty). The three `replay_expression.py` scripts could not run from the exported folder set: each reuses a manifest or module from other dossier folders (`cannabidivarin`, `copper_histidinate`, `creatine`, `sodium_benzoate`) that the narrow export did not include; the expression claims were reproduced by my own route instead.

## What this review did not do (stated plainly)

- No dossier read-receipt, pre-registration timestamp or producer replay output was treated as evidence; recomputation used the dossiers' printed numbers and primary sources.
- `cell_types.tsv`, `mixture.tsv` and `source_values.tsv` of lonafarnib and `cell_types.tsv` of prazosin were not opened for content; organoid expression for all three was not reproduced; the held claim row for the WWOX–GSK3β experiment was not compared with the Wang paper beyond the paper's own text.
- "Replay equals the printed table" is therefore **yes** for the three comparison scripts that ran, and **not run** for the three expression scripts.

## Per dossier: could a reviewed-delta note of the ADV-466 kind be written on main

Common finding, as in ADV-469: **no for all three.** None of `continuous_compounds/prazosin/`, `ethyl_pyruvate/` or `lonafarnib/` exists on `main` (name-level search: prazosin appears on `main` only in the adrenergic-seizure line and drug–gene lookups; ethyl pyruvate and lonafarnib in 3 files each, none a card). The card generator reads only `continuous_compounds/README.md` rows and `<slug>/README.md` on `main`; a note beside a missing README creates no card. What would have to land per dossier: its programme-table row, its checkpoint entry, `<slug>/README.md` and the linked support files, through **SCI_CODEX's own landing path** (which also changes the hash-chained ledger, three registry files and ranking inputs, so it is not a cherry-pick), after the operator lifts the pause recorded in the last commit of the chain. Owner of landing: SCI_CODEX; owner of the reviewed-delta note: the reviewer; order: the ADV host. A reviewed record can exist today as the free-standing file in this folder, as with ADV-469. Not to be copied from any of the three: concentration, dose and exposure figures, label-derived dosing or indication language, and the dossiers' verdict sentences as if reviewed. Prazosin is the only one with a direct link to a held `main` object (the kainate combination audit and the adrenergic commit candidate), which the dossier cites by a path that exists on `main`.

## Validation rule

- **Decision named:** which of these three may carry "independently reviewed, no failed claim" with the unstated limits attached, and whether the remaining twenty-one dossiers (of the thirty, after ADV-469, ADV-470 and this batch) are reviewed in further parallel batches.
- **Minimum useful result:** an independent record per dossier with verdict per claim, source row beside it, a coverage table and a landing statement. **Met** for the three.
- **GO action:** prazosin and ethyl pyruvate can be marked "independently reviewed, 2026-12-04, no failed claim" for the claims listed REPRODUCES, with the limits above attached; lonafarnib only as "reviewed at open-text and public-data depth; one citation unsupported as read (13/25); final-text, supplement, PK and panel-level rows not reached". Continue with the remaining dossiers in batches of three with the coverage target explicit; order the lonafarnib-type (journal-hosted final text, supplement-dependent, closed route) dossiers by their number of unreachable sources, not by perceived fragility of the verdict.
- **NO-GO consequence:** none of the three enters the founder page; the records remain the review baseline for the next batch.
- **Inconclusive use:** 9 of the thirty are now reviewed (ADV-469 three, this batch three, ADV-470 three in flight), chosen by relevance, fragility and class, not at random; "0 failed carried numbers across 57 groups here and 40 groups in ADV-469" is not a rate for the thirty, and the lonafarnib sentence (claim 17) shows a citation-support failure can exist without any numerical failure. Use it to size the next batch (this one needed about one window of 120 turns), not to waive review.

## Next command

For the ADV host: assign the next batch of three from the remaining dossiers (not chosen here: magnesium L-threonate, glucosamine sulfate, trofinetide, dapagliflozin, trihexyphenidyl, vinpocetine, tizanidine, tramiprosate, trigonelline, mefenamic acid and the others on the thirty list), or ask SCI to complete the unreached part of lonafarnib (PK supplement, EMA report, final Hernandez text, the supplement of the progeria trial) as one bounded increment.


Dated correction (ADV host, 2026-12-05, from ADV-479; the text above is kept): claim 17 (lonafarnib "13/25" not found in the open main text of PMC3478615) is RETRACTED as a retrieval defect: the PMC efetch XML of that PDF-only record had no body element; the sentence is in the main text (Results, Pharmacodynamics) and is supported as worded. Retrieval rule: an efetch record without a body element is abstract-only; its zero-hit negatives are re-read by ADV-483.
