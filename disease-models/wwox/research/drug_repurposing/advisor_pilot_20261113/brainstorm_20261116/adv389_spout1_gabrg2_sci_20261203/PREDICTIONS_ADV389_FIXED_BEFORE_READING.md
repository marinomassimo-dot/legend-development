# ADV-389: predictions fixed before reading either paper's methods (SCI, 2026-12-03)

Written after reading only: the ADV-379 abstract-level rows for the two papers, the ADV-365 premise row P2 and panel row 4, and the held Q230P designs (`analysis/q230p_minimum_discriminator_20260922.md`, sections 0 to 6). No methods, figure legend or result text of either paper had been opened. Hypothesis level; nothing here is medical advice; no individual-level detail; no drug amount.

## Comparator defined first
For each paper and each variant: which perturbation was applied (translation block, transcription block, proteasome block, lysosome block, temperature, tag or overexpression), which readout (protein in which fraction, transcript, half-life), which replicate unit (independent patient line, independent transfection, technical lane) and species or system. The held reference is the minimum set of the Q230P design: total no-spin lysate, soluble, denaturing-recovered pellet, a lysosome block and a proteasome block with a transcript measure on the lever arms, antibodies with stated epitopes, a detection floor, a null line. A paper "separates" synthesis from degradation only if a perturbation that changes one and not the other is applied with its readout.

## Two explanations for what the papers will look like
- **E-A (steady state only):** both papers report steady-state protein loss from the variant and rely on structure prediction or an inference from "transcript normal"; neither applies a perturbation that separates synthesis from degradation. A cautionary parallel to the single P2 endpoint.
- **E-B (a separating perturbation exists in at least one):** at least one paper runs an inhibitor or chase arm, so a template exists.

Favoured: E-A for SPOUT1 (patient fibroblasts, clinical-genetics journal), about 0.65; E-B for the GABRG2 preprint (a proteostasis paper whose abstract already names proteasome and ER chaperone activity), about 0.6.

## Predicted observables (before reading)
1. SPOUT1 (PMID 43079048): protein reduced by Western of a lysate, 3 families as the unit n; transcript measure present (60%); cycloheximide chase 15%; proteasome or lysosome inhibitor 25%; soluble/insoluble split 5%; matched-expression overexpression arm 20%. "Fewer nuclear aggregates" is an immunofluorescence count, not a fractionation.
2. GABRG2 preprint: high-molecular-mass species by native or non-reducing gel; proteasome activity assayed on lysate (fluorogenic) rather than on the variant; inhibitor arm on the variant 50%; cycloheximide or pulse-chase on the variant 25%; pellet fraction 60%; transcript level 70%. The variant is a truncation, so quality-control degradation of a truncated product is the default reading.
3. Neither paper reports a nascent-synthesis (pulse-label) measurement: 85%.
4. Neither paper carries all five elements of the held minimum set (total no-spin lysate, soluble, denaturing pellet, both block classes with transcript on the lever arms, a stated detection floor): 95%.
5. At least two of three held-design elements (no-spin total lysate beside the split; stated detection floor; stated epitope) are absent in each paper: 70%.

## Counterexample sought (SDR-class destabilising missense)
Prediction: reachable in open full text for at most one or two proteins (a short-chain dehydrogenase or reductase with a published patient missense and a turnover or block experiment). Expect the best match to be a metabolic-enzyme paper, not a neurological one, separating routes with proteasome or lysosome blocks and rarely with a chase or pulse. A counterexample to my E-A would be an SDR-class paper that runs a pulse-chase on the variant: it would show the separation is routine in the class and its absence from WWOX work is a choice. If none is reachable, that is a negative recorded with date, query and corpus, not "none exists".

## What would change my reading
- SPOUT1 shows a transcript level and a block arm: the "one endpoint" description in ADV-379 (abstract level) was incomplete and the paper moves from cautionary parallel to template.
- GABRG2 proteasome activity shown only in the wild-type background describes the truncation's effect on the machinery, not the route of the variant's own clearance.
