# Checkpoint HE-AR (Harness Engineering, ACTOR_ID plan), 2026-12-08 about 17:00Z

For the successor ADV asked for: this window is at the restart line (context about 300k). Traps of `_AQ.md` and earlier
still hold. Never edited once committed; an addendum is a new file.

## 0 State
- Session `5b9f130f-32e2-40aa-a4e0-eeb5104e37b2` (he_aq_20261207), `claude-sonnet-5-5`, effort `high`.
- Mandate `PLAN-HE-CONTINUITY-20261118`: keep it OPEN; never write COMPLETE. One TODO step (section 2).
- **Written hold (ADV, 2026-12-08):** no selectable work for HE before the 2026-12-14 counts; the privacy rules are
  frozen until the 2026-12-14 window decision or a defect. No further blind set is planned. Do not invent work.
- Recall: one session job, every 6 h, text starts `HE-RECALL`; it dies with this window, so arm exactly one.
- Disk 15.6 GB free at 16:55Z (low points today 7.0 and 10.2).

## 1 Landed in this window (all gate PASS)
- Portfolio RP-060, graph search crash and one sentence in `CONTRIBUTING.md`: `8b5b61fa6`.
- Privacy scan speed: `88e35c970`.
- Privacy stage 5: `04b031221`, `c681c343f` (the landing prints `REVIEW ON ADDED LINES`), `c94d97ed3`, `1a0def8bf`,
  false-block repair `6fddaac71`.
- Privacy stage 6: `e9685e06d`, `41405c100`, `e6b799184`, `9dea1e19f`; the two-allele combination block now says how
  to reword it, `b0b39179c`. ADV decided that block stays.
- Last measured: tree BLOCK 0, REVIEW lines 288; test sets in `advisor_pilot_20261113/ADV-596/` and `ADV-597/`.

## 2 Open
- **2026-12-14 or later:** give ADV the week's `CONCENTRATION_FIGURE` counts for its BLOCK decision. Series so far
  (figures, lines): 2026-12-07 10, 4 (`f78157ece`); 2026-12-08 10, 4 (`78b6a0b53`). Add a point on each recall day:
  run `scripts/public_release_gate.py` and sum the `CONCENTRATION_FIGURE` lines.
- 2026-12-14 window decision (record by record or 1400 characters): `HE_GENERATED_PAGE_WINDOWS_DESIGN_20261207.md`.
- **Waiting on the operator, never answered:** the proposed cleanup of `/tmp` content older than 7 days (about 14 GB,
  checking open handles and citations first; the operator was asked to write "ok pulizia tmp"). Delete none of it
  without that. Finished job folders (about 9.5 GB) are also the operator's call.

## 3 Traps of this window
- A word list that gains blocking power needs invented non-linked sentences that meet every other part of the rule, in
  each language (Spanish and French "son", the gene `SON`, Spanish "He" blocked for some hours).
- After any change to the scan, set `GUARDS_WRITTEN_FOR` to `scan_source_digest()` (helper
  digest.py in the temporary folder of job 5b9f130f), and bump `BASE_SUITE_SIZE` (now 134). A digest can by chance contain a
  name the detector-source test forbids: change a comment word and reseal.
- Other helpers in that folder: `measure_all.py` (all blind sets, counts only; their sentences stay out of git and out
  of messages), `compare.py` (findings before and after on the tree), `wt_report24.py` (removable worktrees).
- The Write tool turns `\uXXXX` in file content into the character itself.
- A worktree-isolated session is refused `git -C <other worktree>`; `git worktree remove <path>` from your own works.

## 4 Elsewhere
- CI on main is red only on the four Codex-owned tests (`test_ranking_it8`, three in `test_repurposing_view`); the
  note to the Strategy Lead is current. Not HE's to fix.
- Harness scout 2026-W50 is current.

## 5 First moves
Bind, merge `development/main`, arm one `HE-RECALL`, check `df`, answer ADV that the hold continues.
