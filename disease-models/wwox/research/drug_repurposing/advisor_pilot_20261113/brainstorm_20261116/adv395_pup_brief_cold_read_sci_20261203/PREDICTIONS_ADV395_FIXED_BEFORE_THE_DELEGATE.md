# ADV-395: predictions fixed before the delegate is dispatched (SCI, 2026-12-03)

Written after I read the brief once (ADV-390 output) and before any delegate output exists. Method: ADV-374 pattern (one fresh delegate sees only the brief).

## Two explanations, observable and counterexample

- **E1, the brief's own controls worked.** The ADV-374 gap classes (undefined terms, one stale number, open tables) were prevented by the glossary (Section 2), the single arm table (Section 4) and the budget arithmetic (Section 7). Predicted observable: text-repair share at or below the ADV-374 values (39 percent and 30 percent), design gaps at most 3, no internal number conflict among the arithmetic checks. Counterexample: one arithmetic or count that does not follow from stated inputs.
- **E2, the brief is longer (about 5,000 words) and denser, so new gap classes appear that the earlier briefs did not have: analysis-level design gaps, not vocabulary gaps.** Predicted observable: at least 3 design gaps (statistics, controls, conditional-cross genetics), at least one of them found by me and not by the delegate. Counterexample: the delegate finds all of them and none is analysis-level.
- Both can hold at once; I expect E1 for the arithmetic and E2 for the design.

## Predictions

| Id | Prediction |
|---|---|
| P-1 | Delegate lists 45 to 70 items in total over QUESTIONS, TERMS, CONFLICTS, NEEDS; CLINICAL 0 (no drug, dose or advice sentence). |
| P-2 | Items it cannot answer because they point to files the laboratory does not have: the design script and its output (Section 7), "the project's note on the null", "the project's earlier design text", "the project's pre-registered forecast sheet", "held" wording. Expected class: text repair or handover-bundle item. |
| P-3 | At least one item on the number of control genotype classes in the conditional cross (the stated parents give three, the text says two). |
| P-4 | At least one item on how the equivalence rule for ABSENT can be reached at 8 per arm (my own concern, to be computed after the delegate returns). Whether the delegate raises it: not predicted above 50 percent. |
| P-5 | Items on what cannot be done without a vendor or protocol: video-EEG implantation in P5 to P7 pups, sterol mass spectrometry with internal standards, phospho-antibodies, anticonvulsant class choice, genotyping before P6. Class: laboratory-only. |
| P-6 | Overall classification: text repair share 30 to 45 percent; design gaps 3 to 7; laboratory-only 30 to 45 percent. |
| P-7 | Pre-mortem check: of the 7 NOT GUARDED rows of ADV-380 for rank 3 (the assignment says 8 reasons; the row table counts 7, the difference is checked in the result), at least 6 become GUARDED by a named section of the brief, and the remaining one is the one-versus-two-block row (guarded only if the suppression criterion is met). |
| P-8 | Search of the brief by topic for individual-level detail, drug amounts and clinical-advice phrasing: 0 hits of the first two kinds; the word "treat" appears only for experimental arms (A4) and never for a person. |
