# ADV-603 prediction, fixed 2026-12-08 before any cited source was re-opened

Research use only. Not medical advice. No dose, regimen or concentration of any drug appears here.
What had been read before this file was written: the ADV-603 brief, the three scorecard rows, ADV-599 README, ADV-602 RESULT.md,
ADV-600 02_second_stop_and_checks.md and the Fig 7 quantification README (held extractions, not the papers).

## Two readings for the audit as a whole
- **E1 (the tiers hold):** each A-tier basis statement is reproduced at the cited panel, with the printed unit and species, and
  the only errors are small (wording, a number carried through a summariser).
- **E2 (a tier rests on a reading, not on the panel):** at least one statement that makes a tier what it is reads differently at
  source (a different unit, a missing comparison, a number read by this repository from bars).
Predicted observable: at least one of the three rows loses a tier or a qualifier under E2. Counterexample to E2: all 3 rows
reproduce statement by statement.

## Row-level predictions (made from the scorecard text alone)
1. **Ethosuximide, A4.** The A4 text in ADV-599 is "genotype-compared arm in a WWOX-deficient animal" and its A3 text is "arm
   without genotype specificity". Fig 7b has the drug in all three genotypes, marked significant only in the null, but a
   "not significant" mark is not a test of difference between genotypes. PREDICT: reproduced as an arm in the null (6 per arm,
   provoked score), NOT reproduced as genotype-specific; so A4 stands only under the reading "arms exist in every genotype",
   and A3 under the reading "specificity shown". Independent origins: 1.
2. **Memantine, A2c.** PREDICT: the d-APV result is reproduced at PMID 34634460 as slices from a P13-P17 neuronal-null cohort;
   the replicate unit is the slice (or the animal) and is small; memantine appears nowhere in the paper's experiments.
   Independent origins: 1 (one laboratory).
3. **Clemastine, A2t.** PREDICT: the figure numbers (about 55 vs 180 myelinated profiles per field, P17) are reproduced in
   direction but the unit is a field or an animal-level mean, not a per-animal count; the 0.74 ms is a bar reading of this
   repository, not a printed value. Independent origins: 1.

## ADV-602 corrections and the ADV-600 variance
- PMID 36779245 Table 2 Patient 6 lists ethosuximide: PREDICT yes, among many drugs, no outcome tied to it.
- Topiramate case (PMID 39101447): PREDICT one of the two three-month intervals was on topiramate.
- The A2 rule (ADV-599 README section 1) reads "human WWOX case/cohort listing the drug": PREDICT the six named compounds are
  under-tiered under that wording if ADV-602 listings are right; whether a listing in a case of a different publication counts
  is not stated in the rule.
- Variance: PREDICT the ADV-600 arithmetic reproduces (183-318 vs 95-141) but the 95-141 figure rests on a wild-type arm of
  Fig 7b with only 37 of 60 minutes readable and a selection toward minutes where the arms differ (the held bracket excluded
  that arm for this reason). So the "own arm gives 95-141" is a lower, biased bound, not a replacement; the honest statement
  is a range whose lower end is not safe. Counterexample: the full 60 minutes of the 7b wild-type PTZ series can be read.

## What would change the next step
If ethosuximide A4 -> A3 because specificity is not shown, ethosuximide stays first only by the weaker claim "a drug arm in
a WWOX-null animal exists", and the foundation bar is still not reached on any clause.
