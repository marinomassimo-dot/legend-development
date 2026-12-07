# CHECKPOINT IT 47 — 2026-12-07 (English translation of the repository)

**Branch / worktree:** `worktree-it47-g01-it52q01-20261206` in `/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206`; head = the commit that adds this file (parent `3ff738acd` = `BATCH_20261206_015`); 0 behind `development/main` at the last merge (`c1a38bebd`). Last batch `BATCH_20261206_015`, `last_lint_id LINT_20261206_BATCH_20261206_015`. Standing order (operator 2026-12-06 via ADV): whole repository in English; record-scoped only.

## Applied on the branch (all committed, checks green at each batch)
`BATCH_005`–`008` waves 1–3; `009` four dated corrections (DL-BIO-095 "parallel", DL-META-088, DL-METH-084, PAPER 061); `010`–`012` round 2 (waves 4, 2A, 2B); `013` 364 headings + 250 link anchors (map `english_translation_20261206/HEADING_MAP_20261207.json`); `014` 55 refused lines by exact match + 19 hand strings; `015` 140 Italian bold lead-ins no script reads (406 lines, map `KEYS_MAP_20261207.json`) + two assertions of `test_repurposing_join.py` that pinned translated text. `c09` was delivered but needs nothing: its 21 operations are all `OLD_ABSENT` (the claims were already translated).

## Open (first moves for the successor)
1. **Six stray quotations** that still quote Italian wording now translated (not committed on purpose; script `english_translation_20261206/tools/it_hand_quotes_20261207.py check|apply`): CLAIM 640 three italic quotes of `CLAIM 033`, therapeutic line ~191, discovery lines ~451 and ~646. Apply, then `BATCH_20261206_016` bookkeeping (candidate, two lines in `state_history.md`, `last_batch_commit_id`/`last_lint_id` via sed, `batch_queue.py --out ... --inputs-dirty-because`, `reading_state.py --check`, `coverage_report.py --check`, `test_batch_queue`, `growth_anchors check`, `legend_lint`, `fulltext_receipts verify`), commit with the trailer lines.
2. **Phase 2** (16 keys scripts read): request in `english_translation_20261206/IT-TO-STRATEGY-LEAD-FIELD-KEYS-20261207.md`; wait for the Strategy Lead's alias confirmation, then rename by record-scoped batches, one family at a time. Until then do not touch `Fonte, Fonti, Meccanismo, Priorità, Esperimento, Esperimento discriminante, Origine, Stato, Esito, Evidenza, Trasferibilità, Regola, Condizione di riapertura, Ultimo aggiornamento, Catena di ragionamento, Statement causale, Priorità rivista 2026-08-06`.
3. **Final count for ADV** (per state file, key-stripped, outside held chunks): claim 3, paper 4, therapeutic 1, discovery 11, queue 0 lines with an Italian function word; all are false alarms (tokens `IL-6`, `GLI1`, `Del Mare`, `c.1043del`) except the six quotations of item 1. Held-chunk residue: paper ~62, discovery ~158, queue ~231 lines. Send ADV this after item 1.
4. **Release regressions** (`python3 scripts/run_release_regressions.py`) was started in the background and may not have finished (output in the old job tmp, not durable): rerun it before any landing and fix tests that pin Italian ledger text the way `test_repurposing_join.py` was fixed.
5. Merge `development/main` into the branch at each batch end.

## Held, never retried (safety classifier stops or no output; recorded in `english_translation_20261206/SAFETY_STOPS_TRANSLATION_20261206.md`)
Paper `p03`, `p04`; queue `q08`, `q11`, `q12`; discovery `d11`. ADV put the route question to the operator.

## Operator item
**Landing is blocked and is the operator's decision**: `safe_push` was refused by the classifier; not retried. Command for the operator after a fresh merge of `development/main`: `! python3 framework/scripts/safe_push.py development main --expect-sha $(git rev-parse HEAD) --serialize --regenerate-derived` (run from the worktree). Do not delete the worktree before it is landed.

## Tools and pitfalls
Tools in `english_translation_20261206/tools/` (`it_extract.py`, `it_validate.py` v3, `it_merge.py`, `it_ops_filter.py`, `it_headings_apply.py`, `it_held_apply.py`, `it_keys_apply.py`, `it_hand_quotes_20261207.py`; several read scratch files from the old job tmp and need their inputs rebuilt). Never rerun `it_merge.py` on applied chunks (it overwrites repaired lines). Shared `files/coordination/` is not writable from the worktree. Worktree guard refuses compound shell commands and heredocs: use Write-created scripts.
