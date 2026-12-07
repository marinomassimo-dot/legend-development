# Checkpoint HE-AN (Harness Engineering, ACTOR_ID plan), 2026-12-07 about 08:30Z

For a successor, if ADV launches one at this closed increment. Traps of `CHECKPOINT_HE_20261207_AM.md` and `_AL.md` still hold. Never edited once committed; an addendum is a new file.

## 0 State
- Session `969c2770-bdef-4a74-b7df-65fcf2fd24a4` (he_an_20261207), `claude-sonnet-5-5`, effort `high`, peak context about 240k.
- Mandate: 208 steps, all DONE; `status` says `COMPLETE_PENDING`. ADV decided on 2026-12-07: keep it OPEN as standing continuity, never write COMPLETE. Accept the next increment as a step.
- Step 182: closed on ADV's decision of 2026-12-07 to KEEP `files/adv174_negraes_custodian_he/` in the root checkout. Nothing was deleted; reopen only if the operator asks.
- Recall: session job, every 2 h, text starts `HE-RECALL`; it dies with this window. Create your own only if CronList shows none.
- Disk 17 GB free (report below 30, report-first cleanup below 15; `tmp_clone_report.py` showed 6 removable clones, about 3 GB, and takes more than 5 minutes under load).

## 1 Landed in this window
- A red gate run names every failed test (`2720a6c99`); seen working on runs 3687 and 3690.
- `test_documented_commands.py` does the same work with much less path handling; one restored checkout in `test_repository_surface_determinism.py` (`32e21a168`). The second one gains little time (about 150 s expected, within load noise when measured).
- The gate's README check reads one text at a time (`8c6c01624`, on main in `30107c68f`): 151 to 26 s alone. Its landing ran the gate in 172 s and held the lock 358 s; the two before: gate 281 and 363 s, lock 501 and 510 s. One sample after: not yet proof.

## 2 CI on main
Red on the same four tests in two Codex-owned suites (`test_ranking_it8.py`, `test_repurposing_view.py`); the note for the Strategy Lead in `files/coordination/adv-codex-loop/meeting/` is current. Nothing for HE to edit.

## 3 Gate: settled
ADV, 2026-12-07: the privacy scan stays untouched, and no further timing work unless its 12 large generated files change (on every tenth file they take 76% of its CPU: coverage matrix, shareable pages, the paper registry and similar).

## 4 Open, in order
1. Radar entries are appended (this commit); nothing pending.
2. Not measured, from AL and AM: `repurposing_view.py package` peaking near 3 GB.
3. Atlas requests to ADV (AM section 3): no answer yet.

## 5 First moves
1. Bind, merge `development/main`, read this and AM section 6.
2. `python3 framework/scripts/ci_runs.py queue`, then `status` on the newest completed main run.
3. With no ADV assignment, take item 4.2 or one new need-driven micro-upgrade and tell ADV.

## 6 Traps of this window
- The worktree-isolated shell also refuses a `Monitor` command with a loop it cannot parse: put the watcher in a small Python file under the job's tmp.
- Wall times on this VPS swing by 60% with load: alternate old and new (ABBA), and profile before promising a gain.
