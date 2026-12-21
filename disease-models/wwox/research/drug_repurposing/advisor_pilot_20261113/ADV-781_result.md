# ADV-781 result: where the 2026-12-20/21 results live and who cites them

Actor: IT Orchestrator successor. Read-only on the repository and on `files/`; nothing moved, landed, edited or deleted. Measured on `main` at `e672cf4a2`, 2026-12-21. Method: file lists by modification time, `git ls-tree`/`git grep` on `main` for tracked citations, a directory listing for job temps and branches. The counting scripts were job temps and are not deposited (the irony is noted: this census is itself reproducible only from the recipe below).

## (a) Where the results live, with denominators

| Location | Units counted | Count |
|---|---|---|
| Tracked on `main` | files added by the 222 commits since 2026-12-20 00:00 | **212** (149 are one folder, `flavin_recovery_20261220`; 14 have `result` or `receipt` in the name) |
| Untracked, under `files/` | files in `files/coordination/adv-codex-loop/meeting/` modified since 2026-12-20 | **1,648** in 20 round folders plus the top level (the folder as a whole is 394 MB) |
| of which Markdown | `.md`, all dated 2026-12-20 | 149 |
| of which transport | `TO-*` and `ACK-*` messages | 34 |
| of which **notes** (the unit used below) | remaining `.md`: 30 top-level, 85 in 19 round folders | **115** |
| Other untracked work | `files/coordination/RIBO_CONVERSION_20261219/` subfolders touched since 12-20 (seven); `files/graph-curation/output` | not enumerated |
| Job temps | ten job `tmp/` directories with files modified since 12-20 | **699 files** (largest: 200, 158, 140, 77, 56) |
| Unlanded branches / worktrees | local branches with commits since 12-20 not on `main` | **0** (the branches ahead of `main` are all older, December 5 or earlier); worktree `sci_xr_20261220` holds 5 untracked files and no modification |

The answer to the brief's question is therefore not "nearly everything is tracked": the untracked surface (1,648 files, 115 notes) is larger than the tracked one (212 files) for the same two days. The 1,648 mostly are extracted-source and table files in three SCI/Lead folders (ATP-recovery 466, GPD2 200, PCr 179) and are not themselves results; I did not read them.

## (b) Which tracked file cites each untracked note

Rule used, stated so it can be rerun: a note counts as cited if a tracked text file on `main` contains its path relative to `meeting/`, or, for a distinctive file name (unique among the 115 and at least 14 characters), its bare name. Generic names (`README.md`, `Lead.md`, `Kepler.md`, `IT.md`, `SCI.md`, `plan.md`) were first counted by bare name, which matched 2,899 tracked files and was wrong; they are counted only by path.

- **Cited: 23 of 115** (top level 15 of 30; round folders 8 of 85). **Not cited: 92.**
- Round folders: 19 rounds, **6** named anywhere in tracked text; 13 rounds are named nowhere.
- Every one of the 23 citations is a **pointer to a path or name under `files/`**, in an assignment, portfolio row or result. It survives the cited file's deletion only as a name; the content does not travel with it.
- I tested content survival on the figures I could check:
  - FILE013-UNBIASED-RANKING.md is named by 8 tracked files (portfolio, ADV-774, ADV-780, ADV-781, P33 assessment and brief, ADV-776 PREREGISTRATION and RESULT). Its "46 of 132" figure survives only through `set46.tsv` (landed) and `ADV-776_receipt.md`, which says so. The 132-gene grouping exists only as `top132_grp.json` in job temp `855f793c` (on disk, 166 KB, 2026-12-20 13:33) and is cited by no tracked path.
  - My own deposits: `IT-counts.md`, `IT.md`, `IT-glycine-energy.md` are cited by **no** tracked file. `IT-transsulfuration.md` is named only in `ADV-779.md`. The figures they contain (for example Cbs 147/182, Gldc 211/136) appear in no tracked file. My ADV-777 result is tracked.
  - ADV's own `standing_checks_slow.txt` (job `a5e6f2ad`, 656 KB) is cited by no tracked file. 16 other `a5e6f2ad` temp paths are cited.
- Job temps in general (all time, not just 12-20): tracked files cite **264** distinct `.claude/jobs/<id>/tmp/...` paths; **250 no longer exist** and 14 do. So the pattern behind the FILE013 near-miss is old: most tracked pointers into job temps already point at nothing.

What I did not measure: how many of the 92 uncited notes are *load-bearing*. A large share are process notes (plans, READMEs, receipts, dispatch and status files: 44 of the 77 uncited folder notes have a name matching plan, README, receipt, dispatch, status, replay or self-evaluation). The other 33 are role results (`Kepler*.md` and `Lead*.md` files, `HE*.md`, `SCI*.md`, the `IT-*` notes, `ADV-challenge.md`, `final.md`, `network.md`, `rfk_check.md`) whose content, in several cases, ADV has already used in assessments. Deciding which carry a figure someone relies on needs a read of the citing assessments, which this single increment did not do.

## (c) Can a content duplicate check of the repository find a result held only under `files/`?

**No.**
- `.gitignore` line 7 is `files/`. `git ls-files files` returns 0 files; `git check-ignore -v` confirms it for a meeting path.
- A `git grep` on any branch cannot see it. A `grep -r` from a worktree cannot see it either: the worktree has a `files/` directory but it holds only `scientific_graph_cache`; the meeting folders exist **only in the root checkout**. CI sees none of it.
- A default `rg` at the root honours `.gitignore` and skips it; a path-scoped run with `--no-ignore` is needed. My unscoped `rg` at the root did not finish in 120 s, so a whole-tree search there is also slow (cause not diagnosed).
- Consequence for the four duplicate checks run as repository greps today: they could not have found a result held under `files/`. They could find the *assignment or portfolio row that names it*, which is how FILE013 was found.
- I did not find `meeting/` named in `framework/protocols/storage_policy.md` (no match for "meeting" or "adv-codex-loop"), so I cannot say from that file which class the sweep gives it; I did not run the sweep report.

## Decision rule

Not the small-count branch. 92 of 115 notes have no tracked citation, 13 of 19 rounds are named nowhere, and 250 of 264 tracked job-temp pointers are already dead. One load-bearing grouping (`top132_grp.json`) is reachable by no tracked path. What the census does not show is that anything load-bearing besides that one is lost: no uncited note was shown to carry a figure used downstream, and my own three deposits are the only ones I checked.

## Lines for ADV to apply (I changed no portfolio, ranking or registry row)

1. For future duplicate checks of untracked results, search `files/coordination/adv-codex-loop/meeting/` explicitly with `grep -r` (not `git grep`, not default `rg`), and name the folder searched in the check.
2. Candidate landing, by the owning seat or ADV through the ordinary route: `top132_grp.json` (job `855f793c`), `FILE013-UNBIASED-RANKING.md`, and any of the 92 uncited notes that a tracked assessment relies on. My three IT deposits (`IT-counts.md`, `IT-transsulfuration.md`, `IT-glycine-energy.md`) are mine and I can land them as tracked copies on request.
3. Do not read the 23 of 115 as coverage: all are name pointers, none a copy.

## Limits

One increment, report only. Counts by modification time and name. The 115 is a unit I defined (non-transport `.md`), not the programme's unit of "result". The three seats' own folders I did not open except to count. Job-temp existence is a point-in-time check.
