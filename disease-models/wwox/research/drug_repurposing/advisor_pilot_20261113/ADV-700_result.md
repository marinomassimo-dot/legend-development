# ADV-700 — the 22 REVIEW flags of the landing b34f13972, compared one by one

Orchestrator, 2026-12-19. Question: for each flag, is the flagged text present in the pre-batch file, or new? Answer: **none is new; nothing comes out; nothing was weakened, silenced or allowlisted.**

## Method (two independent routes, both on the same pair of commits: pre-batch e9f3c459a, post-batch b34f13972)
1. **Whole-gate comparison.** `git archive` of each commit into its own directory; `public_release_gate.py --skip-clean-clone --no-cache` run on each (no `.git` in either export, so the same footing for both; both exit 0). Population: **all 292 REVIEW findings on each tree**, which contains the 22 on the landing's added lines. Compared by code and file, with message and line.
2. **Text actually added.** A word-level diff of the 11 flagged files between the two commits (the 10 regenerated view pages, the shareable package page, and the manifest `PMID33916893.json`), then the gate's own `CONCENTRATION_FIGURE` pattern and a person-noun and allele-word list run on only the added words.

## Result
* **Route 1:** 292 findings before, 292 after; 277 distinct (code, file) pairs each side; **0 pairs only before, 0 only after.** 275 of the 277 pairs identical in line and message, including every concentration count. The two that differ are line shifts only, with the same finding: `framework/state/state_history.md` (first line 29 to 31, secondary lines 207 and 226 to 209 and 228; the batch scope lines were added above) and `ranking_it8_p9_20261029/ranking.json` (secondary lines 17043 and 17430 to 17048 and 17435).
* **Route 2:** added text per page 1,793 to 2,388 characters (shareable package page 1,797; the manifest line 426): **0 concentration-pattern matches, 0 person nouns, 0 allele words** in any of the 11. The added words are the KDPMID source string, the E03 sentence, the card-derived lists naming PMID 36537114, and regenerated input hashes.
* The earlier line-542 comparison of the shareable package (the same 6 concentration matches before and after) is one instance of this.

## What this does and does not show
Shows: no flag of the 22 is on text this batch wrote; the flagged lines are whole-line flags on long regenerated lines and on one manifest line that held the flagged wording before I appended a note to it (`PMID33916893.json`, line 180: the existing description of the source paper's two sisters; my note on that line holds none).
Does not show: that the pre-existing flagged wording is acceptable. 292 REVIEW findings stand on the tree before and after; this batch neither added nor cleared one. The pre-existing manifest wording on line 180 is for ADV or the curator to judge; I did not touch it.
Limit: route 1 compares messages, so a new person noun inside an already-flagged line with an unchanged message would escape it; route 2 covers that case for the 11 files by reading the added words themselves. A one-word collision in my first extraction (two pages shared a file name) was caught and the shareable package redone alone.
