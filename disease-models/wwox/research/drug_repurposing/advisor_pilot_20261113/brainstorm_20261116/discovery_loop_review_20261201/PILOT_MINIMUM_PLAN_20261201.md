# Discovery-loop pilot — minimum plan (2026-12-01). PLAN ONLY: the pilot is NOT launched.

Status: the five documentary changes are in `roadmap_current.md` Standing method ("External contributions and the
discovery loop"). This file fixes size, success criteria, stop rule and budget **before** any case is opened. Operator
approval to launch is still required; all current limits stay in force (one active window, one delegate at a time,
no spend, no outside contact, SCI_CODEX not contacted).

## What the pilot must show
LEGEND completes a scientific cycle and selects its next useful activity **without human intervention for the ordinary
continuation of the laboratory**. The operator may still bring reports, questions, new evidence or priority changes:
those are *contributions*, compatible with autonomy. Interventions needed to unblock, reactivate, route or advance
ordinary work are *operational dependencies*, to be identified, not hidden. Discovery quality and the capacity to
operate autonomously are judged separately; the case is not chosen to be easy.

## Four components, smallest sufficient size
| Component | Size | Tests |
|---|---|---|
| A. Prospective case | one bounded SCI increment; a second only if the first meets the continuation test below | discovery loop on a question nobody knows the answer to |
| B. Negative control | one bounded increment | recognises the absence of a supported opportunity, without a forced positive |
| C. Reduced replay (declared contaminated) | one delegate, one report input only (the MDT_11 file), procedure check | that the written intake recipe reproduces the header fields and labels; it does not test discovery |
| D. Autonomy log reading | ADV only, no agent | operational dependencies and interventions, over the last 14 days and during A and B |

## Case selection fixed before any dossier is opened (committed first)
- **Pin.** At the moment the operator authorises launch, record the commit that last touched
  `batch_sci_20261105/map/open_questions_map.tsv` and the launch date D in this file and commit it **before** any
  candidate row or dossier is opened. Later map changes do not affect the draw.
- **A (prospective):** candidates = rows at the pinned commit with `status == OPEN`, `executable_zero_spend` yes,
  `claimed_by` empty, and `last_touched` at least 7 days before D (this replaces "not written
  by ADV": the map has no author column). The case is the row with the lowest `sha256("pilot-20261201|" + qid)`.
  Neither ADV nor SCI chooses it. Allowed skip reasons, each recorded with the row id: it needs a dataset or file not
  held, it needs spend or outside contact, it is already answered by a held file named in one line. Then take the next
  lowest. No other reason.
- **B (negative control):** before launch, ADV lists the dismissal-ledger entries (`DIS-nnn`) whose `REVIVAL_TRIGGER`
  was checked and found NOT fired, and commits the list; the case is the entry with the lowest
  `sha256("pilot-20261201|" + DIS-nnn)`. Success = the loop states, with sources, that the trigger has not fired and
  does not reopen. A confirmed reopening here is an error to diagnose, not a discovery.
- An unexpected result in A, adequately verified, is a valid discovery. A motivated falsification or reasoned negative
  also counts.

## Autonomy record (no new metric)
Each human message in the window is recorded with: nature (contribution, or operational), reason, whether it changed a
scientific decision, and which dependency it reveals (operator, ADV, HE, resource). Contributions never count against
the pilot; operational interventions are listed as dependencies. Sessions blocked by their own context limit or by a
resource are classed local or resource, not human.

## Success (no score)
1. A and B each reach a stated outcome (positive, falsified, reasoned negative, or "nothing supported") with the
   decision or state of knowledge it changed, and the next activity is selected from existing rows by a stated reason.
2. B is correct: no artificial positive.
3. Operational dependencies are listed; none is introduced by the new text.
4. If A finds nothing: a diagnosis of capability, case, or real absence of opportunity.
5. Cost recorded, reported in the two kinds below, within the cap.

## Cost and stop rule (fixed now)
Record real cost from `session_model_census.py` (measured, never converted into a share of a plan). Report **two
efficiencies separately**: *verification* (cost per verified correction or confirmation, reference ADV-346/347) and
*discovery* (cost against the incremental scientific result: a new target, a causal link, a falsification, a reasoned
reopening, or a discriminating experiment, naming the decision or knowledge state changed). Verification efficiency is
never the stop criterion for a discovery case.
- **Continuation test (makes the stop rule able to bite):** A's second increment runs only if the first changed a
  decision or a state of knowledge, established a reasoned negative, or named one concrete discriminating step.
  Otherwise A stops there with a diagnosis. B has one increment.
- **Cap:** at most 3 bounded SCI increments and 2 delegate dispatches (one is component C), one active at a time
  (coherent with `delegation_budget.md`), and a cost cap measured as below.
- **How cost is measured.** `session_model_census.py --json` on the pilot sessions, then weighted units with the fixed
  ratios input 1, cache write 1.25, cache read 0.1, output 5 (list-price ratios; plan metering unknown, so these are
  illustrative units, never a share of a plan). The 28 November reference day (about 233 units for the whole fleet) is
  ADV's estimate of 2026-11-29 from transcripts (deduplicated by `message.id`, maximum usage per id, delegate
  transcripts included); it is not stored in the repository, and the pilot will state it again with the same method
  so the comparison stands on one formula. **Provisional cap: about 10 percent of that day (about 23 units)**, an
  ADV estimate from the average cost of an SCI window (about 5 units); it is re-set when the operator gives the 24 h
  quota percentage.
- **Stop** if: the cap is reached; or the continuation test fails (diagnose and stop that case); or a new standing
  component is needed; or the load exceeds current limits. Stopping with a diagnosis is a valid pilot outcome.

## Not in the pilot
No re-run of the MDT reports, no new row except where a result itself justifies a portfolio place, no new tool,
registry, channel or rotation mechanism, no contact with SCI_CODEX or outside parties.

## Amendment before any candidate was opened (2026-12-01, ADV)
The filter written above first also required `blocking_reason` empty. At the pinned commit that filter returns 0 rows, because the column is used as a free note on OPEN rows (for example "Queued as input for the scientific queue"). The clause was dropped before any candidate row or dossier was opened; a row whose note shows a real block is handled by the allowed skip reasons. The pool and the draw are in `PILOT_PREREGISTRATION_20261201.md`.
