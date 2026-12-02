# Discovery-loop pilot: record at close of cases A and B (ADV, 2026-12-02)

Plan and rules: `PILOT_MINIMUM_PLAN_20261201.md`, `PILOT_PREREGISTRATION_20261201.md`. Not medical advice. Two cases, one reduced replay not run. This is a record, not a score.

## Outcomes against the five success criteria
| # | Criterion | Result |
|---|---|---|
| 1 | A and B each reach a stated outcome, name the decision or state of knowledge changed, and select the next activity from existing rows by a stated reason | **Met.** A (RS-R6, ADV-357): reasoned negative for the extraction route; one hit relabelled non-specific or untested (Ldh has no Wwox-intact arm); a stale blocker corrected; next activity named (RP-023 design-only page). B (DIS-38, ADV-361): reasoned negative, trigger not fired, entry does not reopen; next activity "none from this case". |
| 2 | B is correct: no artificial positive | **Met.** Independent query design (not ADV's), every in-window hit opened, a blind second reader (14 strings of its own) reached the same line; ADV's search-level screen of 2026-12-01 was confirmed, no screening error. One side correction: PMID 43115778 (the DIS-39 exclusion candidate) is lung and macrophage at abstract level, so DIS-39 could re-enter a later control pool. |
| 3 | Operational dependencies are listed; none introduced by the new text | **Met.** See autonomy log. |
| 4 | If A finds nothing: diagnosis | **Given by SCI:** capability and case (no public resource pairs a Wwox-deficient phenotype with a perturbation library); not an absence of opportunity, because the missing fly arm is a real but wet-laboratory item, feasibility unconfirmed. |
| 5 | Cost recorded within cap | **Met** (below), with the unit caveat. |

Both SCI windows stated whether the loop's own rules helped. B: the default PARKED state and "no favourable result quota" made the negative easier; the three-checks bullet made it harder in a useful way (full-text pass, delegate, instrument check) and surfaced PAPER 017 and census row 10 that a search-level screen missed; the invitation to always name a next action is a pressure to resist; no rule text needs changing.

## Cost (measured with `session_model_census.py`, weights 1 / 1.25 / 0.1 / 5)
| Case | Own window (weighted tokens) | Delegate (harness-reported tokens, not weighted) |
|---|---|---|
| A (ADV-357) | about 1.25 million (56 turns, peak context 212k) | none |
| B (ADV-361) | about 0.85 million (57 turns) | 67,177 (blind second reader) |
| Total | about 2.1 million | 67,177 |
The provisional cap of about 23 units is ADV's estimate; if a unit is a million weighted tokens (unconfirmed, the operator has not given the quota percentage) the pilot used about 9 percent of it. The MDT_15/16/17/19/20 and Q230P windows measured 2.3 to 2.5 million each by the same formula and are outside the pilot.

## Two efficiencies, kept apart
- **Verification efficiency:** B bought one independent confirmation of a negative (blind reader agreed, no error found, one source-premise correction) for about 0.9 million; A confirmed three predictions and corrected one stale premise for about 1.25 million.
- **Discovery efficiency:** A: no new target and no suppressor; one concrete discriminating step named (the missing Wwox-intact arm) and one row narrowed. B: none by design. Neither case produced a new target; stated as a result of two cases, not as a rate.

## Autonomy log (operator messages 2026-12-01 to 2026-12-02)
| Message | Nature | Changed a scientific decision? |
|---|---|---|
| Approval of the five documentary changes; pilot plan and cap approval | Contribution (decision and priority); the launch approval was a gate the pilot's own plan required | No |
| MDT_15, Q230P proteostasis report, MDT_19, MDT_20, CellGemma | Contributions (new reports and a capability) | Yes, in the sense of new cases and rows RP-055 to RP-059 |
| (none) | Operational: unblock, reactivate, route or advance ordinary work | The operator sent none |
Operational dependencies revealed, none of them human: (1) **ADV** launched each SCI successor, asked the old window to release, and ran the mandate rebind by hand (about three tool rounds per window, nine windows in two days); a race showed once (B reported NEVER_BOUND before the rebind landed); (2) **context limit** of the SCI windows (200 to 313k) forced a successor each time (classed local); (3) one **resource** item: paywalled or challenge-blocked full texts (PMIDs 19465938, 15126504, 30846615) wait for the operator. Two classifier or safeguard stops were recorded and not worked around.

## Limits of this pilot, stated
Two cases cannot show a rate. A was drawn by a preregistered rule that ADV amended after seeing the first draw (disclosed, Amendments 2 and 3); both cases were still routed to SCI by an ADV assignment, so the pilot shows autonomous cycle completion inside a window and autonomous choice of the next activity, not autonomous routing of the window itself. The second increment of A passed the continuation test but is **not run**: the named step is a wet-laboratory arm, a design page for it has low value while no laboratory is available, and the capacity goes to a computational question instead (RP-056). Reduced replay (component C) not run.

## What the lean MDT assignments (ADV-359, ADV-360) add to the same question
The operator's aim is to hand over a report without explaining how to analyse it. In both lean cases the assignment supplied only the file path, the sha256, the contamination rule and, for ADV-360, two held facts; the recipe carried everything else. Each window found a step the recipe did not name (open the held claim of the anchor paper first; compare model inputs with the anchor paper's printed means) and both are now one clause in the existing bullets. A hand-over now needs about five lines of assignment.
