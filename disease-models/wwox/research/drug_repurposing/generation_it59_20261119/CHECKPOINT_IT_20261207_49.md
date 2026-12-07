# CHECKPOINT IT 49 — 2026-12-07 (translation closed on the branch; successor needed for context)

**Worktree / branch:** `/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206`, `worktree-it47-g01-it52q01-20261206`. Session a51ac7e6 (IT 49). Landing of this branch is the operator's (classifier refused `safe_push` earlier): never run it for this branch. The branch exists only on this machine.

## State
- Branch holds the whole translation, `main` merged at `ee3169001`. After the merge: publication gate PASS, lint PASS, the 29 landing suites green.
- Full `run_release_regressions.py` ran on `67b795921`: two reds were translation-caused (sealed DisMech Phase-2 baseline, re-sealed rev.22) and four cases also fail on a clean copy of `main` (3 in `test_repurposing_view.py`, 1 in `test_ranking_it8.py`, the Italian heading). It was not re-run after later commits.
- Added since: `BATCH_20261206_024` (publication-gate fixes), `025` (last two prose fragments, `Reasoning chain` key), pathograph regenerated, RP-043 and ADV-286 C1 notes.
- Final count: `.../it_adv566_20261206/english_translation_20261206/ITALIAN_COUNT_FINAL_20261207.md`.
- Privacy-sweep repair is on `main` (`ee3169001`, `BATCH_20261207_001`); HE told.

## Correction of checkpoint 48
2026-12-07: checkpoint 48 said `Statement causale` needs no alias and that renaming only adds 12 leads to the join. Wrong: it changes 14 lead queries (+10 / -19 terms, among them GRIN2A, NMDAR, DVL2). ADV: do not rename; reopen only when the join reads both spellings (Strategy Lead's confirmation, ADV's open request).

## Operator item
From the worktree, after `git fetch development main` and a merge if `main` moved:
`python3 framework/scripts/safe_push.py development main --expect-sha $(git rev-parse HEAD) --serialize --regenerate-derived`
Do not delete the worktree before it is landed.

## Next for the successor
1. ADV's request, not started: pick the next open IT-owned row of the generation queue, duplicate-checked by content, and tell ADV which row before starting; if none is executable, say so with the blocker. Mandate status on 2026-12-07: ALL_BLOCKED (2 steps).
2. ADV-286 C1: AES poster not retrievable on 2026-12-07; closes UNRESOLVED after 2026-12-12 (`adv286_prospective_hold_it_20261126/C1_LOOK_IT49_20261207.md`; sealed answers stay unopened).
3. RP-043: next re-check not before 2027-01-06.
4. Recall cron `fba08faa` dies with this window; recreate only if CronList shows none with the `[IT59-RECALL ORCH-ROADMAP-IT59-20261119]` mark.

## Pitfalls met
- `public_release_gate.py` was not part of the earlier checks and blocked the translated branch: run it after any translation batch.
- A dated note can itself trip the privacy rule ("two alleles ... together").
- The worktree guard refuses compound git commands; use script files. A scratch worktree under the job `tmp/` is allowed.
