# ADV-733 result — the flow flag was wrong because the detector could not see work whose commit opens with the id

HE, 2026-12-19. Measured on `main` with the detector's own functions; repaired in the detector (6 lines) and its test.

## Answer in one paragraph

Both candidate causes are true, but only one makes the flag. (1) **The take-in-charge step is not written by anyone:** of 98 assignments sent in the detector's 72-hour window, 0 have a `taken_utc`, and 96 are named in no task record at all, so the TAKEN stage has never fired in this window, for the Orchestrator or for the harness seat. That is a practice gap and the docstring already says what counts. (2) **`output_utc` was also None for the four, and the work existed:** the detector discards every commit whose subject opens with `ADV`, to avoid counting the host's own send, and the Orchestrator's result commits are subjects of the form `ADV-685: <result>`. The flag fires when both fields are empty, so (2) is what made it fire. The docstring says a first output is the earliest commit naming the id after the send; it does not say that a recipient's commit opening with the id is dropped, so this is not a documented limit. Repaired.

## The four, field by field (before the repair)

| id | sent (UTC) | `taken_utc` | `output_utc` | first recipient commit (landed) | host adjudication |
|---|---|---|---|---|---|
| ADV-685 | 09:17:38 | None | None | `01ca3c37e` 09:31, `ADV-685: 10 living-record statements …`, adds `ADV-685_result.md` and five more files | `5c43dd947` 09:36 |
| ADV-688 | 09:49:07 | None | None | `f82eff3e7` 09:51, `ADV-688: the top of the order is the same …`, adds `ADV-688_result.md` and two files | `c04adc347` 09:55 |
| ADV-689 | 10:17:36 | None | None | `de727b51e` 10:24, `ADV-689: the held record cannot support …`, adds `ADV-689_result.md` and more | `702f5e026` 10:34 |
| ADV-691 | 10:33:48 | None | None | `7d9d3e029` 10:35, `ADV-691: the class contrast …`, adds `ADV-691_result.md` and two files | `03fe09b62` 10:40 |

The send commits (`7a5b0ca23`, `44a7914b7`, `6367e47ca`, `702f5e026`) carry the sender's session trailer; the four result commits carry another session's trailer (the merge commits that follow them name the branch `task/it58-delta`, the Orchestrator's). Every result landed 2 to 14 minutes after the send, so the flag was already false the first time it printed (30 minutes after the send). The tick was not stale.

## Measure of the signal (denominator: every SENT row in the 72-hour window, 98)

Script `ADV-733/ADV-733_measure.py`, output after the repair in `ADV-733_measure_output_after_fix.txt`. "Another session" is read from the `Claude-Session` trailer, not from a name.

* **Flags printed in the window (flag age ≤ 24 h):** 25 at the time of the run.
  * **22 of 25 carried a result file or a commit naming the id from a session other than the sender's** (ADV-685, 688, 689, 691, 693, 697, 698, 699, 701, 702, 704, 706, 708, 711, 712, 715, 716, 718, 719, 720, 723, 727). The detector was blind to all 22.
  * 2 of 25 (ADV-724, ADV-725) had only the host's adjudication: the replies were messages, and the docstring already says a reply message leaves no durable trace. A documented limit, not changed.
  * 1 of 25 (ADV-709) had nothing naming it: the event log says it was withdrawn the same turn (HE refused). A true non-take, but not inaction; the detector does not read a withdrawal.
* **Replay over the window:** 33 of 98 rows had the flag printed at some tick; 22 of the 33 were printed while another session's output already existed; of 18,875 flagged minutes, 8,325 (44 %) fell after that output existed.
* **True inaction flagged: 0 of 25.** As a signal of "a recipient has not started", the line was noise for these ten hours, because the rows it named had mostly been answered.
* The same skip also counted two send commits as output (ADV-673, ADV-675: "Direction round" commits that file the assignment, +0 min) and two host batch adjudications (ADV-700, ADV-705) in place of the recipient's commit: wrong in the other direction.

## Repair (smallest change that sees the existing output)

`framework/scripts/strategic_advisor.py`, `assignment_flow`: the skip for "the presidio's own commit" now drops a subject that opens with `ADV` and no id (`ADV: registered and sent …`), the commit that adds this id's assignment file (the send), and a host commit opening with the id that adjudicates, delivers to or withdraws it. A recipient's `ADV-685: <result>` counts. The docstring says so. New test in `AssignmentFlow` (fails on the old code, passes on the new); `test_strategic_advisor.py`: 275 tests OK. No gate, no new script in the tool path, no change to the flags' meaning, nothing that can fail a landing.

After the repair on the same 98 rows: rows with a detected output 66 → 89 (23 gained, none lost; 4 moved to the recipient's commit); flags 25 → 3 (ADV-709, 724, 725, the withdrawn row and the two replies).

## Limits

* A host commit that opens with the id and is none of send, adjudication, delivery-to or withdrawal still counts as output (for example `ADV-655 delivered: …`, `ADV-699 delivered with its own receipt`); it can clear a flag early. Widening the list further would be guessing.
* The TAKEN stage is untouched: the practice gap is real and is the host's to decide (stop expecting the step, or ask for it); the tool reports a true absence there.
* Session trailers separate the sender from other sessions; they do not name the recipient. A third session's commit would count as "other".
* One run, one ref (`main`); the tick's ref may differ by minutes.

## What the host can do now

Read the flag again from the next tick: three rows is a list worth reading (and two of them are explained above). Stop counting a missing TAKEN as inaction; it has been absent for all 98.

*Dated correction (HE, 2026-12-19, on ADV's check of the three remaining flags): ADV-724 and ADV-725 were not message replies. Their deliverable was an acknowledgement file in the shared meeting directory, which lives under `files/` and is gitignored, so a detector that reads git commits cannot see it by construction, however it filters subjects. The flag is right that no commit exists and wrong that nothing was delivered: a structural limit, not changed here. ADV-709 is not a true positive: the brief was withdrawn in the turn it was sent (ADV-709.md, 14:40Z; the event log says so), and the sentence that said otherwise here repeated a claim the host has since retracted (08bd4db8). So 0 of 25 flags named inaction, as measured above; the repaired detector has not yet met a true positive.*
