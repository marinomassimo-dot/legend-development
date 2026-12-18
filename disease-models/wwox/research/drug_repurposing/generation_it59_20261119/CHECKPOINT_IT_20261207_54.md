# CHECKPOINT IT 54 — 2026-12-07 (context about 256k; successor needed)

Session d1b29e0f (it_54), bound 2026-12-07, rebound by ADV (record `a5e9319ae`). Translation worktree `/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206` (branch `worktree-it47-g01-it52q01-20261206`, local head `552a87943`; its `safe_push` is the operator's item: never run it). Start from checkpoints 53 and this one. The recall cron `b08bda2f` dies with this window: recreate only if CronList shows none with the `[IT59-RECALL ORCH-ROADMAP-IT59-20261119]` mark.

## Landed on main this window (last publish `54e16468f`, gate PASS)
* CLAIM 017/020 evidence edges (8 pairs, blind reader, verifier correction); candidate `CC-20261207-ORCHESTRATOR-IT54-CLAIM017-01` NOT applied (open point: "slower development" wording).
* RP-042 re-check: nothing new public; next 2026-12-21. Owed after the translation lands: repair "no recombination check" in `view/i18n/content_source.json` (AES 1.019 Methods name a histological deletion check, no result).
* Portfolio audit (`brainstorm_20261116/it_portfolio_front_20261207/`); IT-D of RP-048 is HELD by ADV (a safeguard stopped my first step; not retried).

## OPEN ORDER (ADV, 2026-12-07): apply the `CURRENT` convention
Adopted by ADV: the `opportunity` field opens with `CURRENT <date> (<id>): <latest decision>.`, replaced by whoever appends a dated note. Apply now to the 16 rows whose newest note lies beyond 3,000 characters (11 beyond 7,500 first): `RP-040, 054, 024, 017, 033, 005, 045, 046, 037, 018, 038, 019, 008, 026, 039, 049`. Each sentence a faithful one-line statement of that row's newest dated decision, not a new reading. Do NOT touch `updated_utc`. Add the one-line convention to `roadmap_current.md` Standing method. After the edit run `test_strategic_advisor`, `test_scientific_graph`, `test_debt_report`, `test_structured_data_integrity`; one independent sonnet/medium check (old and new row plus the rule) that no sentence adds or changes a claim. A refusal by a gate or classifier: record it, do not work around.

Done for it: consumers checked. `strategic_advisor.py` prints `opportunity` whole and only tests it non-empty; `scientific_graph_sources.py` line 281 uses it as the node title (changes by itself, no rebuilt file); `debt_report.py` and `consumer_count.py` do not read it by name; the portfolio is not a view input. Not done: the sentences.

## Pitfalls met
* "Newest decision" is not computable by date regex: my header-date pattern matched `updated_utc` cells and a deploy line, and the 12-05/12-06 dates inside old notes are plan dates. The counts depend on the definition (28/16/11, 34/16/11, 33/18/15 beyond 1,000/3,000/7,500; the 16-row set differs by 4 rows between variants: RP-015, 031, 043 enter, RP-039 leaves). Plan: a producer (sonnet/medium) reads each row's last notes and returns id | date | actor | sentence | source offset | verbatim 80-character start; an independent reader checks; apply by a script that prepends only to `opportunity`.
* Start a Monitor for `push.done` only after `rm -f` of the old file, or it reports the previous push.
* New markdown with a relative path is checked by `scripts/test_fresh_clone_reader_journey.py`: resolve links from the file's folder before pushing.
* In an isolated worktree, git in compound form is refused: use plain `git -C`.
* Task worktree for rows: `/home/desktop/.claude/jobs/d1b29e0f/tmp/wt-it54` (branch `task-it54-claim017-20261207`); a successor should make a new one off `development/main`.

## Owed after the translation branch lands (operator's push)
INV-07 `next_test` clause; receipts `receipt_staging/it50/FTR-20261207-26523646-01.json`, then `it51/FTR-20261207-PPR1259441-01.json`, then `-PPR1047580-02.json`; apply the candidates for CLAIM 028, 022, 017/020 through `batch_commit.py` if ADV still wants them; the view repair above.

## Standing
ADV-286 C1 re-check 2026-12-12; RP-043 next 2026-12-21; "Statement causale" stays Italian.
