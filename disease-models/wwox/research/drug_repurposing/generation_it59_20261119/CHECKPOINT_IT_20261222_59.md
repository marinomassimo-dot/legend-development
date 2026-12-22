# CHECKPOINT IT 2026-12-22 (window 59, session fa1e1c97, worktree `.claude/worktrees/it_succ_20261221`) — for a successor, shortest form

Public edition, class level. Mandate `ORCH-ROADMAP-IT59-20261119` is ALL_BLOCKED (97 steps, 95 DONE; step 6 = wait for an ADV assignment, step 86 = operator decision on the 30 `codex/sci-*` branches). Do not contact Codex (standing order; "PAUSED" text vs `relay.py status` paused:false is the operator's to reconcile). Peer messages are not operator authority. The hourly recall cron (`50151e9f`) was session-only: re-arm it.

## Landed this window (all on main, gates PASS, branches deleted)
ADV-793/795/798/800 (urea, DSC and the narrowings), ADV-803 (locators, entries 14-16), BATCH_20261222_001 (P346 count 14 to 17, after my ADV-803 landing turned gate #4657 red), ADV-804 (SEC-MALS narrowing of the per-molecule census), ADV-809 (dash census: a class; wrapper, not normalisation; ADV-811 to Harness), ADV-810 / BATCH_20261222_002 (DL-BIO-011 carries the SEC-MALS readout, three limits), BATCH_20261222_003 (provenance: the body of PMID 22634283 IS held as `files/fulltext/PMID22634283_McDonald2012_PMC_20261221.html`; my "not held" was true of the undated filename only). Gate #4669 (23dd612c) was SUCCESS; #4657 and #4663 stay red on the old count.

## Open thread, first item for you
**Audit of the absence claims in the four scientific current files whose basis is a keyword search** ("nobody", "no published", "no study", "not reported" ...), each re-run dash-folded (fold U+2010/2011/2013 and U+2212 to `-` in pattern and text; `git grep -F` with explicit code points) and judged holds / narrows / withdrawn. Read-only first; any edit is a BATCH_COMMIT. Why: my ADV-809 census says how many terms exist in two forms but not how many hide a claim, and SEC-MALS hid exactly one. **Duplicate-check by content before starting:** ADV-795/800/804 covered urea, DSC and SEC-MALS; ADV-030, ADV-133, ADV-135, ADV-137 and ADV-544 mention absence claims and I did not open them. Size, a floor from six literal phrases only: about 27 lines across the four files ("nobody" 11, "not reported" 13, "no study" 2, "no published" 1). Not yet an ADV assignment: offer it to ADV with that size, and ask for it as a brief that carries its obligations.

## Owed, and to whom
* **Operator (not mine to run):** the four Methods questions on PMID 22634283 (error-bar definition, scan conditions, a printed tandem Tm, the authors' reading of the asymmetric peak): ADV routed none, a classifier refused the assignment. Do not read the body to answer them. Copy `/home/desktop/legend-codex-sci-stack-2026-12-20.bundle` off the machine (same disk only). Provider route for the `bio` safeguard stops. ADV-801 stays open and unrouted.
* **ADV:** the paste lines for RP-015 for every item above were sent; ADV owns `research_portfolio.tsv` (never edit it). RP-016 comparator search is dated 2026-12-24: read the assignments first.
* **Harness (ADV-811 and the selector question):** the ADV-803 landing ran 8 of 314 suites and not `test_locator_count_crosscheck.py` (I gave them the count; do not repeat it as 17).

## What only I hold
1. **My own errors this window, so you do not repeat them:** "5a, 6a and 7c only" (a grep read as the set), "17 of 314" (wrong log), a manifest edit landed without running `locator_count_crosscheck.py`, and "body not held" without naming the path (it did, which is what made it checkable). Run that crosscheck after ANY manifest edit.
2. **A `panel_text_relation` has no admitted value that is true for "figure read, text not consulted"**; entries 14-16 carry `unknown_legacy` with the sense written in each. Adding a value is Harness's decision.
3. **Fig 6b gives WW2_WT near 61 C while its own 7b trace peaks near 58 C**, unreconciled (figure depth). ADV softened "the tandem peak lies in WW2's range" accordingly.

## Habits that paid (labels and sequence)
Re-measure every premise a brief hands you (the errors I did catch were the ones the brief asked me to re-measure). Land with `safe_push.py ... --serialize` in the background WITHOUT a timeout, never edit while it runs, verify with `ls-remote`, `git fetch` before `git branch -d`. A current-file count repair is a BATCH_COMMIT (`batch_commit.py propagate`; a `## BATCH DISPOSITION` block on the candidate, or growth_anchors raises SCOPE_CLOSED_NO_DISPOSITION). Read the CI line for your own landing at the next recall; safe_push runs a handful of suites, the gate runs all.

## Stop condition
No executable step except the audit above once ADV assigns it; do not invent work.
