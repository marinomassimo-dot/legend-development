# Design-options sheet: rate-ratio sizing, slice budget with the extra window, block-curve pilot, SD reach (ADV-403, SCI, 2026-12-03)

Hypothesis level. Not medical advice. Mouse-line and allele-class question (P13 to P17 knockout slices); no individual-level detail; no drug amount, concentration or exposure anywhere (exposure labels are fractions of an unspecified reference R). Inputs are the brief and addendum as they stand and their printed counts: 36 of 42 knockout slices burst (24 mice), 4 of 23 heterozygous (14 mice), 0 of 11 wild-type (7 mice) (Breton 2021, Results 2.1; unit: slice; mouse), so 0.857 bursting and 1.75 knockout slices per animal. Everything else is labelled ASSUMED. Scripts and outputs: `receipts/`; blind recompute: `delegate_blind/`. Prediction file written and committed before any number: `PREDICTIONS_ADV403_FIXED_BEFORE_COMPUTING.md`.

## Decision first
1. **The "at most 10 percent silent" leg is the binding part of R2 and R3, not the rate ratio and not clustering.** With q0 = 0.10 silence that is not the drug's, the leg cannot reach power 0.80 at any n (maximum 0.736 at n = 10, falling to 0.58 at n = 100); with q0 = 0.05 power saw-tooths (0.63 at n = 9, 0.75 at 19, 0.93 at 20) and the first stable n is 20, not the 9 of the addendum (that 9 sizes the E1 rule only). Funder or laboratory decision: restate the cut as a number above q0, or state q0 from the laboratory's own time controls before the rule is frozen.
2. **R1 ("survivors within 15 percent of baseline") is the expensive rule**: 38 to 58 bursting slices when the between-slice spread is small, unreachable inside 60 when it is large.
3. **The AMPAR arm at its sized rule is 24 to 37 knockout slices (14 to 22 animals) at 100 percent verification, 52 cut slices if only 0.68 of slices reach a verified g of at least 0.9; the extra last-step window adds rig time (+17 percent for Stage 1), no slice and no animal.** The extra window is the smallest term of the budget.
4. **Whether g of at least 0.9 is reachable is a pilot of 9 curve slices (fixed plan) or at most 12 (sequential), plus 3 vehicle slices** (section 3), and a verified share of 0.80 needs a mean block of 0.97 at the only held SD, above the best held value (about 94 percent).
5. **Native-fraction cut-offs 15 points apart are reachable at 18 cells per type for an SD up to 15.6 (independent cells), 13.1 or 10.7 (intra-animal correlation 0.2 or 0.5, 3 cells per animal).**

## 1. G3: sizing of the rate-ratio condition (simulation, `receipts/g3_rate_ratio_sim.py`, 20,000 to 60,000 draws per cell, fixed seeds)
Rules, as printed. R1 (brief 2.3, graded mapping rejected): at least 30 percent silent and the survivors' median ratio within 15 percent of baseline (read two-sided, 0.85 to 1.15; ASSUMED reading). R2 (brief 2.3, threshold mapping rejected): at most 10 percent silent and median ratio 0.65 or lower. R3 (addendum 5, E2 retained): at most 10 percent silent and median ratio 0.65 or higher. Model: n baseline-bursting slices, equal windows, Poisson counts with E baseline events per slice (E = 50 is the 22 to 61 minute window of brief 2.5; E = 20 is 9 to 24 minutes); log ratio spread between slices tau (ASSUMED 0.25 or 0.50); animals contribute 2 or 1 slices (mean 1.75) to the arm, silence and log ratio share an intra-animal correlation rho (ASSUMED 0, 0.2, 0.5; the brief's design effect 1 + 0.75 rho is 1.15 and 1.375 at 0.2 and 0.5; the simulated structure gives 1.17 and 1.40). Stated cases: favourable = the truth the rule is meant to recognise; unfavourable = truths it must not recognise; **n = smallest value from which power is at least 0.80 and every unfavourable claim rate is at most 0.05 for all larger n tested.**

| Rule (favourable truth: silent share, median ratio; unfavourable) | silent leg alone, rho 0 / 0.5 | joint, E 50 tau 0.25, rho 0 / 0.2 / 0.5 | joint, E 20 tau 0.5, rho 0 / 0.5 | knockout slices to cut / animals (E 50 tau 0.25, rho 0 -> 0.5) |
|---|---|---|---|---|
| R3 (0.05, 1.0; vs (0.05, 0.5) and (0.30, 1.0)) | 20 / 30 | 20 / 20 / 30 | 26 / 31 | 24 / 14 -> 35 / 20 |
| R2 (0.05, 0.5; vs (0.30, 1.0) and (0.05, 1.0)) | 20 / 30 | 20 / 20 / 30 | 30 / 40 | 24 / 14 -> 35 / 20 |
| R1 (0.40, 1.0; vs (0.05, 0.5) and (0.05, 1.0)) | 22 / 28 | 38 / 39 / 48 | not reached by 60 (best power 0.68 to 0.78 at n = 60) | 45 / 26 -> 56 / 32 |

