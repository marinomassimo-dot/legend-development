# ADV-398: design options for the rank-3 pup brief, G1, G2 and G4 (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug. No mandate bound, no outside contact, no spend, no frozen or sealed item touched (RP-045 untouched), no SCI_CODEX file opened. External-contribution intake: none (no report received).

## Decision first

1. **Deliverable**: `DESIGN_OPTIONS_SHEET_PUP_BRIEF.md` (about 2,400 words with tables, about three pages) with script `receipts/design_options.py` and output `receipts/design_options.txt`. Choices that belong to the funder are in its first table (F1 to F4); the arithmetic does not make them.
2. **G1**: at 8 per arm equivalence at a 1.0 SD margin is reached in 0.235 of cases with zero true difference (exact; ADV-395's simulation 0.234); 0.737 at 16, 0.856 at 20. **Correction for the brief**: because the brief ties the margin to the blinded pooled SD of 10 pilot animals (9 d.f.), the realised power is 0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24 per arm, so "0.86 at 20" should read 0.74 and 24 per arm are needed for 0.8. n for 0.80 at margins 0.75, 1.0, 1.5 SD: 32, 18, 9.
3. **The sequential pilot-first option does not dominate** (table in the sheet): at equal expected animals it ties a fixed n for true margins of 1.25 SD or more, loses 0.07 at 1.0 SD, and for the brief's standardised-margin readouts (R1, R2, R4) it cannot choose n at all. It is still the cheapest first release (the first 5 pairs are part of the 8). The rule as stated has size 0.049 at margin 1.0 and 0.060 at 1.5 (not size-preserving at the larger margin).
4. **G2**: A4 per-pup route 16 extra animals, 5 litters (own) or 10 (shared with A2); dam route 9 to 10 litters for 7 units with a knockout (80 to 90 percent); no-suppression satellite 0. Litter-as-unit design effect (rho 0.1 to 0.5, ASSUMPTION): minimum detectable standardised difference 1.70 to 2.48 against 1.51. The suppression criterion needs an untreated rate of **0.285 events per pup-day** (0.85 per untreated pup over P9 to P12) for 80 percent chance at complete suppression, **0.62** at 75 percent suppression, and cannot reach 0.8 at 50 percent suppression. Pooling the satellite's untreated pup-days lowers the rate only to 0.215.
5. **G4**: the age-by-genotype interaction alone has power 0.274, 0.360, 0.438 at 8, 12, 16 per cell (extra deficit half of an A1 deficit of 1.5 SD). Joint row powers: rows needing "A4 no change" are unreachable at an A1 deficit of 1.5 SD and nearly so at 2 SD; row 3 (seizure-dependent single block) and row 5 (no block) reach 0.68 and 0.57 at 16 per cell, 0.8 at 20 to 24. The full block table is not buyable at 8 to 16 per cell.

## 1. Method and checks

- Exact powers by numerical integration over the chi distribution of the SD estimate (numpy, no scipy; t machinery copied from ADV-390 `design_table.py`); Monte Carlo (seed 398) for sequential rows and joint rows; 200,000 draws, 60,000 for the large-n grid.
- Internal checks: exact TOST power against 200,000-draw simulation at n = 8, 12, 16, 20 (differences 0.0003 to 0.001); exact against ADV-395 `tost_reach.py` (0.2348 against 0.2338, and so on).
- **Blind recompute** (one delegate, `legend-delegate`, sonnet, effort medium as dispatched; ran on `claude-sonnet-5-5` as reported by the harness): it received only `delegate_blind/DELEGATE_SPEC.md` (definitions and arithmetic inputs, no outputs), wrote its own code first (`delegate_blind/mine/compute.py`, `my_output.txt`, `RESULT_BLIND_RECOMPUTE.md`, sha-256 `851b6372fe8244574c3c...`), and only then audited my script (`script_for_audit/`, a copy). Outcome: **no integer differs; no probability differs by more than 0.01 except T3**. T3 (the average over the pilot SD error) differed by 0.008 (mine 0.240, 0.622, 0.733 against its 0.247, 0.630, 0.741): the delegate was right, my script averaged over 50 quantile points; I changed it to 1000 points, reran, and my numbers now equal the delegate's (0.247, 0.630, 0.741; the sheet carries them). Its raw run of the earlier script version is kept as `delegate_blind/mine/their_output.txt`. Monte Carlo differences between seeds 0.003 or less. Audit: no formula or d.f. difference found; the T6 Poisson tables are truncated at 40 treated and 160 untreated events (harmless for every printed value).
- Delegate cost, as reported by the harness: 64,331 tokens, 11 tool uses, about 131 seconds.

## 2. Predictions (file `PREDICTIONS_ADV398_FIXED_BEFORE_COMPUTING.md`, commit 629548d9e, before any ADV-398 number) against results

| Prediction | Result |
|---|---|
| G1-a exact reproduces ADV-395 within 0.01 | **Hit** (0.2348, 0.5337, 0.7368, 0.8558) |
| G1-b margin 1.5: 0.75 to 0.85 at 8, n 8 to 10; 1.0: n 17 to 19; 0.75: n 30 to 34 | **Hit** (0.772; 9; 18; 32) |
| G1-c pilot-first does not dominate; mean power at margin 1.0 of 0.65 to 0.80; size near 0.05 | **Partly**: does not dominate (hit); power 0.624 (just below the range); size 0.049 and 0.060 |
| G1-d A1 and A2 at 16: +32 animals, about 32 litters | **Hit** |
| G2-a routes 5, 10, 9 to 10, 0 | **Hit** |
| G2-b design effect 1.2 to 2.1; detectable d 2.0 to 2.8 | **Partly**: DE hit; d is 1.70 to 2.48 |
| G2-c rate for 0.8 chance, complete suppression, 0.35 to 0.5; pooling halves it | **Miss** (0.285; pooling gives 0.215) |
| G4-a interaction power 0.15, 0.22, 0.30 | **Miss** (0.274, 0.360, 0.438; I mis-scaled the standard error) |
| G4-b row powers at 8 below 0.10 (row 1) and 0.15 (rows 2, 3); at 16 below 0.40 for all rows | **Partly**: rows 1, 2 hit at 8; row 3 0.17; at 16 rows 3 and 5 reach 0.68 and 0.57 |
| G4-c arithmetic favours pilot-first over a blind rise to 16 or 20 | **Supported with a limit**: the pilot cannot choose n for standardised margins; rows 3 and 5 need 20 to 24 per cell |
| Delegate agrees to 0.01 on exact powers | **Hit** (one 0.008 difference, the delegate's reading correct) |

**Explanation test.** E1 (one weak leg limits each row) against E2 (the AND of legs limits it): neither wins. E1 holds where one leg is far weaker (row 3 at A1 deficit 2 and 3 SD: joint 0.224 against weakest leg 0.255; row 2 at 3 SD). E2 holds where two legs are weak together (row 3 at 12 per cell and 1.5 SD: joint 0.453, weakest 0.564, product 0.424). The counterexample sought for each was found, so the answer is the common feature: every unreachable row contains an equivalence or difference-of-differences leg.

## 3. What was read, and at what depth

The brief v1.1 (Sections 4, 6, 7, 8, 14 in full), ADV-390 RESULT, `design_table.py` and its output, ADV-395 RESULT, `tost_reach.py`, `a4_events_needed.py` and outputs, the two assignments. Inputs not re-derived: pups per litter 7 and one quarter knockouts (brief planning values, ADV-390); the margins and the 3-day window (brief). No paper was opened; no identifier searched; no "not held" claim is made.

## 4. Proposals (ADV decides; fallback: leave the brief as is)

1. Correct brief Section 8 reach limit (0.23, 0.54, 0.74, 0.86 are at a known margin; with the pilot-SD margin 0.25, 0.47, 0.63, 0.74 and 0.82 at 24) and add the pilot-SD error sentence.
2. Add the F1 to F4 decisions to RP-054 next action; hand the sheet to the funder with the brief.
3. Fix the sequential rule's level before any use (size 0.060 at margin 1.5).

## 5. Limits

All effects, margins and the intra-litter correlation range are SCENARIOS. t tests stand in for the brief's permutation tests. The block-table readings (no change, larger, smaller) are my provisional operationalisations. Event criterion ignores overdispersion (floors). No calendar, money or laboratory capacity computed.

## 6. Cost

Measured (session_model_census.py --json --dir, own project folder, 2026-12-03, taken before the commit and the message, so a few later turns are not counted): this window 31 turns, model `claude-sonnet-5-5` on all 31, effort high on all 31, cache creation 158,622, cache read 3,079,793, output 72,211, first-turn context 31,707, peak context 169,328, no model change mid-run. Delegate: section 1.

## 7. Files

`PREDICTIONS_ADV398_FIXED_BEFORE_COMPUTING.md`; `DESIGN_OPTIONS_SHEET_PUP_BRIEF.md`; `receipts/design_options.py` and `.txt`; `delegate_blind/` (spec, script copy for audit, `mine/`).
