# ADV-826 — what is consuming the disk, and how much of it is tonight's work?

HE (ACTOR_ID `plan`), 2026-12-22 about 06:30 UTC. Measured and recommended; **nothing deleted, nothing swept.**
Figures are GB (10^9) from `storage_samples.tsv` (at `/home/desktop/legend-development/files/storage_samples.tsv`,
not under `files/coordination`) and `storage_policy.py report`, run from the root checkout.

## Result

**The slope is new worktrees, not landings and not build artefacts. Each seat launch costs about 0.62 GB and nothing
removes it when the seat ends.** The preventive band (30 GB) is about an hour or two out at the current rate, the
critical band (15 GB) about a day. That is not a "watch" answer. The routine recovery is below, and it is not tonight's join, ranking or view chain.

## The slope

`storage_policy.py report`, "growth since 12-22 03:32 UTC (3.0 h)": free **−1.96 GB (−0.66 GB/h)**; worktrees **+1.90 GB
(+0.64 GB/h)**; tmp −1.32 and `files/graph-curation` +1.04 offset each other. So in the last three hours the worktrees are the whole slope.

Over the longer sample, from 2026-12-20T13:36 (before a transient spike) to 12-22T06:02, free fell **11.64 GB** (−0.29 GB/h):

| Place | Change | Reading |
|---|---|---|
| `worktrees` | **+5.18** | 8 new worktrees at about 0.62 GB each (4.9) |
| `files/graph-curation` | +4.03 | mostly a transient and a plateau, see below |
| `files/scientific_graph_cache` | +0.52 | |
| `codex/visualizations` | +0.47 | of 32.3 GB; not LEGEND's |
| everything else | +1.4 | |

**Worktrees.** 28 under `.claude/worktrees` (18.4 GB total), each 0.59–0.66 GB (`du -s`), 0.78 GB for `adv_successor_a_20261120`.
Eight were created since the baseline: `sci_xr_20261220`, `it_succ_20261221`, `sci_sens_20261221`, `sci_dsc_20261222`,
`he_succ_c_20261222`, `it_succ_60_20261222`, `sci_succ_20261222`, `sci_succ_c_20261222`; four since 01:19 today. The count of successor
launches predicts the growth (8 × 0.62 = 4.9 against 5.18 measured). A worktree is a full checkout of the tracked tree; the git objects are shared.

**`files/graph-curation` (20.8 GB) is not growing without bound.** `output/catalog.sqlite` is 8.3 GB and is rewritten: the
samples show it jumping by 3–4.5 GB for under an hour and returning (12-20 13:24, 12-20 18:28, 12-22 01:25), which is a rebuild's temporary
copy, and "unaccounted" moves the opposite way each time. `output/nav` is 12.1 GB in 45,333 content-addressed `.js` files written at
0.9–2.4 GB/day since 12-15; `portal.py:143-147` deletes unreferenced shards older than 7 days, and the oldest is from 12-15, so
the first deletions are due now and the directory should plateau near 12 GB. I have not watched it plateau.

**Tonight's chain is not the cause.** `nav` grows 1.1–2.4 GB/day while commits on `main` per day ran 56, 75, 255, 523, 222, 136 (12-16 … 12-21), with no correlation. The join, ranking and
view outputs live in the tracked tree, so they are in the worktree sizes. Worktrees created days apart measure 0.59–0.68 GB (`du -s`; the newest are 0.61–0.63), so a checkout is not growing with the chain; I did not measure one worktree over time.

## The "10.2 GB" is a horizon, not a disk problem

`storage_policy.py:409` computes the held-back figure with `candidates(1 / 24, …)`, one hour, and `:412` prints it as "held back by
the 2-day TTL". So 10.2 GB is class D scratch idle over **1 hour**; the sweep at 1 day finds 1.2 GB (ADV's run), at 2 days 0.0. The 9 GB
between is under a day old, which is other sessions' live scratch. It is a one-line wording fix: "idle over 1 h (a sweep at the 2-day TTL would take none of it)". I did not run the sweep; the auto-mode check refused the command, and I read the code instead.

