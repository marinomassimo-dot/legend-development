# Predictions ADV-461, fixed 2026-12-04 before any script of this window was written or run

Hypothesis level, research use only. Not medical advice. No dose, amount or concentration anywhere; no individual detail.
Own worktree `worktree-sci-adv461-20261204` (main 388b6c0a9). No mandate bound. The held ADV-407 worktree was not read.

## Duplicate check by content (done first; corpus: this worktree at main 388b6c0a9, `disease-models/` and `framework/`)
Case-insensitive grep for "A1 v1.2", "A1_v1_2", "addendum a1 v1 2", "a1_partner", "A1 partner copy", plus a file-name search
(`*a1*v1_2*`, `*a1*partner*`): hits only in the research portfolio (RP-015, RP-040), the ADV-461 assignment, the ADV-458 result
(the dated ruling that orders A1 v1.2) and the ADV-459 manifest and result (A1 declared pending, not done). No A1 v1.2 text and no
A1 partner copy exists. Not stopped.

## Reading before predicting
Read: assignment ADV-461; ADV-458 result, build and enumeration scripts and A1 v1.1; ADV-455 result (W1 to W11 are its list; the
ADV-458 delegate's own W1 to W3 are a different list and stay unapplied); brief v1.3 (Sections 2, 4, 6, 8, 9, 15); ADV-457 library
and interference build; ADV-459 package manifest, key data and independent check.

## Two explanations for what the W2 re-enumeration will show, with an observable and a counterexample
* **E-local.** W2 is a local defect: only combinations whose outcome was X6 solely because the rows state is NOT SHOWN or an
  unrepeated SIGNAL move, and they move to X9; nothing else changes against v1.1.
  Observable: the outcome table of v1.2 differs from v1.1 only in X6 (down) and X9 (up) by the same number; every moved
  combination has rows = NS_OR_SIGNAL.
  Counterexample: a moved combination with another rows state, or a change in any other outcome count.
* **E-hidden.** W2 exposes a second, sibling defect: the ruled wording ("every reached row EQUIVALENT") is vacuously true when no
  ratio is reached, exactly the defect R2 repaired for X2, so X6 stays reachable with no ratio read.
  Observable: X6 of v1.2 contains combinations with rows = REACHED_NONE.
  Counterexample: none found.
Both can hold at once; I expect both. Decision on E-hidden: reported to ADV with its count, **not repaired here** (the ruling and
the assignment name W2 only: "nothing else scientific").

## Numeric predictions (probability that the statement holds)
| # | Prediction | P |
|---|---|---|
| P1 | All replacements of the v1.2 build apply at their expected count on the first run | 40 percent (A1 has many repeated strings and R and R\* collisions) |
| P2 | v1.1 reproduced by the unchanged enumeration over the same state space: 8 064 combinations; X0 4 032, X1 1 008, X2 4, X3 1, X4 288, X5 108, X6 12, X7 972, X8 1 188, X9 451 | 95 percent |
| P3 | Under W2 as ruled: exactly **3** combinations move X6 to X9 (PELLETED, nothing confirmed, V3a and V3b passed, Q4 EQUIVALENT, rows NS_OR_SIGNAL, amount in AT_WT, LOW, NOT_SHOWN); X6 12 to 9, X9 451 to 454; every other outcome count equal to v1.1 | 85 percent |
| P4 | Every combination is in exactly one outcome and no X2, X3 or X6 combination lacks V3a, V3b per-molecule or Q4 EQUIVALENT (0 acceptance violations) | 95 percent |
| P5 | E-hidden: 3 of the 9 remaining X6 combinations have no ratio reached | 85 percent (this follows from the enumeration axes; stated to fix it before the run) |
| P6 | The v1.1 k table (A6) needs a re-pointing, not a recomputation: brief v1.3 Table 3 prints 35, 28 and 21 rows; its 28-row column equals A1's 28-row column (4, 5, 6, 7, above 8) and its 21-row column equals the v1.1 brief's 20-row column; my own quadrature of 16, 21, 28 and 35 rows reproduces all four columns | 80 percent |
| P7 | Brief v1.3 differs from v1.1 on cross-references A1 uses in at least five places: bin factor 1.4, V1 split (a) and (b), Table 2b renamed Table 3 with new row counts, the condition P renamed IC, the brief title, the brief's sha-256 | 90 percent |
| P8 | The independent number-and-label check passes for the partner copy of v1.2 (source minus removed fragments plus added fragments plus annex equals copy); residual id scan 0 (ADV-n, bare ADV, `adv451` file names) | 85 percent |
| P9 | The partner copy needs 15 to 30 asserted replacement occurrences (14 `ADV-nnn` mentions, 14 bare-ADV tokens in the same strings, 2 `adv451` tokens, the five `[H:...]` tags) and an annex of at most 6 keys (D23, D24, L13, PQ6 and the SC21 to SC24 pointer) | 65 percent |
| P10 | The diff-only delegate (sonnet, medium) finds 0 BLOCKING and at least 1 MINOR wording defect in the changed lines or the copy | 70 percent / 85 percent |
| P11 | W11 (a LOW product's input) and W8 (the prior) cannot be closed by wording alone: W11 can only be stated as "left to the laboratory"; W8 can be stated as an inference with its basis, not as a held fact | 80 percent |

## Validation rule (research decisions only)
| Element | Statement |
|---|---|
| Decision named | Whether A1 v1.2 and its partner copy join the partner package as the eighth copy, completing the set for the operator's register choice. |
| Minimum useful result | A1 v1.2 built by an asserted-replacement script from v1.1 (W2, the wording points of ADV-455 W1 to W11 that are wording, the re-pointing to brief v1.3); the 8 064-combination enumeration rerun with the count that moves X6 to X9; the partner copy by the ADV-457 method with an independent number-and-label check, a mapping file and a manifest entry as a new dated file; one diff-only read. |
| GO action | Add the eighth copy to the package by the manifest entry; the operator's register choice then covers the whole set; ADV decides E-hidden (one clause on X6). |
| NO-GO consequence | If the read finds a blocking defect in the changed lines: repair that line only and rebuild; v1.1 stays accepted as the draft. |
| Inconclusive use | The mapping, the enumeration and the changed-lines list stay as the record; the copy is not offered. |
| What it does not decide | Whether to run the brief or the arm; any property of the deleted proteins; the register. |
