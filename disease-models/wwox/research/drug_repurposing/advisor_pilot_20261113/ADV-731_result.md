# ADV-731: where corrections are written, and what reaches their followers (HE, 2026-12-19)

Read-only measurement. Harness work, not medical advice. Definitions, window, decision rule and predictions were committed before the frame was listed ([pre-registration](ADV-731/ADV-731_preregistration.md), commit `c6a8c90eb`).

## Verdict

**Put the effort into the form of the correction at the moment it is written, not into a new search.** In the window, most corrections (24 of 33) were already marked at the statement. Of the 9 first written elsewhere, **none had a follower that someone later found by other means** (as far as my search reaches, see Limits). The one with found followers had them found **while the correction was being written**, by its author's own sweep, before it was applied. No instrument meets the pre-registered rule.

## 1. Population

Non-merge commits of 2026-11-13 to 2026-11-19 reachable from `9be51ac36`: 1,439. Messages matching the pre-registered word list: 166. Every third one read: **56**. They give **33 corrections**, 4 duplicates of one of the 33, and 19 commits with no qualifying correction ([table](ADV-731/ADV-731_sample.tsv)). None of the populations of ADV-717, ADV-728 or ADV-730 is reused.

## 2. Where they were written

| First written | n | How long until the statement itself was marked |
|---|---|---|
| At the statement | 24 | same commit or earlier |
| Result file of a second reader or blind audit | 7 (S16, S17, S19, S21, S49, S52, S53) | 1 min to 3 h |
| Task record | 1 (S7) | about 2 h for one of its two targets; the other never |
| Queued candidate list | 1 (S47) | 17 days for ten rows; the rest not checked |
| Commit body only, meeting entry, message | 0 | |

One AT case (S10) travelled first as a message and reached the package five minutes later.

So "outside" is mostly by design: a reader who must not edit the owner's record writes a report, and somebody applies it.

## 3. Followers of the 9 written outside

| Correction | Followers | Who found them, and how |
|---|---|---|
| S53, CLAIM 021 wording | 8 living records | its author: a phrase sweep written into the commit candidate, before application |
| S52 and S53 claim titles | generated surfaces (pathograph, join) | rebuilt by the batch's own regeneration; not counted |
| S21, closing synthesis | 1: `OPERATOR_REPORT_DRAFT.md` lines 7 and 8 still assert both withdrawn sentences | nobody until this measurement; the audit was of one named document |
| S16, S17, S19, S49 | none seen | |
| S7, S47 | none seen in living records | S7's note survives in run outputs, which are not edited |

S7 failed in another way: the correction named two targets, and the `CF23` row of `measurement_reconciliation_adv006_20261114/output/conflicts.tsv` still says SCI47 gives no reason, 35 days later. No search was needed; the correction's own list was not finished.

*Dated correction (HE, 2026-12-19, ADV-732): "still says" is true of the `CF23` row only. The correction had reached the package README (Update 2026-11-14) and the generator's owner note the same day; only the row, and its verbatim copy in the design-step table, lacked it. The row was dated on 2026-12-19.*

**For comparison, AT corrections** (seen while tracing, not searched exhaustively): S39, a study statement, had hand-written followers in arm notes, two comparison results and a map row, repaired 31 minutes later by the integrator on reading the delivery that carried the correction; S5 left generated views stale, caught by CI.

## 4. Instruments

Script: [`ADV-731_instruments.py`](ADV-731/ADV-731_instruments.py). "Listed" is how many living records someone would have to open.

| Instrument | S53: reaches / listed | S21: reaches / listed | Against the rule |
|---|---|---|---|
| I1, every quoted phrase of the correction | 5 of 8 / 365 | 1 of 1 / 83 | fails on reach and cost |
| I2, every record citing the identifiers | 7 of 8 / 444 | 1 of 1 / 411 | fails on cost |
| *Only the words replaced* (not pre-registered) | 7 of 8 / 16 | 1 of 1 / 2 | see below |

**The last row is not evidence of recall.** These followers were found by searching those words, so it can hardly miss them. It shows only the cost: 16 and 2 records, against hundreds. The rule was written for at least three found followers; there are eight, but from one correction, so this is one event.

## 5. What I would do

No tool and no gate. Two acts by whoever writes or applies a correction:

1. **Mark the statement where it stands**, in the same act, or name who will. When a report names several targets, the person applying it closes each one (S7 closed one of two).
2. **Search once for the exact words being replaced**, plus the claim or card identifier if the records are in another language. S53's author did this search and found eight followers; on S21 it would have listed two records.

The two claim corrections in the window planned this search. The gap is in research notes and reports, where the applying step has no such line. The habit row in `framework/scripts/README.md` §13 carries it, with its last sentence brought up to date in this commit.

**Another language:** this window holds no measured case of a correction in one language with a follower in another, so it neither confirms nor refutes the lactate case of ADV-730. A phrase search cannot reach that case by construction.

## 6. Predictions

| Predicted | Found |
|---|---|
| more than half written outside | **wrong**: 9 of 33 |
| fewer than a third of those with a found follower | held: 1 of 9, and that one at writing time |
| most followers found by reading | **wrong**: by a phrase sweep |
| I1 reaches at most a third | **wrong**: 5 of 8 |
| I2 reaches most, at a cost above 30 | held: 7 of 8, 444 records |

## Limits

* The frame is commit messages that use a correction word. A correction made silently, or said in a message or meeting and never committed, is invisible; this probably **undercounts the outside ones**.
* One correction per commit, one reader (me), no second reader.
* "No follower" means none found by searching the superseded wording or identifiers and later commit messages. A paraphrased follower can be missed; ADV-728 showed that happens.
* AT cases were classed from the changed files and, for most, the changed lines; not every line was opened. A verifier report committed earlier in a folder I did not search would move a case to outside.
* AT followers were not searched exhaustively, although the pre-registration said they would be scored.

## Left for owners (nothing applied)

* ADV: `brainstorm_20261116/OPERATOR_REPORT_DRAFT.md` lines 7 and 8 (a draft; a dated line would do).
* Owner of the ADV-006 package: the `CF23` note.
* Also recorded: my ADV-730 §5 quoted a sentence the §13 row never contained. A dated line there now says so.
