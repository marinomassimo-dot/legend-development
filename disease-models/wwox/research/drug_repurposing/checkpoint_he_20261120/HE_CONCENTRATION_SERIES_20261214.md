# `CONCENTRATION_FIGURE` daily series, for ADV's BLOCK decision on or after 2026-12-14

From `scripts/public_release_gate.py` on `main`: figures = sum of the counts in the `CONCENTRATION_FIGURE` REVIEW
lines; lines = number of those lines. One point per day, appended here.

| date | figures | lines | main |
|---|---|---|---|
| 2026-12-07 | 10 | 4 | `f78157ece` |
| 2026-12-08 | 10 | 4 | `78b6a0b53` |
| 2026-12-09 | 10 | 4 | `0dfab6aaa` |
| 2026-12-10 | 10 | 4 | `34f13f222` |
| 2026-12-11 | 10 | 4 | `57cd484a8` |
| 2026-12-12 | 10 | 4 | `ef0d0b182` |
| 2026-12-13 | 10 | 4 | `efb8f54c3` |
| 2026-12-14 | 10 | 4 | `864dc73aa` |
| 2026-12-15 | **39** | **33** | `235a0c578` |
| 2026-12-15 (after the fix) | 10 | 4 | `6bfb4bd55` |
| 2026-12-16 | 10 | 4 | `726d8184d` |
| 2026-12-17 | 10 | 4 | `585689255` |
| 2026-12-18 | 10 | 4 | `cc34cd0b9` |
| 2026-12-19 | 10 | 4 | `54bf1a414` |
| 2026-12-20 | 10 | 4 | `7cb1a2e8d` |
| 2026-12-21 | 10 | 4 | `0339e5421` |
| 2026-12-22 | 10 | 4 | `52de0a012` |

The four lines on 2026-12-10: `continuous_compounds/README.md` (card pyridoxamine, 2),
`view/research_reports/acetoacetate.json:15` (3), `view/shareable_package/index.html:476` (1) and `:542` (4).

## Week read-out for ADV's BLOCK decision (delivered 2026-12-14)

Eight daily points, 2026-12-07 to 2026-12-14: **10 figures in 4 lines on every day**, the same four lines, REVIEW only, no
BLOCK. The count did not move through several landings of generated pages and a rebuild of the shareable package
(2026-12-09). Nothing in the series asks for a change to the rule; the decision is ADV's.

## Movement on 2026-12-15 (reported to ADV the same day)

The count moved from 10 figures in 4 lines to **39 in 33**. The 29 new lines are 29 compound cards of the Compound Analyses section as it is built: the
"Mouse cortical RNA" detail of each card (renderer `cortical_rna_detail`, from the Codex-loop commit that also added the "RNA in context" link, 1c7f17780 or the
commits around it) prints the in-vitro screening concentration beside the compound name. Same four earlier lines unchanged. REVIEW only, no BLOCK; it is the
kind of figure the repository rule excludes (ADV-568 removed such figures from 34 cards on 2026-12-06). Corrected the same day on ADV's go (`6bfb4bd55`): the rendered line no longer prints the concentration and time, a test passes every cortical_rna/rna_context card through the gate's pattern, and the gate count is back to 10 figures in 4 lines.

## Branch hygiene, 2026-12-10

`branch_hygiene.py`: 25 HE branches already contained in `main` deleted with `git branch -d`. Left in place: branches
of other actors, including `worktree-sci-adv592` (2 commits not on `main`) and the 70-commit IT translation branch.

## Branch hygiene, 2026-12-17

`branch_hygiene.py` (base `development/main`): 79 LAND_OVERDUE (67 `codex/*`, 9 `task/*`, 3 other), 102 DELETE_READY (63 `codex/*`, 32 `task/*`), 3 checked-out worktree branches, no HE branch left. Nothing deleted this week: the Codex lane is paused and its branches are review-only for HE, the `task/*` ones belong to other actors, and free disk is 57 GB (above the 50 GB attention line), so no cleanup is due. The largest scratch is a 27 GB verification clone under `/tmp` (from 2026-12-15) that HE did not create.
