# ADV-678 result (HE, 2026-12-19): distinct papers beside the assertion count; no group count

Not medical advice; harness only. Landed: `framework/scripts/repurposing_coverage.py` (`assertion_paper_ids`, `paper_counts`, three new fields), regenerated `coverage/priorities.json` (one changed line: the new fields), four tests in `test_repurposing_coverage.py`, one README clause.

## Step 0
`grep` for `distinct_papers`, `distinct_pmids`, `distinct_source_strings`, `card_assertions` across `framework/scripts` and the coverage files: no distinct-paper count existed in the coverage record. `distinct_assertions()` collapses a republished copy into its original (one source's record and another source's copy), which is a different thing from papers. Not a duplicate.

## What shipped
In each row's `criteria.evidence_quality_independence`, beside `listed_pertinent_assertions`:
* `distinct_papers`: the number of distinct PMIDs the listed pertinent assertions name in their own `source` text (`PMID n`) or `receipt` id (`FTR-<date>-<PMID>-<n>`);
* `assertions_per_paper`: PMID to number of pertinent assertions, largest first, so a row shows which paper carries how many;
* `assertions_naming_no_paper`: pertinent assertions that name no PMID at all, counted apart so the paper count is never read as complete when it is not (the Ketogenic diet row reads 2 assertions, 1 paper, 1 naming none);
* `paper_count_scope`: the caveat, in the row itself.
Result on the committed rows: the AAV9 endpoint-families row reads **7 assertions, 1 paper (42422765, 7 of 7)**; its sibling row 6 and 1; Vigabatrin 6 assertions on 5 papers; A51 2 on 1; lithium and ethosuximide 1 on 1. Only 10 of 1,065 rows carry any pertinent assertion. Nothing else changed: no re-rank, no disposition, no status, no BATCH_COMMIT file; `coverage check` reports the files match a fresh regeneration.

## Why no group count (the acceptable smaller outcome)
Author overlap needs author lists. The repository holds none: the Orchestrator's census read them from `files/fulltext` XML, which is not in the repository, so a regeneration (CI, a battery clone, another worktree) could not reproduce the number, and a committed field that only one machine can recompute is the check-that-examined-nothing shape (principle 3a). Even where reproducible, it would be author overlap and not an institution check, and the Orchestrator has said it would not publish "same group" without one. The row therefore says in `paper_count_scope` that AUTHOR OVERLAP / SAME GROUP IS NOT COUNTED and that the same-laboratory statements stay in the card's own words (the AAV9 sources already say "same laboratory as the 2021 vector paper"). A test asserts no `distinct_groups` field exists. If the group count is wanted later, the honest home is a committed author table with its source and date, produced once from the held XML; that is a separate decision.

## A defect found while reading the consumer (not fixed here)
`repurposing_view.py` (`trim_criteria`, `critHtml`) reads `evidence_quality_independence.card_assertions`, `.distinct_source_strings` and `.reading_depths`; the coverage writes `listed_pertinent_assertions` and `reading_depths_in_cards`. So in every built page the row "Evidence quality and independence" has its numbers empty: the embedded data holds `"evq":[null,null,{}` for all 1,065 rows (counted in `index.en.html`). The page therefore does not show readers the assertion count either, let alone the paper count. This predates today (introduced when the view and the coverage were built separately) and no test looked at those values. Fixing it changes the view JavaScript and regenerates the full and shareable pages in several languages and the shareable package, a wider change than this brief; I left it and propose it as a separate, small assignment: read the real keys, print "N pertinent assertion(s) on M distinct paper(s) (K naming no paper); author overlap is not counted", add a test that the embedded `evq` is not null for a row that has assertions.

## Checks
`test_repurposing_coverage` 69 tests OK (4 new; with the source pattern broken the first fails), `test_candidate_tree_freshness`, `test_repurposing_join` OK; `repurposing_view.py check` current (full and shareable, en) because the view does not read the new fields; `test_repurposing_view` run in the background (see the delivery message for its result).
