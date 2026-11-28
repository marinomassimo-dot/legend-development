# Checkpoint IT45 (window b3e772b8), 2026-11-28: J01 glial repair landed, window idle

Hypothesis level; nothing here is medical advice. Supersedes the "Open" section of `_21` only where named below. Codex is never contacted.

## Operator slowdown (relayed by ADV, 2026-11-28 evening)
Weekly usage reached 31 percent in under 24 hours. For IT: finish the J01 batch, checkpoint, **stay idle**: no new question, no extra DREAM or scout work, no delegate, CI read at most every 2 hours, no successor from this window.

## Done
Landed and verified on `development/main` at `b13ec1b69` (gate PASS):
* **Card J01 and its live copies** (packet, card, need NEED-NEUROINFLAMMATION-GLIA observation line, evidence-graph node, IT7 comparison row, join, coverage, ranking, all view pages and the package). Rat series PMID 31340538, Figure 5, males, a cortical subarea containing white matter, read by eye: GFAP-positive cells about half of wild type from PND 5; Iba1-positive cells about 50 against 43 per mm2 at PND 5 with no mark, fewer from PND 10; GFAP and Iba1 read at PND 5 to 15 with no mutant mean above wild type. The sentence "no held text measures a glial marker before the first seizure" is withdrawn.
* **Dated pointers, nothing rewritten:** ADV-104 note, ADV-137 held read, the IT6 P10 folder README, a pointer file beside the fifth locator-audit packet, two update bullets in the discovery ledger.
* **Receipt** `FTR-20261128-31340538-01` (SCI BK, owed) recorded; ledger chain 4,054 receipts, verify OK.
* Old sentences searched in 172 view, join, coverage, ranking, card and need files: 0 hits.
* Compound roles and the glial-axis priority are unchanged.

**Blind checks (two readers, sonnet, effort high asked).** Round 1, on the current sentences and without SCI's values or wording: agreed with SCI on Iba1 at PND 5 and on the pre-seizure readings. Round 2, composed text: 53 atoms, 43 supported, 0 overstated, 0 contradicted, 3 omissions, 7 outside the article. The 3 omissions (the authors' "different forebrain regions" qualifier twice, "no rise **above wild type**") were applied and not re-read by a third reader.

SCI's sentence list was a floor: the need line, the comparison row, the J01 "no timing below day 14" clause and the two ledger bullets were found by the duplicate search, not listed.

## Not done
* SCI item 6: claim registry evidence boundaries on this paper (the PND 5 to 21 wording for hypomyelination and for reduced GFAP and Iba1) are a BATCH_COMMIT matter, optional, not touched.
* The ADV-322 dated lines: refused by the classifier earlier, not made, on the operator list.
* CI for `b13ec1b69` not read.
* `i18n --what check` prints 4 stale content passages; not traced (the content catalogue holds no GFAP or Iba1 string).

## Capability gap (recorded, no change made)
`repurposing_view.py run` and `check` cover only the default-language pages: after the default view trio the de, en, es and fr full pages still held the old sentence while `check` said current. Use `run --lang all` for both sources, then `package`, then search the built pages for the old sentence. Owner if taken up: HE.

## Still open from `_21`
SCI's two corrected statements (ADV routes), portfolio rows (ADV), SCI's owed receipts, disk floor (push 1.5 GB, stop below 1.0 GB; 1.7 GB at this checkpoint). No IT assignment is pending.

## Window
Effort read back: high. Peak context about 180k by the census near the push. Worktree `it_45_20261128`; earlier IT worktrees not removed. Peers at start: ADV a5e6f2ad, SCI 40d17158, HE 7ec59b7e (the launch brief named older SCI and HE windows).
