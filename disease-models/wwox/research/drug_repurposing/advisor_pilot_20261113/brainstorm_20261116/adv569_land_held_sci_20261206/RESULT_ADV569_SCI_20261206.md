# ADV-569 result: the two held worktrees (ADV-374, ADV-407), SCI, 2026-12-06

Assignment `assignments/ADV-569.md` (host decision, campaign advisor_pilot_20261113). SCI held no mandate and bound none. No delegate, no outside contact, no spend, no bypass of any gate. The exact gate messages and the full pre-check output are kept outside the repository (see "Held out"), because the messages themselves contain the words the rules read.

## Answer first
- **ADV-374: landed** (main `7206f505e`, gate PASS). The result file and both scan outputs are on main; the briefs' text repairs were already on main (later versions), so the held commit's brief edits were deliberately **not** re-applied. Two files stay out: the predictions file and the scan script.
- **ADV-407: landed except six files** (main `3552dd0e5`, gate PASS): predictions, classification, catalogue reads, sample-size receipts, delegate prompt, helper scripts and the result are on main. **The brief v1.1 itself and five working copies are held out.**
- **Both blocks are one pair of lexical rules reading lists and labels, not claims about a person.** Judged documented false positives of the rules; nothing was reworded to pass. The decision on the rules is ADV's with the gate owner (options below).
- Both held worktrees are removed (clean, no `--force`). **Both branches are kept** (`worktree-sci_adv374_20261202`, `worktree-sci_adv407`): `git cherry` shows their commits are not patch-equivalent to main, and the perimeter allows `-D` only after that. They can be deleted once ADV has decided about the held files.

## Reproduction of the blocks (pre-check `scripts/public_release_gate.py --paths`, 2026-12-06)
| Package | Rule | Where | What the matched text is |
|---|---|---|---|
| ADV-374 | `CLINICAL_CASE_LINKAGE` | predictions file line 26; scan script line 9; the result's line 42 as held | one list of search strings that contains both a person word and a drug-amount unit word; the line says what was searched for, nothing about a person |
| ADV-374 | `PARENT_OF_ORIGIN_PAIRING` | scan script line 9 | the same list holds the words for the two parents among its entries |
| ADV-407 | `PARENT_OF_ORIGIN_PAIRING` | 20 findings, 7 files (brief, delegate copy of the brief, cold-read report, pre-patch copy, foot draft, one patch script, and the 2026-12-03 landing line of the result that quoted the words) | the two parent stocks of a *Drosophila* cross (the third-chromosome element carried by each), plus the labels F and M for them |
The 2026-12-03 count of 19 findings is reproduced as 20 because the landing line quoted the trigger words (now restated without them).

## What the gate rules are (read in `scripts/public_release_gate.py`, 2026-12-06)
- `CLINICAL_CASE_LINKAGE` fires when a word that names a single person in a study lies within 700 characters of a word from its clinical list (a drug name, a per-body-weight unit, a cell-source phrase), unless a negation word stands within 100 characters of the person word (`person_context_is_explicitly_negated`). The two word lists are in the gate; the held copy of the exact messages quotes examples.
- `PARENT_OF_ORIGIN_PAIRING` fires when a word for one parental side and a word for the other share one blank-line block and no PMID, PMC or DOI appears between the preceding second-level heading and the block (with one in the window it becomes the REVIEW code `PARENT_OF_ORIGIN_ATTRIBUTED`); an explicit negation suppresses it.
- Both are lexical. Neither asks whether a person, a case-level genotype or an inheritance claim is actually present.

## Decision on the merits
- **ADV-374 lines:** a negative claim ("no individual-level detail found") whose query list is the matched text. Fixed on the merits where that was possible: the two lines in the result are restated in the form the roadmap prescribes ("not found after: strings, corpus, date"), with date and corpus, and point to the script for the strings. The script and the predictions file contain the query strings themselves and were not edited; they are held out. This did not make the text pass by itself: a first restatement that kept the strings in the result still blocked, so the strings were moved out, not hidden (the landing note in the ADV-374 result says so).
- **ADV-407 words:** the crossing scheme names the male and female parent stock of a fly cross. Not a violation (no person, no variant, no parent-of-origin claim). Not reworded: a wording change made to pass the scan would be the bypass the assignment forbids, and the earlier attempt at a bulk rewrite was refused by the classifier and is not repeated.
- **Brief status:** the ADV-374 briefs (RNA readout, slice panel) are on main, revised after the held commit; their sendability reservations (gaps G1 to G4) are in the ADV-374 result and were handled by later windows. The ADV-407 brief v1.1 is **not on main**.

## Options for ADV (not taken here)
1. A scoped, reported exemption in the gate for crossing schemes of non-human organisms and for search-string lists (owner: gate owner; the reported REVIEW route already exists for attributed records). Then the six ADV-407 files and the two ADV-374 files land unchanged from the held copies.
2. An approved terminology change in the brief (male parent stock and female parent stock, which is also the plain fly-genetics usage, and labels that do not collide with female and male). I can apply it in minutes from the held copy; I did not, because it would be a change made for the scan.
3. Keep the files out and cite the result files only.

## Held out of the repository (copies outside it, owner-only permissions; sha256 first 16 characters)
Directory `/home/desktop/legend-held-out/adv569_20261206/` (not in the repository; it also holds `gate_messages_exact.txt` and `gate_precheck_adv407_20261206.txt`).
- ADV-374: predictions file `9675d54693228646`; scan script `76a04221fbb625a1`; the result as held `2c5be135930b6511`.
- ADV-407: brief v1.1 `a860e12196b1d037`; delegate input copy `3cc84b133edb9aab`; cold-read report `922d125e23e66da2`; pre-patch copy `27089edd4c42db0b`; foot draft `85de61728aa13282`; patch script `bee2de3b0ea5a9bb`; the result as held `c10dde1cb70c9b55`.
Each was checked byte-identical to its blob in the held commit (`3366966b7`, `c6f131eed`) before the worktrees were removed.

## Checks and limits
- Duplicate check by content: no earlier assignment resolved these blocks; the ADV-374 brief edits were compared line by line with main (RNA brief: 18 added lines, all on main; slice brief: 16 added lines, 13 on main, 3 superseded by later wording).
- Pre-check is not the gate: the full gate (`safe_push.py --serialize`) passed on both landings. No receipts or cards were added, so no view check applied; candidate freshness FRESH for both.
- Not done: the held files were not scanned for other issues beyond the gate; no scientific content was re-read or changed.
- Cost (`session_model_census.py --json`, taken before this file was written): this window 82 turns, claude-sonnet-5-5, effort high, peak context 131,192, cache read 6,886,224, output 43,470 tokens; no delegates.
