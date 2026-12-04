# ADV-443 predictions, fixed 2026-12-04 before any computation and before opening the ADV-440, ADV-398, ADV-403 result files or the joint plan

Hypothesis level, research use only. Not medical advice. No dose, amount or exposure figure. No individual detail.
State of reading at the time of writing: both briefs read in full (pup brief sha-256 prefix 7e8d8fe7, slice brief bcda111a, both unchanged since ADV-440 read them); nothing else opened. Duplicate check by content: `grep -i "current values"` in both files returns nothing; no box exists.

## Cell 1: reach limit of the pup brief (two explanations, predicted observable, counterexample)

- E1: the difference between section 8 (0.23, 0.54, 0.74, 0.86 at 8, 12, 16, 20 per arm) and section 16 (0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24) is entirely a change of basis: section 8 treats the 1.0-SD margin as known; section 16 takes the margin from a 10-animal pilot (9 degrees of freedom), whose sampling error costs power.
- E2: the difference is simulation noise or a change of test (permutation against t), with the same basis.
- Predicted observable under E1: my own exact numerical integration (two one-sided t tests, true difference zero) gives the known-margin series within 0.01 of section 8 (0.235 at 8 per arm) and the pilot-margin series within 0.01 of section 16, and the pilot series is lower than the known series at every size, by a gap that shrinks with size and is largest around 12 to 16 per arm (0.07 to 0.12).
- Counterexample to E1 (would favour E2 or a third basis): the known-margin series differs from section 8 by more than 0.02 at any size, or the pilot series is not below the known series.
- Nested pilot: the brief's own pilot is the first 5 pairs of the 8 (section 7 item 3), not extra animals. Prediction: a simulation that nests the pilot in the study data (positive correlation of pilot SD and study SD) gives a reach at 8 per arm that is higher than the independent-pilot figure by 0.02 to 0.08 and the gap shrinks with size. If the nested and independent figures differ by less than 0.01 the nesting question is moot.
- Basis of the brief's own design: the pilot basis (section 7 item 3 and section 8 both fix the standardised margin "in units of the blinded pooled SD of the pilot animals ... fixed and recorded before unblinding"). Prediction: the per-arm numbers for power 0.80 at margins 0.75, 1.0, 1.5 SD on the pilot basis are about 41, 24 and 11 (the older known-margin figures 32, 18, 9 reproduce to within 1).
- Section 8 log-DI figures: the margin there is absolute (0.64 log units), not tied to the pilot; prediction that they reproduce on the known-margin basis (0.76, 0.23, 0.04 at true SD 0.43, 0.64, 0.85 and 8 per arm) and that they remain valid as a function of the true SD, but that the pilot SD only estimates the true SD, so the brief should restate them as conditional on the true SD. Counterexample: they do not reproduce.

## Cell 2: control classes of the pup brief

- From the section 3 cross (one parent Cre-positive and floxed/wild-type, the other floxed/floxed), Mendelian expectation: four classes at one quarter each: Cre-positive floxed/floxed (the knockout), Cre-positive floxed/wild-type, Cre-negative floxed/floxed, Cre-negative floxed/wild-type. No Cre-positive wild-type/wild-type pup can occur (the second parent has no wild-type allele). Prediction: the three non-knockout classes named in section 4 are all producible and the Cre-positive wild-type class of section 15 (Breton's S-WT) is not.
- Producing that class needs both parents to carry a wild-type allele; prediction: with one Cre-carrying parent the knockout share falls from 0.25 to 0.125, so litters for 8 knockouts rise from 5 to 10 (7 pups per litter, rounded up), and with both parents carrying Cre the transgene dosage becomes mixed (a new confound for the laboratory to judge).
- "Optional" (section 15) against "included" (section 4): prediction that the Cre-negative floxed/floxed pups cannot be avoided in this cross (a quarter of every litter), so the real choice is only whether they enter the pooled control class and the pairing list, which can be decided before pairing lists are drawn, not before breeding. Counterexample: if the cross has no Cre-negative floxed/floxed class.

## Cell 3: slice Stage 1

- Prediction: at least four distinct Stage 1 definitions are readable in the slice brief itself (section 10.3 table row Stage 1; the table's last row with 11 or 22 bursting slices at the middle level and 4 at the other four; the series-slice sentence below the table with 13 + 13 slices and 15 animals; section 12's 33 and 19 compared with 57 and 33), and "33 slices and 19 animals" is the last table row and the baseline quoted in section 12.
- Prediction: the joint plan v1.2.1 and the ADV-403 sizing use the table-row definition with five arm-levels (time control, complete block, three graded levels), not the series-slice one.
- Two explanations for the 57 and 33 of section 12: (H1) it follows from the ADV-403 script by a rule that can be stated (for example a bursting-slice target per arm-level divided by 0.857); (H2) it is an arithmetic product without derivation (3 x 19 = 57, 57 / 1.75 = 32.6, rounded to 33). Predicted observable: under H1 my own recomputation from the printed inputs reproduces 57 and 33 with a stated rule; under H2 no printed combination of the inputs gives 57 other than 3 x 19, and the figure is withdrawn. Counterexample to H2: a rule from the sheet that gives 57 directly.

## Decision (what changes)

Whether each brief goes to a partner with a Current values box. Validation rule is written at the end of the result file.
