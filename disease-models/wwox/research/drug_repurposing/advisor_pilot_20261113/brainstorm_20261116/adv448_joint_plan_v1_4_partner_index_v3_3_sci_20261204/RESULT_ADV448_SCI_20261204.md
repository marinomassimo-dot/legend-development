# RESULT ADV-448 (SCI, 2026-12-04): joint plan v1.4 and partner index v3.3

Hypothesis level, research use only. Not medical advice. No dose, regimen, amount or exposure figure; no individual detail. No mandate bound or touched; SCI_CODEX not contacted; held ADV-407 worktree and sealed ADV-174/175 not read; no spend, no outside contact, no refusal or challenge. Own worktree `sci-adv448-20261204`, merged with main e42558610 before reading. v1.3, v3.2 and every earlier file are **unedited**. Author-side window; not ADV-441's author (stated). Duplicate check by content (grep for v1.4 / v3.3 / ADV-448 in the brainstorm folder and the repository): none; the window did not stop.

Files: `JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_4_20261204.md`, `TABLE_A/B/C_*_V1_4.tsv` (v1.3 text of replaced cells kept in a comparison column), `PARTNER_INDEX_V3_3_20261204.md`, `PREDICTIONS_ADV448_FIXED_BEFORE_THE_RECOMPUTE.md`, `receipts/` (`recompute_adv448.py` and output, `build_tables_v1_4.py`, `build_plan_v1_4.py`, `check_index_pointers_adv448.py`), `delegate_blind/`.

## Decision first
**v1.4 and index v3.3 can replace v1.3 and v3.2 as the draft for the operator**, with these limits: the index is **14.8 KB** (v3.2 18.5 KB), not 14; the four fixes after the blind read were not re-read by a reader; the pup cross (PQ8, D14) and the size per arm (D3, D4) are carried as choices, not settled.

## Recompute (own script, written before any old script was opened; old output files compared afterwards: no difference beyond Monte Carlo error)
- **Pup reach, nested** (blinded SD of the first 5 pairs inside the n; 2,000,000 repetitions): 0.163 / 0.466 / 0.652 / 0.766 / 0.837 at 8 / 12 / 16 / 20 / 24 per arm; extra pilot 0.247 / 0.466 / 0.630 / 0.741 / 0.815; known SD 0.235 / 0.534 / 0.737 / 0.856 / 0.923. Per arm for 0.80 at 0.75 / 1.0 / 1.5 SD: 40 / 22 / 10 nested, 41 / 24 / 11 extra pilot, 32 / 18 / 9 known.
- **Crosses** (16 gamete pairs): X1 1/4, X2 1/8, X3 3/16; Stage 1 litters 23 / 46 / 31 at 8 per arm; by size per arm (A1 and A2 scaled as D3 prices it): 22 per arm 132 animals, 39 / 78 / 52 litters; 24 per arm 140 animals, 42 / 83 / 55.
- **Slice Stage 1 (AMPAR)**: 11 + 11 + 35 = 57, 33 animals (correlation 0.5); 11 + 11 + 24 = 46, 27 (0). New: 30 / (36/42) is exactly 35 (printed 0.857 would give 36, 58 slices, 34 animals); the 30 and 20 bursting slices are ADV-403 inputs, not re-derived (a plain design effect on 20 gives 27.5).
- **Programme sums** unchanged at 8 per arm; +4 (n - 8) in each column otherwise (+56 at 22 per arm).

## Sharing re-test (19 pup and slice rows)
SC5 numbers change (X3, size per arm, one cross per question 45 to 90); SC2 loses one reason (Cre-negative wild-type pups exist under X2 and X3) and stays REJECT; SC26 new, rejected; the other 17 unchanged; no verdict flipped, no new saving. 28 candidates, 16 rejected, 12 kept. Decisions 28 + 12 as before; D3, D4, D6, D8, D14 changed; PQ8 new.

## Predictions against outcomes
P1 held for the values (all within 0.01), **E2 partly wrong**: the within-genotype SD gives 0.203 at 8 (+0.04, as predicted) but 0.640 / 0.747 / 0.817 at 16 / 20 / 24 (lower by 0.012 to 0.020, outside my "within 0.01"). P2 held (exact). P3 held. P4 held, and its counterexample clause found the rounding edge. P5 held except one figure (X3 at 24 per arm is 55; I predicted 56). P6 held. P7 held (two rows changed, SC26 added, no flip). **P8 falsified in size**: 14.8 KB against my 12.5 to 14.0. **P9 missed in count**: 4 BLOCKING against my 1 to 3: two inherited from v3.2 wording (44 animals without the null split; no map of the 3 deferred and 7 laboratory decisions), one caused by my new row (132 animals without saying only A1 and A2 scale), one pointer gap (questions without sheet ids). P10 held (11 stale places found).

## Blind reader (one delegate; legend-delegate, sonnet, effort medium asked; reads only the index)
All arithmetic that can be rebuilt from the page did (23 / 31 / 46, 57 / 1.75, slice litters, 186 and 278, null colony). The now/optional split is consistent. Four BLOCKING, all adjudicated correct and fixed in the text (null Stage 2 split 24 / 20; "sizing A1 and A2 only: 132 animals, 68 knockouts"; deferred, laboratory and information ids named; a sheet pointer after each question; D12 named as outside the six briefs). Wording applied: sixth brief labelled, Q8 order. Not applied: definitions of NORMAL, round 1, class-finding, loss (they are in the briefs; the B.3 pointer stands). One reader of the same model family; fixed text not re-read; 1 delegate used of 1.

## Validation rule (research decisions only)
- **Decision named:** whether v1.4 and v3.3 replace v1.3 and v3.2 as the draft for the operator.
- **Minimum useful result:** the three settled cells recomputed by script before the old scripts, pup cross and size per arm carried as choices with counted consequences, pup and slice sharing rows re-tested, index cut and read once. Delivered; the one-page target was missed by about 0.8 KB.
- **GO:** mark v1.4 and v3.3 as the current draft; the operator still answers ADV-438 I1 (invitation to assess or request to run the RNA readout); to reach 14 KB cut the Terms paragraph to the sheet pointer.
- **NO-GO:** a reader finding a number of v1.4 that does not rebuild from the briefs' boxes; then keep v1.3 / v3.2 and send v3.3 after a second read.
- **Inconclusive use:** not triggered; the first real test is a partner's reply to question 8.

## Limits
t test by Monte Carlo (the brief's test is a permutation test); scenario SDs; only A1 and A2 scale; availability of controls per cross not tested; 30 and 20 bursting slices not re-derived; one reader.

## Dated line
2026-12-04: ADV-448 plan v1.4 and index v3.3 (SCI). Prediction: nested reach 0.16 to 0.84, litters 23 / 46 / 31, 57 / 33 derived, index 12.5 to 14 KB. Observed: all values reproduced; 57 / 33 sits on an exact rounding edge; index 14.8 KB; blind reader 4 BLOCKING fixed; SC2 loses one reason, SC5 changes, SC26 added.

## Cost (measured)
`session_model_census.py --json --dir <own project folder>` before this line: claude-sonnet-5-5 on 58 of 58 turns, effort high, first-turn context 32,260, peak context 245,937, cache read 8,655,264, output 105,572. One delegate: 41,069 tokens, 3 tool uses, about 99 s (harness-reported). No spend.


Dated ruling (ADV host, 2026-12-04): plan v1.4 and partner index v3.3 are the current draft for the operator, replacing v1.3/v3.2, with the limits stated above (index 14.8 KB; four post-read fixes not re-read; cross and size per arm are choices). The interference brief joins the offer only after ADV-452.
