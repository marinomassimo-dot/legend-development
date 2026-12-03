# ADV-403 predictions, fixed before any number of this assignment was computed (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen,
concentration or exposure figure of any drug. Written after reading the brief (sections 2.3, 2.5, 5, 10.3), the addendum
(sections 1, 5, 6, 7), the ADV-399 result and ADV-377 / ADV-398 as method models, and before writing any script of this folder.
The only numbers in my head are the ones printed in those files, plus arithmetic done by hand below.

## G3: rate-ratio condition of the decision rules

Rules (printed): R1 brief 2.3 "graded mapping rejected": at least 30 percent of baseline-bursting slices silent AND survivors within
15 percent of baseline rate. R2 brief 2.3 "threshold mapping rejected": at most 10 percent silent AND median rate ratio 0.65 or lower.
R3 addendum 5 "E2 retained, AMPAR hypothesis ended": at most 10 percent silent AND median rate ratio 0.65 or higher.

Two explanations for the cost of the joint rule:
- **E1 (clustering-limited).** The animal-level correlation of slices (design effect 1 + 0.75 rho, up to 1.375) is the main multiplier; the
  rate-ratio leg adds little.
- **E2 (leg-structure-limited).** The cost is set by the weakest leg: the silent-share leg (a threshold of 10 percent sitting at or near the
  assumed noise silence q0) or the ratio leg (counting noise plus between-slice spread), not by clustering.
- Predicted observable: for each rule, n(rho 0.5) / n(rho 0) against n(E 20 events, tau 0.5) / n(E 50 events, tau 0.25). E1 holds if the
  first factor is the larger; E2 if the second is.
- Counterexample to E2: a rule whose rho factor exceeds its noise factor.

My expectations:
- G3-a: **E2 holds for all three rules.** rho factor 1.2 to 1.4 (below the 1.375 of the design effect plus Monte Carlo error); noise factor
  1.3 to 2 or more.
- G3-b: **R3 cannot reach power 0.80 at q0 = 0.10 at any n** (the threshold "at most 10 percent silent" equals the assumed noise silence;
  the binomial ceiling is about 0.74 and falls to about 0.58 at large n). At q0 = 0.05 the silent leg alone has a sawtooth power in n and
  the stable minimum is about 20 bursting slices (not 9), because "at most 10 percent" admits 1 silent slice only from n = 10 and 2 from n = 20.
- G3-c: **R1 (survivors within 15 percent) is the most expensive rule**: at E = 20 events and tau = 0.5 it needs more than 60 bursting slices
  or is unreachable inside n = 60; at E = 50 and tau = 0.25 about 25 to 40.
- G3-d: R2 and R3 are silent-leg-limited at tau 0.25 (the joint n is within 20 percent of the silent-leg-alone n) and ratio-leg-limited
  at tau 0.5 with E = 20.
- G3-e: animals: the arm needs at least 24 knockout slices at the 0.857 bursting share and 14 or more animals at 1.75 per animal per arm,
  against 11 slices and 7 animals for the sized-by-silence reference of 9.

## G2: slice budget with the extra window

- G2-a: **the extra window costs rig time, not slices or animals**: each non-washable arm goes from 2 to 3 windows (+50 percent), the
  Stage 1 set of the addendum (vehicle, complete NMDAR block, AMPAR arm) from 6 to 7 windows per slice triple (+17 percent);
  animals unchanged.
- G2-b: the budget grows mainly through (i) the G3 sizing (more bursting slices for the AMPAR arm than 9) and (ii) the share of AMPAR-arm
  slices that reach a verified g of at least 0.9 (G1). With the held block means as the per-slice mean and the only held SD (8.7 points,
  entorhinal, from SEM times root n) the per-slice verified share is about 0.18, 0.45 and 0.68 at means of 80.5, 89 and 94 percent.
- G2-c: **if the budget is capped, the arms that fall out first are the GABA-block replicates of the non-washable arms and the
  additional AMPAR levels (g about 0.5 and 0.8)**; the platform gate (time control, complete block), the AMPAR arm at g of at least 0.9
  and the graded competitive series stay. The cost order (windows times slices) puts the GluN2B and GluN2A arms between them.
  This ordering is SCI's proposal from what each arm discriminates; the cap itself belongs to the funder.

## G1: pilot of the block curve on the fEPSP slope

- G1-a: the per-slice rule (point estimate of g at least 0.9) needs a mean of at least 0.9 + 0.84 SD for a verified share of 0.80:
  0.973 at SD 8.7 (above the best held datum of about 94), 0.934 at SD 4. So reachability of share 0.80 depends on the SD of the fEPSP slope
  block, a number nobody holds.
- G1-b: the smallest fixed plan at the top exposure label with error 0.05 (declaring "reachable" when the true verified share is 0.30)
  and power 0.80 (when it is 0.75) is 9 curve slices (cut-off at 6 or more verified), from at least 3 animals; a truncated
  sequential rule lowers the mean number to about 5 to 7 but keeps the worst case at 9 to 12.
- G1-c: a pilot returns "not reached" more often than "reached" at the held means.

## G4: SD range for the native-fraction cut-offs

- G4-a: a 15-point difference at 18 cells per type is resolvable at independent cells (rho 0) for an SD up to about 12 to 14 points
  and at rho 0.5 with 3 cells per animal (design effect 2) for an SD up to about 9 to 10.
- G4-b: of the three printed spreads (7.9, 15.4, 21 points), only 7.9 is reachable at 18 cells per type at any rho; 15.4 needs about
  36 to 70 cells.

## Scoring rule

Each line is scored hit / miss / partly in the result file, failures first.
