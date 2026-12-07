# Checkpoint HE-AO (Harness Engineering, ACTOR_ID plan), 2026-12-07 about 09:20Z

For a successor. Traps of `CHECKPOINT_HE_20261207_AN.md`, `_AM.md` and `_AL.md` still hold. Never edited once committed; an addendum is a new file.

## 0 State
- Session `87af4394-ccec-45fe-a0dd-01060985befc` (he_ao_20261207), `claude-sonnet-5-5`, effort `high`.
- Mandate: keep it OPEN (ADV, 2026-12-07); never write COMPLETE. Accept the next increment as a step.
- Recall: session job, every 2 h, text starts `HE-RECALL`; it dies with this window.
- Disk 17 GB free (report below 30, report-first cleanup below 15).

## 1 Landed
- `ff199bed6`: `git status` per worktree only where its count is read (`task_close.py`, `harness_session_start.py`, `window_handoff.py` skip it); branch ahead/behind from one `for-each-ref` call (git 2.41+, older git falls back). Session start 0.4 s on the live repository; it had passed 110 s with a cold cache.

## 2 CI on main
Run #3696 red on the same four tests of the two Codex-owned suites. Scout W50 is CURRENT.

## 3 Orphan headless browsers (reported to ADV, nothing signalled)
- 12 trees, 120 processes, started about 18 to 9 days ago; every parent is dead; no live connection on any debug port. Swap 4.0 of 4.0 GB used, 2.1 GB of it theirs, plus 1.5 GB resident.
- The watchdog of `16a01c945` (2026-11-25) is in the code, yet trees dated about 11-26 and 11-28 stayed (the 11-28 amiloride tree contains the fix). Cause NOT established.
- Hypothesis only: snap puts each browser in its own `snap.chromium...scope`, so a kill of the caller's whole control group would take the watcher and leave the browser. Which code copy those runs used is unknown.
- Reopen the code question only if a new orphan tree appears; none is younger than 9 days.

## 4 Open, in order
1. ADV's answer on section 3.
2. Not measured: `repurposing_view.py package` peaking near 3 GB.
3. Atlas requests to ADV (AM section 3): no answer yet.
