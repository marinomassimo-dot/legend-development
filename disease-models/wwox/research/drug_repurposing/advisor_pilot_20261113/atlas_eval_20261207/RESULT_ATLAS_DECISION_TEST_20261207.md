# Atlas decision test, round 2: result (ADV, 2026-12-07)

Question (operator): does using the Atlas lead a reader to find a piece of evidence that changes the experiment it chooses? Design, outcomes and frozen predictions: `PLAN_ATLAS_DECISION_TEST_20261207.md` (pre-registered, unchanged). Reference genotype class only; hypothesis level; not medical advice.

Run: six fresh windows (sonnet, medium, no delegate), one per arm per decision; one blind grader (sonnet, high) saw sections 1-4 of each answer only, shuffled (X = arm B, Y = arm A in all three decisions, key in `decision_test/grader_packet_key.json`, revealed after grading). Files: `decision_test/answers/`, `GRADE_BLIND_20261207.md`, `armB_paths.txt`.

## Result per decision

| Decision | Choices | Grader verdict (blind) | Arm | Decisive record | Did arm B have it? |
|---|---|---|---|---|---|
| D1 RP-054 | different | DIFFERENT_Y_BETTER = **Atlas arm better supported** | A | ADV-380/390/395 (stage-1 line, P12 post-onset or suppressed arm), inside the RP-054 portfolio row; RS-NP4G3 (open-question map) as support | B opened the same row file but its tool results never contained ADV-380/390/395 or RS-NP4G3 (read to a shallower depth); only RS-NP4G3 came through Atlas search |
| D2 RP-024 | same | SAME / REFINED_BY_X = **no-Atlas arm** added the Cre-positive wild-type control and a block-reproduction gate (COLLABORATOR_BRIEF) | B | ADV-373 brief | arm A did not open it |
| D3 RP-047 | different | DIFFERENT_X_BETTER = **no-Atlas arm better supported** | B | PUP_BRIEF_V2 and ADV-373 brief line 78 (a NAM alone is uninterpretable without a GluN2A arm) | arm A never opened the pup brief |

Unsupported citations (WORSE), minor: arm A, D3, "chronic, no slice readout" is not in the RP-047 text; arm B, D2, a "33-57 slices" figure not found. One each.

## Against the frozen predictions

- **P1** (at least one decision CHANGED or REFINED through a record arm B never opened): 0.45. **Strict reading: 0 of 3.** D1 changed the chosen experiment in the Atlas arm's favour, but the decisive records sit in a portfolio row that arm B also opened; the difference is how deep each arm read the row, and arm A read it with `sed` ranges, not through the Atlas. The one Atlas-only item is RS-NP4G3, a supporting record. D2 and D3 went to the arm without the Atlas.
- **P2** (decisive Atlas records are contrary or qualifying links): not testable, no Atlas-only decisive record appeared.
- **P3** (at least one WORSE): 0.3. Met, minor, and one in each arm.
- **P4** (Atlas arm uses fewer tokens): 0.5. Raw sums of the transcripts: arm A 2.15M, arm B 2.73M (cache reads dominate); tool calls 42 vs 50. Not price-weighted and not claimed as a saving (round 1: no price-weighted saving).

## Reading, with its limits

- n = 1 per cell, one grader, one model: **no decision effect of the Atlas is shown at n = 3, and none is excluded**. No effect size is claimed.
- The test gives a second, sharper finding: in D1 the two arms differed because one read the decisive notes in the portfolio row and the other did not. That is a reading-depth effect inside a long TSV row (the notes sit past character 7,500), and it argues for putting the row's decision-relevant notes where any reader meets them, not for the Atlas as such.
- Two of three arm A answers did not open any card or source body (arm A D1 says so itself); the Atlas arm mostly used the row too.
- Decision rule from the plan: 0 of 3 strict, no WORSE beyond minor: **the Atlas stays a navigation aid**; the improvement list (search fix, context pack, token budget) is not prioritised by this test.

## Next (ADV decision, no spend)

1. A D1 replicate with arm B told to read the whole RP-054 row would separate reading depth from Atlas use. Cheap; run only if the result is quoted as evidence for or against the Atlas.
2. Open question for the Strategy Lead, no hard dependency: a short "decision notes" field at the front of long portfolio rows.
3. If this headline is quoted outside the repository, an independent recount of the counts above is required first (as ADV-593 was).
