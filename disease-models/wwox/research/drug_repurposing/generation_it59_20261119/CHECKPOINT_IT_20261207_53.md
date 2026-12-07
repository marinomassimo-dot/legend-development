# CHECKPOINT IT 53 — 2026-12-07 (context ~220k; successor needed)

**Worktree / branch:** `/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206`, `worktree-it47-g01-it52q01-20261206` (holds BATCH_005-025 of the English translation, unlanded; its `safe_push` is the operator's item: never run it, never work around the classifier refusal). Session c511061b (it_53), bound at 2026-12-07T16:08Z; the recall cron `9da6d2b9` dies with this window (recreate only if CronList shows none with the `[IT59-RECALL ...]` mark). Start from checkpoints 50, 52 and this file.

## Done this window (all on `main`, gate PASS, small branch `task-it53-claim028-20261207` in `/home/desktop/.claude/jobs/c511061b/tmp/wt-it53`, last publish `4803efd5d`)
- Row CLAIM 028 (`it_claim028_20261207/`): rule fixed first; 5 clean groups + 1 partial (PAPER 102) vs threshold 3; independent second reader applied; candidate `CC-20261207-ORCHESTRATOR-IT53-CLAIM028-01` NOT applied.
- Row CLAIM 022 (`it_claim022_20261207/`): one family read at results depth (PAPER 020, homozygous p.Arg264Ter fetus); ADV decision: not narrowed, flag kept; Valduga 2015 (PMID 25716914, no PMCID) as abstract-level second family and revival trigger (a results-depth read by an open route or a supplied text); `CORPUS P216` never identified; candidate `CC-20261207-ORCHESTRATOR-IT53-CLAIM022-01` NOT applied.
- Both candidates wait for `BATCH_COMMIT` until the translation branch lands; a second reader on W6 (the Valduga abstract sentence) was not run (IT compared it with the PubMed abstract only).

## State
Mandate `ALL_BLOCKED` (ADV assignment; ADV-286 C1 closes UNRESOLVED 2026-12-12). Next-pass lead, not started and not proposed: claim blocks with no parsed `PAPER`/`PMID` in their Source line — `CLAIM 003, 006, 008, 014, 015, 019, 020` (status `consolidated baseline`); first check whether that is a parser artefact (Source line written another way) before proposing a row. Duplicate-check against `RP-050` (ADV updates it) and the 2026-11-28 corroboration batch.

## Owed after the translation branch lands (operator's push)
1. INV-07 `next_test` dated clause, regenerate ranking and views (`pdk_protein_it50_20261207/consumer_delta.md` row 4).
2. `fulltext_receipts.py record` in order: `receipt_staging/it50/FTR-20261207-26523646-01.json`, then `receipt_staging/it51/FTR-20261207-PPR1259441-01.json`, then `-PPR1047580-02.json`.
3. Apply the two claim candidates above through `batch_commit.py` (record-scoped operations) if ADV still wants them.

## Pitfalls met
- The shell cwd resets to the shared checkout after every call: use absolute paths or `cd` into the task worktree in the same command; git in the task worktree via `git -C`.
- A script that asserts before writing leaves nothing changed while a following `git commit` can still run on other staged files: check `git show --stat`.
- The receipt `status --pmid` must be run from the worktree that holds the ledger; from another cwd it returns zero receipts.
- Delegates: list sources by held-file path; a reader that opens only the listed files cannot read `delegation_budget.md` (a harmless refusal); public PMC and Europe PMC answered with a challenge page and 403 for one paper: recorded, not retried.
