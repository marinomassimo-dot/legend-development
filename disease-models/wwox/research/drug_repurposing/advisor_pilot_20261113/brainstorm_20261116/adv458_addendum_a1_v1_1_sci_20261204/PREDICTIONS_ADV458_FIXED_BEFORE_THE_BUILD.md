# Predictions fixed before the build (SCI window, 2026-12-04; written after reading A1 draft 1, the second-read result and the brief v1.3 clauses, before any replacement was applied and before any enumeration or recomputation of this window was run)

Hypothesis level; no treatment guidance; no amount of anything; no individual detail.

Duplicate check by content (corpus: this worktree, merged main ce65a4d56): a case-insensitive search of the whole tree for
"A1 v1.1", "A1_V1_1" and "addendum a1 v1" returns only the research portfolio rows RP-015 and RP-040, the assignment file and its
jsonl line, and one dated ruling line at the foot of the ADV-451 result that names the plan. No A1 v1.1 text exists. Proceed.

Two explanations for what the re-enumeration will show, an observable each, and a counterexample:

* **E-local.** The defects are local: the ten repairs and the V3b clause change outcomes only in the classes they name.
  Observable: comparing the draft 1 ordered procedure with the new one over the same combinations, every changed combination
  belongs to one of three classes: (1) confirmed in-band shortfall with D or U adverse on another statement, X9 to X8; (2) LOW
  product reaching no ratio, X2 to X9; (3) a no-effect outcome (X2, X3, X6) whose V3b was shown on Tier 1 only, or in a
  Tier-1-only configuration, to X7.
  Counterexample: any combination whose outcome changes and is covered by none of the classes.
* **E-interact.** The repairs interact: the V3b clause lets X7 swallow combinations that draft 1 sent elsewhere, or the
  "Q4 EQUIVALENT" requirement, absent from the X6 row of draft 1, is exposed.
  Observable: a changed combination outside classes (1) to (3), or an X6 reached with Q4 not EQUIVALENT.
  Counterexample: none of either found.

Numbered predictions (probability that the statement holds):

| # | Prediction | P |
|---|---|---|
| P1 | All replacements of the build script apply at their expected count on the first run | 50 percent (A1 has repeated strings) |
| P2 | My own re-implementation of the draft 1 procedure reproduces the earlier enumeration: 1 920 combinations, 108 with no branch, X0 960, X1 240, X2 6, X3 1, X4 72, X5 36, X6 36, X7 108, X8 216, X9 137 | 90 percent |
| P3 | Under the new procedure: 0 combinations with no branch; exactly one outcome per combination | 95 percent |
| P4 | E-interact is exposed once: X6 is reachable with Q4 not EQUIVALENT in draft 1, so the acceptance test "no no-effect reading without Q4 EQUIVALENT" forces one edit beyond the ten repairs and the V3b clause | 70 percent |
| P5 | After that edit every X2, X3 and X6 combination has V1, V3a, V3b on the per-molecule Tier-2 signal, Q4 EQUIVALENT and no confirmed shortfall; no combination without them reaches those outcomes | 90 percent |
| P6 | X3 is reached by exactly one combination in the new state space | 90 percent |
| P7 | R3: with exact one-sided t values and my own quadrature, 28 rows and 20 rows both need 7 runs at spread 0.12; no other cell of A1's table of k changes; the 16-row cell at spread 0.12 (k = 6, about 0.80) stays at or above 0.80 | 75 percent (the cell sits on the threshold) |
| P8 | R10: the junction codon read from the held record is GTA (Val); wild-type codon 202 is GTG | 90 percent |
| P9 | The Tyr287 codon (c.859-861) lies in exon 8 (c.792-1056) | 99 percent (arithmetic) |
| P10 | The one diff-only delegate finds at least one wording defect in the changed lines | 60 percent; a BLOCKING one 10 percent |
| P11 | The ten repairs and the clause cannot be applied in the eight named places alone: the clause forces one added item in A9 (the Tier-1-only line, which is one of the eight) and a sentence in A5 (V4, R6), and the pointer to the brief version needs one sentence | 60 percent |

Scoring is done in the result file.