Same for E 20, tau 0.25: R3 and R2 20 / 20 / 30, R1 48 / 49 / 58. Ratio leg alone (survivors only; favourable power 0.80, unfavourable 0.05; R2: true 0.5 against 0.8; R3: 1.0 against 0.5; R1: 1.0 against 0.5): E 50 tau 0.25: 10, 7, 12 survivors; E 50 tau 0.5: 28, 20, 33; E 20 tau 0.25: 18, 12, 18; E 20 tau 0.5: 32, 26, 42.
**Reading.** (a) R2 and R3 are as expensive as their silent leg until the ratio leg gets noisy (E 20 with tau 0.5: 26 to 40). (b) Clustering: rho 0 to 0.5 moves R3 and R2 from 20 to 30 and R1 from 38 to 48; in R2 and R3 that is the 10-percent cut stepping from 2 to 3 allowed silent slices, not a smooth design effect, and it is as large as the noise factor (26 / 20 = 1.3 for R3, 30 / 20 = 1.5 for R2), so clustering and ratio noise are of the same order there; in R1 noise dominates. (c) One slice per animal per arm removes the clustering term (rho 0 column) but costs 24 to 45 animals instead of 14 to 26: a laboratory choice. (d) Not computed: a cut above 10 percent, a different q0, other ratio cut-offs.

## 2. G2: slice budget with the extra window (`receipts/g2_budget_table.py`; reads the G3 receipt)
Windows per slice from brief 10.3 and addendum 1: time control 2; complete block 2; AMPAR arm 2 plus the competitive antagonist as last step (3); GluN2B and GluN2A arms 2 plus last step (washout of GluN2A is not stated, counted not washable, UNCONFIRMED); graded competitive series 5 (baseline, three levels, complete). Window = 22 or 61 minutes; drug stabilisation time is unmeasured and not counted, so rig hours are a lower bound on time and an upper bound on slices (every cut slice runs all its windows).

| Stage 1 of the addendum (time control, complete block, AMPAR arm) | cut slices (A1 + A2 + A3) | animals at 1.75 | rig hours, 22 / 61 min windows, without -> with extra window |
|---|---|---|---|
| 9 bursting per arm, all verified (the existing budget) | 11 + 11 + 11 = 33 | 19 | 24 -> 28 / 67 -> 78 |
| A3 sized by R3 (30 bursting, rho 0.5), all verified | 11 + 11 + 35 = 57 | 33 | 42 -> 55 / 116 -> 152 |
| same, verified share 0.68 (held block of 94 percent, SD 8.7) | 11 + 11 + 52 = 74 | 43 | 54 -> 73 / 151 -> 203 |
| same, verified share 0.45 (held block of 89 percent) | 11 + 11 + 78 = 100 | 58 | 73 -> 102 / 203 -> 283 |

Full list in priority order (proposal of SCI, ADV may veto; reference 9 per arm | AMPAR arms sized by G3 with v 0.68): tier 1 A1 to A3 (platform gate and the decisive AMPAR arm) 19 | 43 animals; tier 2 add A4 graded competitive series, A5 GluN2B, A6 GluN2A: 38 | 62; tier 3 add A7 (AMPAR at g about 0.5 and 0.8): 51 | 121; tier 4 add A8 GABA block alone and the GABA-block replicates of A3, of the competitive level and of A5 and A6: 82 | 176; tier 5 add the release-reducing control: 88 | 182.
**Which arms fall out first under a cap on animals:** the release-reducing control, then the GABA-block replicates, then the extra AMPAR levels, then GluN2A, GluN2B and the graded series; the time control, complete block and the AMPAR arm at g of at least 0.9 are never cut by priority. By cost the largest items are A7 (104 cut slices sized) and the two AMPAR arms at g of at least 0.9 (A3, A9a: 52 each), so a cap of 19 animals (the Stage 1 count of the addendum) fits only the time control and the complete block once A3 is sized by the rule. **Funder choices:** the cap and its unit (animals, rig hours, calendar). **Laboratory choices:** last step or group plateau for B in non-washable arms (the plateau saves the extra window and loses the same-slice definition), window length, stabilisation time, slices per animal.

