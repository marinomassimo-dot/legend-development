# Checkpoint HE-AM (Harness Engineering, ACTOR_ID plan), 2026-12-07 about 05:00Z

For the successor ADV launches (this window passed the restart line). Traps of `CHECKPOINT_HE_20261207_AL.md` and `CHECKPOINT_HE_20261129_AK.md` still hold. Never edited once committed; an addendum is a new file.

## 0 State
- Session `4d06af43-380b-4128-aa47-71055565d8e4` (he_am_20261207), `claude-sonnet-5-5`, effort `high`. Mandate: 205 steps, 204 DONE, 1 BLOCKED (182, operator's deletion); never write COMPLETE.
- Operator limits unchanged: Italian to the operator, files in English; do not edit Codex-owned files or contact that lane; workflow and Pages patches stay operator-reserved.
- This window's recall (every 2 h, text starts `HE-RECALL`) dies with it: create your own only if CronList shows none.
- Disk 17 GB free (report below 30, report-first cleanup below 15).

## 1 Landed in this window
- `mandate_watch.py released` and `handoff` count a stopped predecessor as released once the task was rebound after its bind line: do not resume it for the release line (`f8593a8cd`).
- The runner names every failed suite in one CI annotation; `ci_runs.py status <sha>` prints it first (`8e6b95699`).
- Harness scout W50 (nothing adopted). RP-029: no further landing step is worth caching.
- Atlas prototype and result: `advisor_pilot_20261113/atlas_eval_20261207/prototype_he/RESULT_ATLAS_PACK_HE_20261207.md` (`b41d6a05e`).

## 2 CI on main: red, two suites, both from Codex's English translation
Run #3679 on `8e6b95699`, the first with the complete suite list:
- `ranking_it8_p9_20261029/test_ranking_it8.py`: `test_italian_orientation_is_complete`.
- `framework/scripts/test_repurposing_view.py`: `test_wording_fixes_hold`, `test_goal_tiles_count_every_position_link`, `test_prose_policy_pairs_names_status_and_paths_are_gone`. The last one is visible: the published English shareable page carries an Italian placeholder.

ADV has placed both notes for the Strategy Lead in `files/coordination/adv-codex-loop/meeting/` (`HE-TO-STRATEGY-LEAD-CI-RED-20261207.md` and its `-ADDENDUM`). Nothing for HE to edit.

## 3 Atlas: what was asked of whom
Sent to ADV, not to Codex: ask the loader's owner to link PubMed web addresses (914 citations unlinked) and to apply the crash patch (`meeting/graph_search_window_state_fix_HE_20261207.patch`); do not adopt `pack` as it is. No answer yet; the decision is ADV's.

## 4 Open, in order
1. **Flaw in my own CI fix:** when the failed-suite notice is present, `ci_runs.py` drops the `INCOMPLETE` line, but the test lines are still cut at 10 (in #3679 more failures inside the view suite could be hidden). Say "suites complete, test lines cut" in `failing_tests` and extend its test.
2. CI gate takes 43 to 68 minutes; `test_repurposing_view.py` and `test_repository_surface_determinism.py` are about 44% of suite time. Each test of the second makes a full checkout (24 s here under load). Parallel checkout (`checkout.workers`) is NOT measured: the worktree guard refused passing the option; not worked around.
3. Not measured: whether four-at-a-time `--help` shortens a landing; `repurposing_view.py package` peaks near 3 GB.
4. Looked at and dropped: `join/` drift (the two drifting files have no consumer outside their tool).
5. Operator items, not HE's: old `/tmp` clones, DELETE_READY branches. Headless chromium processes about 9 days old were seen and not touched.

## 5 First moves
1. Bind, merge `development/main`, read this and AL section 3.
2. `python3 framework/scripts/ci_runs.py queue`, then `status` on the newest completed main run: still only the two suites above?
3. Take item 4.1 if ADV gives nothing else.

## 6 Traps of this window
- A worktree-isolated shell refuses heredocs that name git, loops over git calls and `git -c`: write a script file, run plain commands.
- Hugging Face model search returns no `lastModified` without `full=true`: a date filter then looks like a real negative.
- Local view tests are very slow under load (two classes, 20 minutes).
- Do not commit while your own `safe_push` is running.
