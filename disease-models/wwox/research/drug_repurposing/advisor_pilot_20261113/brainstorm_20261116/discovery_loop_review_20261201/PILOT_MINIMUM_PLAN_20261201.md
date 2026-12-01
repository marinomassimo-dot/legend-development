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
| A. Prospective case | one bounded SCI increment, then one more only if the stop line below is not reached | discovery loop on a question nobody knows the answer to |
| B. Negative control | one bounded increment | recognises the absence of a supported opportunity, without a forced positive |
| C. Reduced replay (declared contaminated) | one delegate, one report input only (the MDT_11 file), procedure check | that the written intake recipe reproduces the header fields and labels; it does not test discovery |
| D. Autonomy log reading | ADV only, no agent | operational dependencies and interventions, over the last 14 days and during A and B |

## Case selection fixed before any dossier is opened (committed first)
- **A (prospective):** candidates = rows of `open_questions_map.tsv` with status open, `executable_zero_spend` yes,
  `claimed_by` empty and not written by ADV in the last 7 days. The case is the row whose `sha256("pilot-20261201|" + qid)`
  is lowest. Neither ADV nor SCI chooses it. If the drawn row is not executable, the next lowest is taken and the skip is
  recorded with its reason.
- **B (negative control):** candidates = dismissal-ledger entries whose `REVIVAL_TRIGGER` ADV has checked and found NOT
  fired, listed and committed first; drawn by the same hash rule. Success = the loop states, with sources, that the
  trigger has not fired and does not reopen. A confirmed reopening here would be an error to diagnose, not a discovery.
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
- **Cap:** the whole pilot uses at most 3 bounded SCI increments and 2 delegate dispatches, one active at a time, and
  not more census units than ONE day of the 28 November baseline (233 units/day). To be re-set when the operator gives
  the 24 h quota percentage; until then it is a provisional cap.
- **Stop** if: the cap is reached; or two consecutive bounded increments of one case change no decision, no state of
  knowledge and establish no reasoned negative; or a new standing component is needed; or the load exceeds current
  limits. Stopping with a diagnosis is a valid pilot outcome.

## Not in the pilot
No re-run of the MDT reports, no new row except where a result itself justifies a portfolio place, no new tool,
registry, channel or rotation mechanism, no contact with SCI_CODEX or outside parties.
