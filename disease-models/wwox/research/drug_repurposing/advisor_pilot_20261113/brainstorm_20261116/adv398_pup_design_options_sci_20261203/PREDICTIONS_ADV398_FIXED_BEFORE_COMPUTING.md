# ADV-398 predictions, fixed before any number of this assignment was computed (SCI, 2026-12-03)

Hypothesis level. Not medical advice. No dose, regimen or exposure figure of any drug. Reference genotype class only.
Written after reading the brief (v1.1), ADV-390 `design_table.py` and its output, and the ADV-395 own checks
(`tost_reach.py`, `a4_events_needed.py`), and before writing the ADV-398 script. The only numbers I had seen are those
already printed in those files (ADV-395: TOST power at zero true difference 0.23, 0.54, 0.74, 0.86 at 8, 12, 16, 20 per arm
with margin 1.0 SD, 100,000 simulated draws).

## Two explanations for "the block table will mostly read not settled"

- **E1 (size-limited).** One weak leg limits each row, and that leg is limited by the ratio margin / SD and by n. Prediction:
  the row-level (joint) power is close to the power of its weakest leg.
- **E2 (structure-limited).** The rows are logical ANDs of three or more legs, each with its own sampling error, so the joint
  power is far below the weakest leg (near the product), and doubling n helps less than the legs suggest.
- Predicted observable that separates them: joint power from one Monte Carlo of the shared cells, against the minimum and the
  product of the single-leg exact powers. E1 holds if joint is within 0.05 of the minimum; E2 holds if joint is within 0.05 of
  the product and at least 0.10 below the minimum.
- Counterexample that would break E2: a row whose joint power sits within 0.05 of its weakest leg. Counterexample to E1: a
  row whose joint is below the weakest leg by more than 0.10.
- My expectation: E2 for rows 1 and 3 (two or three legs of similar size, correlated through the shared A2 cells), E1 for the
  two-block row if the interaction leg is the weakest.

## G1 (reach of ABSENT)

- G1-a. The exact power of two one-sided t tests at zero true difference reproduces the ADV-395 simulation within 0.01
  (0.23, 0.54, 0.74, 0.86 at 8, 12, 16, 20 per arm, margin 1.0 SD).
- G1-b. Margin 1.5 SD: power about 0.75 to 0.85 at 8 per arm; the smallest per-arm n with power 0.80 is 8 to 10.
  Margin 1.0 SD: smallest n for 0.80 is 17 to 19. Margin 0.75 SD: 30 to 34 (the n scales about as 1 / margin squared).
- G1-c. Sequential option (the first 5 pairs fix the blinded pooled SD, 9 degrees of freedom, then a stated rule on n):
  the pilot-first option does **not** dominate. It beats fixed 8 per arm in power whenever the true margin is below about 1.4 SD
  and beats fixed 20 per arm in animals whenever the true margin is above about 1.3 SD, but with 9 degrees of freedom the
  SD estimate misses by tens of percent, so its average realised power at a true margin of 1.0 SD is 0.65 to 0.80, below
  the 0.80 it aims at; and it cannot help below a true margin of about 0.8 SD, where more than 24 per arm are needed. Its real cost
  is calendar (a second breeding and harvest wave), which the inputs do not let me quantify. Blinded re-estimation keeps the
  type I error of the equivalence claim near 0.05 (checked at the margin, not assumed).
- G1-d. Stage-1 totals: raising A1 and A2 only to 16 per arm adds 32 animals and takes the Stage 1 litters from 23 to about 32.

## G2 (arm A4)

- G2-a. Per-pup route: 8 treated knockouts and 8 treated controls, about 5 litters if A4 has its own litters, 10 litters if A4 and A2
  share litters (16 knockouts); the paired test has its 7 units. Dam route: litters are the treatment unit; 7 litters with at
  least one knockout need 9 or 10 litters to be reasonably sure (per-litter chance of at least one knockout is 0.867).
  No-suppression satellite: 0 extra animals, and the three block-table rows that need A4 stay unreachable.
- G2-b. Design effect 1 + (m - 1) rho with m about 3.2 harvested animals per litter in A4 (8 knockouts plus 8 controls in 5 litters), rho 0.1 to 0.5
  (assumption, no printed intra-litter correlation): 1.2 to 2.1; effective animals per arm 3.8 to 6.6; the smallest
  detectable standardised difference at 80 percent power rises from 1.51 (8 per arm) to about 2.0 to 2.8.
- G2-c. The suppression criterion with 24 untreated pup-days (8 untreated knockouts, P9 to P12, 3 days) needs a rate of at least 0.21
  events per pup-day to reach even the 5-event floor on average, and an untreated rate of about 0.35 to 0.5 per pup-day
  for an 80 percent chance of passing if suppression were complete; much more if suppression were only 75 percent.
  Pooling the untreated knockouts of A2 and of the video-EEG satellite S1 (48 pup-days) halves the rate needed.

## G4 (interaction)

- G4-a. Reading the block table at an A1 deficit of 1.5 SD (the size that 8 per arm just detects): the age-by-genotype
  interaction has a standard error 1.41 times that of a single contrast, so at 8 per arm the one-sided power to show an extra
  deficit of half the A1 deficit is about 0.15, at 12 about 0.22, at 16 about 0.30.
- G4-b. Joint row power (all legs of the row) at 8 per arm: below 0.10 for row 1 (one block), below 0.15 for rows 2 and 3;
  at 16 per arm: below 0.40 for every row. So at 8, 12 and 16 per arm the block table mostly returns "not settled", and
  the table reads as a screening of gross differences, not a decision about one block versus two, unless the A1 deficit is
  at least 2 SD.
- G4-c. Which option the arithmetic favours: no n in the 8 to 16 range makes the block table decisive; the options that
  change the decision are (i) a narrower table (a single leg, e.g. only the sign of the interaction) at any n, or (ii) the
  pilot first, then a size chosen for the one reading that matters. I expect the arithmetic to favour the pilot-first release
  for A1 and A2 over a blind increase to 16 or 20 per arm, because the margin-to-SD ratio decides everything and is unknown.

## Delegate

One delegate, sonnet, effort medium, blind: it implements the same definitions independently from a text specification and
only afterwards reads my script; it never sees my output file. Expected: agreement to 0.01 on the exact powers; differences
of up to about 0.02 on the Monte Carlo rows (200,000 draws, a different seed).
