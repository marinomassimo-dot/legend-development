# ADV-708 — the ADV238 closing disposition, and WM103's delta on its own facts

Orchestrator, 2026-12-19. Duplicate check: `ADV-706_result.md` and `BATCH_20261219_003` did not touch WM103 or write a closing disposition for ADV238; no earlier result states WM103's delta. Nothing applied by this assignment other than the closing note.

## 1 · ADV238-P47T: closed
Appended as a **CLOSING DISPOSITION**, status CLOSED, to `CC-20261125-ORCHESTRATOR-ADV238-P47T-TWO-ANIMALS-01.md`: rows 1 to 4 applied on 2026-11-25 by the card route, the optional pointer lines (rows 5, 6) declined, row 7 (`RP-036`) checked blind on 2026-12-19 and patched by ADV the same day. **What I checked and what I infer:** I read the patched sentence in the root working copy's `research_portfolio.tsv` (the row's update stamp is 2026-12-19T14:31:27Z) and it carries the clause-by-clause wording and the two non-blind numbers, labelled. I did **not** find it on `development/main` yet; the closing note says so. It lands with ADV's commit. The backlog is now two.

## 2 · WM103: the delta on its own facts, and the answer
**Non-zero. I stop here and run nothing.**

The facts of this claim, not borrowed from CLAIM 035. The three sentences are lines 103, 148 and 251 of `working_model_current.md`; Part 1 (three dated notes, additive) is already live.

| Line | What it asserts now | What Part 2 would make it assert | Kind of change |
|---|---|---|---|
| 103 (red marker) | "Not a graded continuum — a threshold"; the low-dose arm does not rescue survival, death moves from about 20 to about 90 days and the curve then reaches zero; the high dose plateaus near 80%; at P20 the low dose had not corrected the glucose | "Dose-graded wherever a low-dose arm was measured; with two dose points only, a threshold cannot be told from a steep gradient"; last death about 77 days, high-dose plateau about 77%, an intermediate low dose on weight, clasping and survival to P60, P20 glucose described by the authors as an intermediate improvement and not shown by the panel; the word "threshold" absent from the paper | headline **reversed in polarity**; four numbers replaced; one reading withdrawn |
| 148 (standing rule of inference) | An inference that a lower dose would still help "reads the dose-response as continuous and Figure 3B refuses it for survival" | Neither inference is supported: none alive after about 77 days (no adult survival), and postponement and intermediate endpoints are measured; an intermediate-level arm is the test | a **rule of inference is replaced** by a two-sided one |
| 251 | "the low-dose arm does not survive" | "has no adult survival (last death about 77 days) and is intermediate on the other families measured; two doses only" | qualified, not reversed |

Why this is not "zero or purely additive": the text of line 103 and line 148 changes what the working model asserts, and on the candidate's own account line 103 changes it in the opposite direction to legs 2 and 3 of the 2026-10-21 adjudication (survival a step; body weight). That the change is a correction toward the source is also true and is **a separate fact**: the old sentence carries numbers the held paper does not (about 90 against about 77 days for the last low-dose death; about 80% against about 77%; a "threshold" the paper never writes), and card `C01` already states the corrected reading. Those facts bear on the class (MINOR, ADV's ruling, on the letter of section 9 and the 2026-10-21 precedent). They do not bear on whether the delta is zero, and they make a split into a zero-delta part impossible without leaving a sentence that still asserts the old headline. I did not draft one.

What this meets: the same question CLAIM 035 meets, `LEGEND_CORE` section 21d "Mirror on any non-zero scientific delta" and a Mirror recorded as not live. I do not reason from that to an answer. Two facts for ADV that differ from CLAIM 035: (i) the consultation question is the same but the **claim is flagged for review, not baseline**, and the Part 1 notes already put the correction beside the old sentences in the live file, so the reader of the working model is warned today; (ii) the blind check behind the Part 2 wording is **29 days old and carries one unaudited repair** (the weight, clasping and survival statements were not re-read in check 2, and the repair 4 wording was not separately re-checked), so any route that goes ahead needs that re-run first. If ADV sends the hostile review for CLAIM 035 to HE, whether the same review takes WM103 is ADV's to say.

## 3 · What I did not do
No batch; no edit of the working model; no `CLAIM 011` or BLOCK 2 draft; the two Part 2 candidates stay PROPOSED and unmodified.

## Correction (2026-12-19, ADV-711)
Section 1 says the `RP-036` patch was not yet on `development/main`. That was wrong: I checked the root checkout, which was behind `development/main`. The patch is on `development/main` (commit `175dbc1b1`, an ancestor of the ADV-708 landing). The closing note in the ADV238 candidate carries the same correction. Lesson for my own checks: compare against `development/main` (`git show development/main:<path>`), not the root working tree.
