# Design options for the pre-seizure pup brief (version 1.1): size, arm A4 and the block table

Hypothesis level. Not medical advice. Reference genotype class only. Mouse design; no drug, amount or schedule is recommended or implied.
Every number comes from `receipts/design_options.py` (output `receipts/design_options.txt`; exact integration, Monte Carlo with seed 398 where marked).
Inputs are the brief's own (7 pups per litter, one quarter knockouts, 8 per cell, margins, the 3-day window P9 to P12) and **no standard deviation is invented**:
effects and margins are in units of the within-group SD, or use the three SDs the brief itself names as break-even values (0.43, 0.64, 0.85). Anything labelled SCENARIO is a stated assumption, not a finding.
All tests are t tests (same size as the brief's permutation tests). Unit: animal (litter in the dam route), mouse.

## What the funder decides (the arithmetic does not)

| # | Decision | Options | What the arithmetic says |
|---|---|---|---|
| F1 | How far to buy "ABSENT" in A1 and A2 | accept 8 per arm; 16; 24; or a wider margin | 8 per arm shows equivalence in 0.23 of cases even if the true difference is zero. 16 is 0.74 only if the margin is a known 1.0 SD; with the margin tied to the pilot SD (the brief's rule) 16 gives 0.63 and 24 gives 0.82 |
| F2 | The margin itself | 1.0 SD (convention), 1.5 SD, or an absolute difference the laboratory calls worth acting on | This is a relevance judgement. The margin changes n more than anything else: 9 per arm at 1.5 SD, 18 at 1.0, 32 at 0.75 |
| F3 | Whether A4 is a decision arm or exploratory | decision arm (needs the untreated event rate first); exploratory | The suppression criterion is checkable only above a stated untreated rate (section 2) |
| F4 | Which rows of the block table are bought | the full table; only the rows that can be reached | At an A1 deficit of 1.5 SD only rows 3 and 5 reach 0.5 within 16 per cell (section 3) |

## 1. G1: reach of ABSENT (two one-sided t tests, true difference 0, unpaired, n per arm)

| n per arm | margin 0.75 SD | margin 1.0 SD | margin 1.5 SD | Stage 1 animals / litters if A1 and A2 take this n |
|---|---|---|---|---|
| 8 | 0.035 | 0.235 | 0.772 | 76 / 23 (brief) |
| 12 | 0.146 | 0.534 | 0.944 | 92 / 28 |
| 16 | 0.333 | 0.737 | 0.988 | 108 / 32 |
| 20 | 0.506 | 0.856 | 0.997 | 124 / 37 |
| 24 | 0.640 | 0.923 | 0.999 | 140 / 42 |

Smallest n per arm for power 0.80 (0.90): margin 0.75 SD: 32 (40); 1.0 SD: 18 (23); 1.5 SD: 9 (11). Smallest margin at which n = 8, 16, 24 reaches 0.80: 1.54, 1.06, 0.86 SD.
The 1.0 SD column reproduces the ADV-395 simulation (0.2338, 0.5368, 0.7355, 0.8558) within 0.003. A true difference of 0.25 SD lowers the 1.0 SD column to 0.21, 0.63 and 0.74 at 8, 16, 20.
For log DI (margin 0.64 log units), n = 8: power 0.76 if the between-animal SD is 0.43, 0.23 if 0.64, 0.04 if 0.85 (the brief's own break-even SDs); n per arm for 0.80: 9, 18, 31.

**A correction the brief should carry.** The brief fixes the standardised margin as 1.0 times the blinded pooled SD of the 10 pilot animals. That SD has 9 degrees of freedom (5th to 95th percentile 0.61 to 1.37 of the true SD), so the realised margin is uncertain. Averaged over that error the power at true difference 0 is **0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24 per arm** (not 0.23, 0.54, 0.74, 0.86). For the brief's questions R1, R2 and R4 (standardised margin) the pilot cannot choose n, because the rule makes the margin follow the pilot SD.

**Sequential option** (relevant where the margin is an absolute number, as for log DI 0.64). The first 5 pairs are already part of the 8, so the pilot adds no animals. From the blinded pooled SD of the pilot (s_b, genotype labels ignored), m_hat = absolute margin / s_b; n per arm = 8 if m_hat is at least 1.54; 12 if 1.23 to 1.54; 16 if 1.06 to 1.23; 20 if 0.94 to 1.06; 24 if 0.86 to 0.94; below 0.86 no equivalence claim for that readout (PRESENT or NOT SHOWN only). Operating characteristics (200,000 draws, true difference 0):

| true margin / SD | P(claim) sequential | mean n per arm (all draws) | P(no claim possible) | fixed n equal to that mean: P(claim) | fixed 8 | fixed 20 |
|---|---|---|---|---|---|---|
| 0.75 | 0.195 | 11.9 | 0.65 | 0.146 (n=12) | 0.035 | 0.506 |
| 1.0 | 0.624 | 15.0 | 0.20 | 0.695 (n=15) | 0.235 | 0.856 |
| 1.25 | 0.848 | 13.3 | 0.02 | 0.853 (n=13) | 0.537 | 0.975 |
| 1.5 | 0.918 | 10.7 | 0.00 | 0.920 (n=11) | 0.772 | 0.997 |
| 2.0 | 0.981 | 8.4 | 0.00 | 0.969 (n=8) | 0.969 | 1.000 |

The pilot-first option **does not dominate**: at equal expected animals it ties a fixed n for a true margin of 1.25 SD or more, loses 0.07 at 1.0 SD (the SD error of 9 degrees of freedom), and gains little where the margin is below 0.86 SD (it only tells you early that ABSENT is out of reach). Its value is that it spends 8 per arm where 8 suffice (margin 2 SD or more: 91 percent of draws stay at 8) and gives an early, cheap signal where equivalence is unreachable. Its costs: a second breeding and harvest wave (calendar, not computed from these inputs) and a size of the claim: with the true difference exactly at the margin, P(claim) is 0.049 at margin 1.0 and 0.060 at 1.5 (error 0.0005), so the rule as stated is not size-preserving at the larger margin; a corrected level would have to be computed before use.

## 2. G2: arm A4 (8 knockouts and 8 treated controls, harvest P12)

| Route | Extra animals | Litters | Unit of treatment | Suppression comparison |
|---|---|---|---|---|
| per pup, own litters | 16 | 5 (mean; 6 for 0.80, 7 for 0.90 chance of at least 8 knockouts) | animal, within litter | untreated A2 knockouts, 24 pup-days |
| per pup, shared with A2 (16 knockouts) | 16 | 10 (11 for 0.80, 12 for 0.90) | animal, within litter | same litters |
| dam treated | 16 or more | 9 (80 percent) to 10 (90 percent) for 7 litters that each have at least one knockout (8 for even odds) | **litter** | between litters only |
| no-suppression satellite | 0 | 0 | none | none: block-table rows that need A4 stay unreachable |

**Design effect when the litter is the unit (dam route).** ASSUMPTION: intra-litter correlation rho 0.1 to 0.5, nothing printed. m = 3.2 harvested animals per litter (16 animals in 5 litters): DE 1.22 to 2.10, effective animals per arm 6.6 to 3.8; the smallest standardised difference detected with power 0.80 rises from 1.51 (8 independent animals) to **1.70 (rho 0.1), 2.08 (0.3), 2.48 (0.5)**. With 8 litters (m = 2.0): 1.59 to 1.94; with 10 litters (m = 1.6): 1.56 to 1.77. Exact floors with litters as units: unpaired 5 per group 0.0040, 7 per group 0.0003; litter-matched 5 pairs 0.031, 7 pairs 0.0078 (the brief's 7-unit need stands). Within-litter allocation (per-pup route) is blocked by litter and is expected to be no worse than the baseline (not computed).

**Event rate that makes the suppression criterion checkable** (Poisson, equal pup-days, no overdispersion, so floors; criterion as in brief Section 4; window P9 to P12 = 3 days; 8 untreated knockouts = 24 pup-days):

| True suppression (treated rate / untreated rate) | untreated rate (events per pup-day) for P(criterion met) = 0.5 / 0.8 / 0.9 | expected untreated events at 0.8 | events per untreated pup over 3 days at 0.8 |
|---|---|---|---|
| complete (0) | 0.195 / 0.285 / 0.335 | 6.8 | 0.85 |
| 75 percent (0.25) | 0.35 / 0.62 / 0.82 | 14.9 | 1.86 |
| 50 percent (0.5) | 0.86 / not reached / not reached (maximum 0.53) | none | none |

Minimum untreated events: 5 (no treated event), 7, 9, 10 (three). Pooling the untreated knockouts of A2 and of the video satellite S1 (48 pup-days, an option the brief does not state) does **not** halve the rate needed: it needs 8, 12, 15, 18 events for 0, 1, 2, 3 treated events, and the 0.8 point for complete suppression moves only from 0.285 to 0.215 per pup-day (75 percent: 0.48). A suppression of 50 percent can never be shown with this criterion at this size.

## 3. G4: the block table (interaction power at 8, 12, 16 per cell)

SCENARIO readings, mine and provisional (the brief has none): six cells, n per cell, common SD, pooled over 6(n-1) degrees of freedom; PRESENT at one-sided 0.0125; "larger than A1" one-sided 0.05; "no change" a two one-sided test with margin half the A1 deficit e1; ABSENT a two one-sided test with margin 1.0 SD; "A4 smaller by at least half the extra deficit" a one-sided 0.05 bound, extra deficit x = 0.5 e1. e1 = 1.5 SD is the size 8 per arm just detects (1.507).
Interaction alone (one-sided 0.05, true extra deficit half of A1, 0.75 SD at e1 = 1.5): **0.274, 0.360, 0.438** at 8, 12, 16 per cell; for an extra deficit equal to A1 (1.5): 0.671, 0.823, 0.909. "Interaction not larger" (bound below half the A1 deficit, true 0): 0.274, 0.360, 0.438 (e1 = 1.5); 0.400, 0.528, 0.633 (2.0); 0.671, 0.823, 0.909 (3.0).

Joint power of each block-table row (all legs; Monte Carlo 200,000 per cell; per cell 8 / 12 / 16):

| Row (brief Section 8) | e1 = 1.5 SD | e1 = 2.0 SD | e1 = 3.0 SD | n per cell for 0.80 (e1 1.5 / 2.0 / 3.0; 60,000 draws) |
|---|---|---|---|---|
| Row 1 one block, seizure-independent | 0.00 / 0.00 / 0.00 | 0.00 / 0.05 / 0.18 | 0.25 / 0.55 / 0.76 | none to 48 / 40 / 20 |
| Row 2 two blocks (extra deficit x) | 0.05 / 0.10 / 0.13 | 0.12 / 0.17 / 0.22 | 0.24 / 0.34 / 0.43 | none to 48 / none / 48 |
| Row 3 one block, seizure-dependent | 0.17 / 0.45 / 0.68 | 0.22 / 0.54 / 0.75 | 0.26 / 0.56 / 0.76 | 20 / 20 / 20 |
| Row 4 age-dependent, not seizure-dependent | 0.00 / 0.00 / 0.00 | 0.00 / 0.05 / 0.21 | 0.11 / 0.37 / 0.62 | none / 40 / 24 |
| Row 5 no block at these ages | 0.08 / 0.33 / 0.57 | 0.08 / 0.33 / 0.57 | 0.08 / 0.33 / 0.57 | 24 / 24 / 24 |
| Row 6 amplification not removed | like row 1 | like row 1 | like row 1 | like row 1 |

Reading: at 8 per cell no row reaches 0.3 in any of the three scenarios; at 16 only row 3 (e1 of 2 or more) and row 1 (e1 = 3) reach about 0.75. Rows that contain "A4 no change" (rows 1, 4, 6) cannot succeed at all unless e1 exceeds about 7 / sqrt(n) SD (the margin, half of e1, must exceed about 1.7 times the standard error 2 / sqrt(n) of a difference of differences): 2.5 at 8, 2.0 at 12, 1.8 at 16 per cell, so they are nearly unreachable at e1 of 2 (0.00 to 0.21) and impossible at 1.5. Row 2 is capped by its weakest leg (A4 smaller by half of an extra deficit that is itself half of A1): the leg alone is 0.13 to 0.18 at 8 to 16 per cell and 0.27 to 0.44 at e1 = 3.

## 4. Predictions and their scoring

In `RESULT_ADV398_SCI_20261203.md` (section 2); the one finding that matters here: for the three block-table readings, neither a single weak leg nor the AND of several explains the low power on its own; in every unreachable row the weak leg is an equivalence or difference-of-differences leg, so the practical answer is to change which legs a row needs, not only n.

## 5. What I would take to the funder (arithmetic only)

1. Release the 5-pair pilot of A1 and A2 as ADV-395 proposed: it costs no extra animals, and its blinded SD is the only way to know which margin rows are reachable. It does not choose n for the standardised-margin readouts; the laboratory must write the absolute margin it calls relevant before unblinding.
2. Do not buy the full block table at 8 to 16 per cell. If the question that matters is "seizure-independent deficit present or not" (rows 1 and 3, and 5), a table with only those rows is reachable at 20 to 24 per cell (rows 3 and 5; row 1 needs e1 of 3 or more at 20).
3. Treat A4 as exploratory until the untreated rate of P9 to P12 is read from S1 and the first A2 litters; the criterion needs an untreated rate of at least about 0.29 events per pup-day (0.85 per pup over the window) for complete suppression, about 0.62 for 75 percent suppression, and cannot succeed for 50 percent.

## 6. Limits

All effects, margins and the intra-litter correlation range are SCENARIOS; no SD, effect or correlation was measured for this panel. Tests are t tests, not the brief's permutation tests; the equivalence legs need a dedicated check with permutation tests before use. The blinded SD is treated as independent of the final test statistic only through the simulation of the final sample (pilot animals included). The event criterion ignores between-animal overdispersion (so every rate above is a floor). Block-table readings are my provisional operationalisations. No calendar cost, no laboratory capacity and no cost in money were computed.