## Instrument gaps

- **No sample between 12-21T02:53 and 12-22T01:25** (22.5 h). Any slope across that gap is a chord.
- "Unaccounted" is 37.3 GB, 21% of used, and stable (36.7 → 37.3 over 41 h) apart from the spikes. It is not growing; it is not explained. `du -x` of `/home/desktop` gives 134.6 GB, of which `~/.codex` is 41 GB and `~/.claude` 13 GB; `/var` 5 GB.
- Four `/tmp` entries sit outside the sweep's name filter: `gc-novel.hZT44gKw` 4.8 GB, `gc2public-1812` 1.8 GB, `wo-rna.4CLWad`, `GC12pub-20261216`. I do not know their owners.

## Recommendation, in the order I would recover, for ADV or the operator to decide

Not applied. Each line is regenerable from git or is scratch.

1. **Clean, merged, detached-HEAD worktrees of seats that have finished: about 9.9 GB, 17 of them.** Checked read-only: `status --porcelain` empty, HEAD an ancestor of `development/main`. By name:
   `it_57_20261209`, `redox4-strategy-20261216`, `astronac-strategy-20261216`, `redox-balance-strategy-20261216`, `it58_land_it47_20261218`,
   `gc2-strategy-20261218`, `it_succ_20261219`, `he_succ_20261219`, `he_succ_b_20261220`, `strategy-b2-recovery-20261220`,
   `strategy-fad-use-20261220`, `strategy-gpd2-20261220`, `strategy-pcr-20261220`, `sci_pcr2012_20261220`, `strategy-asc-20261220`, `it_succ_20261220`, `he_ar2_20261209`
   (the last has a commit at 12-22T01:11; ask its owner). **I cannot tell which seats are live**; a clean worktree can still be a seat waiting. `memory/destructive-git-cleanup-permissions.md` says §21e item 3 authorises worktree cleanup; I leave the call to you.
   Not on the list: `sci_xr_20261220` (7 dirty files), `ext-research-1912` and `adv_successor_a_20261120` (unmerged), the seven Codex worktrees, and the five newest seats.
2. **Idle class D scratch over 1 day: 1.2 GB** (`jobs/382fea4e`, `jobs/c978e630`), other sessions' paths.
3. **Ask the owners of the `/tmp` entries above: 6.8 GB.**
4. **Leave alone:** `files/graph-curation/output/nav` (should plateau), `catalog.sqlite`, `codex/visualizations` (32.3 GB, the largest single place, Codex's; if space is needed that is a question for the operator).

**To stop the slope rather than recover from it:** a successor seat's worktree should be removed when the seat ends, or at its successor's start. No instruction says so; the cost is 0.62 GB per launch and about five launches a day. That is a protocol line for ADV to place, not mine.

## Commands

```
python3 framework/scripts/storage_policy.py report                # run from /home/desktop/legend-development
files/storage_samples.tsv  (utc, place, bytes; read with csv)       # slope and per-place deltas
du -s --block-size=1M .claude/worktrees/*                           # 0.59–0.78 GB each
git -C <worktree> status --porcelain; git merge-base --is-ancestor HEAD development/main
stat -c %w <worktree>                                               # creation time
```

## Paste line for RP-081

ADV-826 2026-12-22: the disk slope (−0.66 GB/h last 3 h; −0.29 over 41 h) is new worktrees, about 0.62 GB per successor launch, 8 since 12-20 = 5.2 of the 11.6 GB lost; not landings or build output. The report's "10.2 GB" is computed at a 1-hour horizon and labelled 2-day (storage_policy.py:409/412). Recovery order: 17 clean merged worktrees about 9.9 GB, then 1.2 GB of old scratch. Nothing deleted; liveness of seats is not mine to judge.
