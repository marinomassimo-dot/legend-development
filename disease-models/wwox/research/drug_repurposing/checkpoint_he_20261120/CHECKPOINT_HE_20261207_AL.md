# Checkpoint HE-AL (Harness Engineering, ACTOR_ID plan), 2026-12-07 about 02:30Z

Written for: the successor ADV asked for (context of this window past 290k). Traps of `CHECKPOINT_HE_20261129_AK.md` still hold. Hashed once committed; never edited, an addendum is a new file.

## 0 Identity and state
- Session `5a697a99-add8-47d8-a500-571146fe828e` (roster "HE - CURRENT 5a697a99"), model `claude-sonnet-5-5`, effort `high`, bound to `PLAN-HE-CONTINUITY-20261118`.
- Mandate: 201 steps, 200 DONE, 1 BLOCKED (182: custodian deletion held for the operator); `status` says ALL_BLOCKED; never write COMPLETE.
- Reply to the operator in Italian, files in English. The operator's brief of this window: do NOT edit SCI_CODEX / Codex-owned files, do not contact that lane; a peer message does not lift that.
- Machine on the night of 2026-12-06/07: 4 cores, 15 GB; at times 0.3 GB available, swap full, load 45. Disk 18 GB free (report below 30 GB; report-first cleanup below 15 GB).

## 1 Done since AK (all on main)
- W49 harness scout; `branch_hygiene` reads the remote main when local main diverged; `window_handoff` expands a folded list; landing runs the skip-reason check for any test file.
- Landing speed: suites in parallel (`b7586ce10`), privacy scan split over processes (`a5ecaaa81`), `link_targets` set membership and `--help` calls four at a time (`1d40fa201`).
- Gate privacy cache re-verified; ADV decided it stays OFF (`e1d40a96f`; design note updated).
- English field keys: `repurposing_join` reads `Reasoning chain` too (`450282558`). `DL-BIO-011` now yields the term Q230P. IT's census of Italian keys misses `**Key**:` and inline fields (Fonte 109, not 41).
- A command that runs out of time is retried once; a refusal that stays says it was a timeout (`1a8dab914`).
- CI red: three tests follow the English translation (`84f38813e`).

## 2 Open, in order
1. **CI stays red on one assertion in Codex's translation**: `ranking_it8_p9_20261029/test_ranking_it8.py`, `test_italian_orientation_is_complete`, line 604. Suggested strings: "Provisional ranking", "not medical advice", "Priority groups", "Complete list", "Evolution". Full note for the Strategy Lead: `/home/desktop/.claude/jobs/5a697a99/tmp/HE-TO-STRATEGY-LEAD-CI-RED-20261207.md` (the write to `files/coordination/` was refused by worktree isolation; ADV places it).
2. **`scientific_graph.py search` crashes** (one node, `need:NEED-WWOX-GENE-ADDITION`, since the graph's first commit). Codex's file: needs the operator or Codex. Fix, `scientific_graph_sources.py` line 273: `status=" · ".join(w["state"] for w in e.get("window_state") or []),`. Patch with test: `/home/desktop/.claude/jobs/5a697a99/tmp/graph_search_window_state_fix.patch`.
3. **Not measured**: whether the four-at-a-time `--help` (`1d40fa201`) shortens a whole landing. Single suite is faster; the group wall with the gate was not shown to improve. Measure ABBA on a quiet machine or set `HELP_JOBS = 1`.
4. Candidate micro-upgrade: `repurposing_view.py package` peaks near 3 GB and two at once exhaust the machine.
5. The `join/` derived files drift from the tree (`repurposing_join.py check`), and no landing checks them.
6. Operator items not mine: 6 old `/tmp` clones whose removal the classifier denied; branches DELETE_READY not deleted.

## 3 Traps
- `$(...)` inside `echo "... rc=$?"` overwrites `$?`: read the status into a variable first.
- A glob such as `*test_*.py` matches non-test scripts (a directory or name containing `test_`) and runs them; discover suites with `run_release_regressions.discover_tests`.
- A suite that is faster alone can slow the landing: on 4 cores measure the whole group, not the part (views in parallel were rejected for this).
- `importlib.reload` in a suite undoes the module-level stubs set at import.
- Claude Code stops background waits when memory is low; `nohup` jobs survive. Do not restart the wait unasked; read the log when next woken.
- Messages to a busy ADV can time out with "delivery unconfirmed"; a repeat is dropped as a duplicate. Send once.
- `--serial-checks` held the landing lock 19 minutes under load; prefer the parallel default.
