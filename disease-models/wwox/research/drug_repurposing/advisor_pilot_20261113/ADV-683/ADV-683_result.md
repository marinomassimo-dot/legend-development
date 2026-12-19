# ADV-683 result (HE, 2026-12-19): the backlog is measurable, it is seven of 485, and the counter already sees it

Not medical advice; harness only. **No code change, nothing applied, nothing re-ranked.** Numbers from `ADV-683_census.py` (this folder; output saved as `ADV-683_census_output.txt`, as of 2026-12-19 08:45Z), which reuses `growth_anchors.py`'s own classification and adds ages and class.

## Step 0: a census exists, and the premise "the counter does not see `CC-*`" is out of date
`growth_anchors.py` was revised on 2026-09-13 (`ORCH-GROWTH-ANCHORS-CC-DISCOVERY-20260913`): `CANDIDATE_STEM` now matches both `commit_candidate_*` and `CC-*`, and `python3 framework/scripts/growth_anchors.py measure` prints the real list under `candidate_backlog` (7 names today). The blind spot you were carrying was real in September (a queue of 27 read as 0) and has been closed for three months. What `measure` does not print is the total, the closure path, the ages and the class; the census adds those.

## The numbers
* `commit_candidates/` holds 487 `.md` files: **485 candidates** by stem and 2 notes that are not (`PROPOSAL-20260810-EVIDENCE-PAIR-RATCHET.md`, `PROPOSAL-20260826-LOCATOR-TO-CLAIM-PROPAGATION.md`). `staging/` (the other directory the counter reads) is empty in the primary and absent in a worktree, by design.
* **Applied (closed by the candidate's own record): 478.** 461 by a `## BATCH DISPOSITION` block whose last status closes it, 17 by the header `Status` naming the batch. **Closed only by a mention in the manifest: 0. Disposition blocks the parser cannot read: 0.**
* **Unapplied: 7** (1.4 %). **Two are MAJOR; five are not.**

| candidate | age (since first committed) | class | state |
|---|---|---|---|
| CC-20261120-ORCHESTRATOR-CLAIM035-S9-WORDING-01 | **29 d 6 h** | PART 1 MINOR, **PART 2 MAJOR** | 3 dispositions: Part 1 propagated 2026-11-20; Part 2 "stays proposed" 2026-11-24 and again 2026-12-18; reserved item for the operator |
| CC-20261120-ORCHESTRATOR-WM103-DOSE-WORDING-01 | **28 d 14 h** | PART 1 MINOR, **PART 2 MAJOR** | 3 dispositions, same pattern; reserved item for the operator |
| CC-20261125-ORCHESTRATOR-ADV238-P47T-TWO-ANIMALS-01 | 24 d 7 h | MINOR | 1 disposition: rows 1, 3, 4 applied by the card route, row 2 and the pointer lines remain |
| CC-20261125-ORCHESTRATOR-ADV280-281-WORDING-01 | 23 d 12 h | MINOR | no disposition block; header says "PROPOSED (stays queued)" |
| CC-20261219-ADV-TX003FAM3-01 | 3 h | ORDINARY | no lifecycle record yet |
| CC-20261219-ADV-CARDRECEIPT-01 | 1 h | ORDINARY | no lifecycle record yet |
| CC-20261219-ADV-KDPMID-01 | under 1 h | ORDINARY | no lifecycle record yet |

Age distribution of the unapplied: **four older than three weeks (23 to 29 days), three filed today.** None between 24 hours and 23 days: the queue is emptied by batches and then refilled, and what is left is the part that waits for a decision, not for a turn.

## What this means for the item you carry to the operator
"Two MAJOR unapplied commit candidates" is two **Part 2s**, both from 2026-11-20, **29 and 28 days old, each already re-deferred twice** (2026-11-24, 2026-12-18), each already half applied (their MINOR Part 1 propagated the day they were filed). The three candidates filed today are ORDINARY and are not MAJOR. The honest sentence is: *"seven of 485 candidates are open; two are MAJOR, both are the reserved second parts of 2026-11-20 and have waited 29 days for an operator decision, not for an integrator."* That is a small number and a precise one; the item is not weak, it is waiting for a decision that is the operator's.

## Is "applied" determinable? Yes, with a stated limit
It is determined by what the candidate itself records (a disposition block or a header status naming a batch), and the count fails closed (an unreadable block counts as pending; a mention in the manifest alone does not close). The limit: that is the **author's record of propagation, not a re-check that each operation reached the four current files**; that check is the lint's and the integrator's, and I did not run it. Candidates that carry no lifecycle record yet (the four) are counted pending by default, which is right today and would also be how a forgotten candidate looks, which is why the ages are printed beside them.

## Recommendation
Leave `growth_anchors.py` alone: the counter sees `CC-*`, fails closed, and its seven agrees with this census. If a number beside the operator item is wanted every time, quote `growth_anchors.py measure` (list) and, for ages and class, run this script; it is read-only and prints `staging/ present:` so an unreadable directory is never read as zero. I corrected my own stale memory note on this (it still said the counter was blind).
