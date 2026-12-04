# ADV-452 predictions, fixed 2026-12-04 BEFORE recomputing any count, writing any v1.2 text or dispatching the reader

Written from the assignment, ADV-449 section 4 and List 1, and my read of the v1.1 text. Nothing here is a finding.

## The question and the comparator
Question: after the repairs D1 to D10, is there still a path from the brief's decision rules to a GO that does not pass the interference positive control (V3b) and the sensitivity condition (V3a)? Comparator: v1.1 (frozen) read through ADV-436 RESULT item 3 ("GO only on partner engagement of the tagged wild-type copy per total tag A, only for P47T and the WW1-access question of G372R, only after qualification: reduction series, dead control, depressor V3b; Q230P Tier 1 only; until qualification passes NO-GO-capable only").

## Two explanations for D1
- E1, local omission: the GO text of O4 (step 3) and O8 with R* (step 4) simply lacks the V3 clause; two clauses and the three dependent lines (L177, L234 and the O4 row) close it. Predicted observable: after the clause is added, enumerating every sentence that contains GO or "qualified GO" and tracing each back through Section 9 finds no remaining path.
- E2, structural: the V3 gate is spread over three places (V3 definition, step 1 for V3a, step 4 for V3b) and a fourth path survives, for example through V3b being satisfied on Tier 1 while the GO is a Tier 2 statement, or through V3a failing to O6 instead of blocking GO. Predicted observable: the diff-only reader or my own trace finds at least one path that the two clauses do not close.
Counterexample to E1: any GO sentence (L176, L177, L234, O1 row) reachable with V3a or V3b failed after the two clauses are in.
My prior: E1 for the four named lines (70 percent), but at least one residual observation (not necessarily a defect) beyond D1 (60 percent). The V3b "or on Tier 1" alternative is the candidate.

## Predictions on the counts (to be compared with my script's output)
P1. k grid including 7: planning SD 0.12 gives k = 7 (product at k = 7 about 0.9), as ADV-449 found; planning 0.086 gives k = 5.
P2. With 35 rows, smallest k at planning SD 0.08 / 0.10 / 0.12 is 5 / 6 / 7 as ADV-449 states; at 0.06 it is 4 or 5; at 0.15 it stays above 8.
P3. Product at k = 5, SD 0.10 over 35 rows is near 0.72.
P4. The 28-row (one Q3 domain) and 21-row (Tier 1 only) bases give smaller or equal k than 35 at every SD; the Tier-1-only basis is the cheapest.
P5. The one-row reach by quadrature matches a Monte Carlo of the same rule within about 0.01 (a check on my own script, written from the rule stated in the brief text).
Refutation: any P1 to P3 value that differs from ADV-449's is a DIFFERENT NUMBER and is reported as such with both values.

## Predictions on the repair
P6. Changing the factor-1.5 bin rule to 1.4 removes the overlap (0.5 x 1.4 = 0.700 < 1/1.4 = 0.714) and creates no gap that matters (the bins for 1:8 and 3:1 are far from their neighbours).
P7. The three operator-committing sentences can be made register-neutral without losing a decision rule, because none of them carries a rule (they are about who funds and who acknowledges).
P8. The independent reader (diff only) finds D1 closed on the O1, O4 and O8 paths and reports one or two minor points; a new contradiction with ADV-436 is possible around Tier-1-only wording (30 percent).