## 3. G1: smallest pilot of the block curve on the fEPSP slope in the burst bath (`receipts/g1_g4_silent_ceiling.py`)
Held same-pocket data (Digby 2017, PMID 27838344; held audit `ampa_comparison_it41_20261109`): 80.5 percent (entorhinal, 5 cells, SD 8.7 from the printed SEM), 89 percent (barrel cortex layer V, 5 cells), about 94 percent at the top of one curve (3 cells); an SD is held only for the first. Per-slice verified share v = P(g at least 0.9), ASSUMED normal: at SD 8.7, v = 0.14, 0.45, 0.68 at means 0.805, 0.89, 0.94; at SD 4, 0.01, 0.40, 0.84. The mean needed for v = 0.80: 0.934 (SD 4), 0.973 (SD 8.7), above 1.0 (SD 12, unreachable).
**Pilot.** Curve slices, each carrying one cumulative ascending series at four exposure labels R/27, R/9, R/3 and R (fractions of the highest exposure the laboratory validates; ratios are placeholders, UNCONFIRMED), the fEPSP slope read at each step when stable (time to stable block per step reported), the burst rate between evoked stimuli recorded (does the stimulus disturb the bursts), plus 3 vehicle series slices for run-down of the slope. Slices from at least 3 animals, at most 2 per animal. **Stopping rule (decides "reachable" at label R; v0 = 0.30 against v1 = 0.75, both laboratory or funder choices):**
- Fixed plan: 9 curve slices, REACHABLE if at least 6 are verified (error 0.025 when v = 0.30, power 0.83 when v = 0.75); declared at v 0.18 / 0.45 / 0.68: 0.002 / 0.17 / 0.68. 12 slices in all with the vehicle series.
- Sequential, truncated at 12 (log-likelihood-ratio boundaries, error 0.05, beta 0.20): stop REACHABLE or NOT REACHABLE at the boundary, UNDECIDED at 12. At v 0.18 / 0.45 / 0.68 / 0.75: P(REACHABLE) 0.002 / 0.16 / 0.68 / 0.83, P(NOT REACHABLE) 0.99 / 0.72 / 0.21 / 0.11, mean slices 3.1 / 6.1 / 6.8 / 6.4. Worst case 12 plus 3 vehicle = 15 slices.
- NOT REACHABLE or UNDECIDED returns the decision to the funder or laboratory: lower the floor (the brief names about 0.85 to 0.9), or use another tool. The pilot cannot say anything about bursts.
- Clustering of the share by animal (rho 0.5) shrinks the effective slice number by 1.375; not simulated.

## 4. G4: SD range for the native-fraction cut-offs
Largest SD (percentage points) at which a difference D is resolved (two-sided 0.05, power 0.80, normal approximation with the small-sample term of brief section 5, which reproduces its table within one cell; 3 cells per animal, design effect 1 + 2 rho):

| Cells per type | D = 15, rho 0 / 0.2 / 0.5 | D = 10 | D = 20 |
|---|---|---|---|
| 12 | 12.6 / 10.4 / 8.5 | 8.4 / 7.0 / 5.7 | 16.8 / 13.9 / 11.3 |
| 18 | 15.6 / 13.1 / 10.7 | 10.4 / 8.7 / 7.2 | 20.8 / 17.4 / 14.3 |
| 33 | 21.4 / 18.0 / 14.9 | 14.3 / 12.0 / 9.9 | 28.6 / 24.0 / 19.9 |

The cut-offs (low, high, similar, larger) can be placed D apart only if the laboratory's pilot SD is below the table value for its cells per type and animal structure. Printed spreads for scale: 7.9 (PV-like) is reachable at 12 cells per type everywhere above; 15.4 (SST-like) at 18 cells only for independent cells; 21 (Mierau-derived, crude) needs 33 cells independent or 57 at rho 0.2. The cut-offs themselves and their intervals are the laboratory's to state before unblinding; not invented here.

## 5. Choices that are not SCI's
Funder: the cap and its unit; whether a verified block floor below 0.9 is acceptable; whether the AMPAR arm outranks the subunit arms. Laboratory: q0 and the 10-percent cut; window length and stabilisation; last step or plateau; slices per animal per arm (clustering against animals); the pilot SDs; exposure labels and amounts. No amount is recommended.

## 6. Limits
All spreads (tau, rho, q0, SD of g) are ASSUMED ranges, not held values; the model treats silence and ratio as independent given the animal; Poisson counts; normal g (bounded at 1); slices of one arm are simulated as sharing the arm; the "within 15 percent" reading is two-sided; the E1 rule (9 slices) is unchanged. Blind recompute: see the result file.
