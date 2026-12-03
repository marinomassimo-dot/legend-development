# ADV-380 predictions, fixed before the delegate was dispatched and before the three briefs were re-read for this task (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no drug amount anywhere.

Basis: what I had read when I wrote this was ADV-365 section 3 (the three measurement rows and what each outcome would show) and the assignment text, nothing of the brief bodies. The predictions are my top three failure reasons per measurement, each written as a reason the measurement was done and was uninformative or misleading. A delegate list that does not contain a prediction is a miss of mine or an item the briefs already settle; both get reported.

## Measurement 1: RNA outcome of c.410G>A (brief ADV-369)

- **1a (assay cannot see the product).** The aberrant product is a frameshift and is removed by nonsense-mediated decay in the cell, so a "normal-looking" band set is only the surviving normal transcript; or the minigene lacks the downstream exon junctions that trigger decay and so reports splicing but not the fate of the product.
- **1b (wrong cell type / host).** Exon 5 inclusion in a non-neuronal host (or in a minigene backbone with non-native flanks) differs from the tissue that matters (brain), so a normal outcome does not exclude a tissue-specific lesion and an aberrant outcome may be a reporter artefact.
- **1c (readout does not map to the premise).** "RNA normal" is read as "folded missense protein exists"; it only removes one alternative. Partial outcomes (a mixture of included and skipped product) have no pre-set threshold for what counts as aberrant, so the decision tree cannot be applied.

## Measurement 2: P13 to P17 slice panel (brief ADV-373)

- **2a (wrong line, age or genotype).** The platform is the neuron-targeted deletion line (recombination timing and mosaic completeness unverified per slice) while the premise concerns the germline null or the human genotype class; age is called in whole days across litters whose development differs, so the "P13 to P17" window mixes subunit stages.
- **2b (underpowered by printed variances).** The two printed baseline burst rates disagree (2.29 and 0.84 per minute), the burst is an all-or-none event with few counts per slice, and slices of one animal are not independent, so a per-slice discrimination between block fractions needs more animals than a one-laboratory feasibility run offers.
- **2c (readout does not map to the premise).** Ifenprodil sensitivity is read as "GluN2B composition" (triheteromeric receptors are partly sensitive; a zero-Mg burst depends on network and on GABA as much as on NMDA receptors), so a cell-type difference in block fraction may reflect drug access, washout or slice health, and the zero-Mg burst may not stand for any seizure state.

## Measurement 3: pre-seizure pup cohort with per-animal tissue panel (held pup brief)

- **3a (the window is not pre-seizure or the genotype is incomplete).** Onset is unrecorded below P14 in the germline null (the "P9" is for the other line), so a "pre-seizure" cohort may include silent seizures; deletion completeness per animal is scored in tissue that is not the tissue read.
- **3b (confounded by body state, litter and handling).** Knockout pups differ in size, feeding and glucose; litter, sex, time of day and time to freezing alter phospho-readouts and sterol markers, so a genotype difference may be nutritional or agonal, not pathway-intrinsic; with litter as the true replicate the nominal n is smaller than the animal count.
- **3c (bulk tissue and phospho-readouts do not map to the premise).** Phospho-state of a kinase is not its activity, and a whole-region panel is dominated by neuronal composition, so a null result at P7 to P8 is expected whether or not a cell-type-specific pathway difference exists (oligodendroglial lineage is a minority cell fraction at that age).

## Cheaper or earlier discriminating steps I expect to name (fixed now)

- For measurement 1: nothing replaces the RNA read (ADV-368), but public RNA-level evidence for the same variant class (a reported carrier RNA, a public minigene or saturation splicing dataset covering the first base of an exon) and a held-by-DOI check are the cheapest things to try first; I expect a "not found after" outcome.
- For measurement 2: a public cell-type-by-age expression table for the receptor subunits in mouse neocortex (computation or public data) discriminates the cell-type-composition part of P3 without a slice; the printed Mierau 2004 numbers still need a full-text route.
- For measurement 3: the germline-null onset question can be narrowed from the held literature (any recording below P14) before any pup is bred; I expect none.
