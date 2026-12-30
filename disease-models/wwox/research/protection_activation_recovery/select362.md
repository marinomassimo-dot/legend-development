# Cycle 362 · How much do markers add at the same input?

**Decision.** Carry forward an early KATP question, withhold a prediction from RNA alone. Adding many plausible mechanisms at once can make predictions worse. Check whether electrical adjustment removes an effect mediated through baseline state. Keep synaptic input distinct from intrinsic activation in the NAC assessment.

**Channel families.** [Predefined comparison](design362.md), [PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/), 235 healthy mouse cortical Pvalb cells from 96 mice, 100 pA. First and last 100 ms of a 600 ms pulse. Compared with technical and identity features, including passive measurements reduces entry Brier loss by 0.12108 to 0.12724. All 2,000 mouse resamples favor that addition. Kcnj11 and Abcc8 together reduce that remaining loss by 0.00150 with exons and 0.00244 with introns included. The respective sensitivity ranges span −0.00884 to +0.01324 and −0.00801 to +0.01611. Only 50.4% and 61.8% of resamples improve. With the original mice and 100 additional splits, training selects KATP for about 62% and 74% of held-out mouse weight, yet the selected approach on average fails to beat passive only. Selecting a panel often is not evidence that it is needed. Kv7 reduces neither initial loss in the prespecified split. RNA is an imperfect proxy for channel activity.

**Redox increment.** Compare sulfur or GSH markers with the best of seven alternatives chosen inside each training set, including passive alone. Initial entry Brier losses increase by 0.00534 or 0.00415 respectively with exons. The direction persists when adding introns, for the late outcome, and across the mean of the 100 additional partitions. More than half the mouse resamples show no improvement for every such comparison. Sparse counts, penalty choice and noise can mask useful individual predictors. This is a challenge to prediction in a healthy preparation, not a null test of biochemical action during stress.

**Observed entry.** For late output the passive model loss is 0.13113. Offering the same model the initial spike count reduces the loss to 0.07211. At that point KATP increases loss by 0.00386 or 0.00435. This is an updated prediction within the same pulse. Early activity may itself depend on KATP, so conditioning on it could remove a meaningful contribution. The short-term persistence endpoint is not a second response.

**Synaptic alternative.** [Recalculation and primary locators](inputs362.md), [PMID 36345724](https://pmc.ncbi.nlm.nih.gov/articles/PMC9642999/), rat nucleus accumbens. NAC-associated changes in per-cell miniature excitatory current amplitude differ by +3.56 pA between D1 and D2 cells while intrinsic curves show no clear difference. Animal-level uncertainty cannot be recovered. The two human evoked components in [PMID 22036036](https://pmc.ncbi.nlm.nih.gov/articles/PMC3290754/) also move in different directions. Neither establishes that NAC adjusts an intrinsic channel in WWOX. Test the direction of the incoming signal as well as output. A directional improvement in a single waveform component cannot outweigh a worse second output.

## Replay

[Code](grouped362.py) and [all 60 comparisons](grouped362.tsv). Generate [fixed inputs](common361.md). Set one BLAS thread. Run SCRATCH BLOCKS 0 2101, optionally in disjoint half-open ranges, then BLOCKS OUT. Index 0 is the fixed split, 1–2000 the paired mouse resamples, 2001–2100 additional split allocations without resampling. All resampled copies are in one fold. Every eligible cell is predicted by a model fitted without its mouse. Training gives each cell its mouse multiplicity. Loss averages within mouse, then across mice. Positive delta favors the addition. The fitted probability scale can vary across contexts. [Supplementary rat analysis](relay362.tsv) and the prediction study have no shared animals.

## Next four

1. Could conditioning on passive properties remove a KATP or Kv7 signal that acts through initial state?
2. Which subunit, dose of electrical input or cell class explains a reproducible increment, if any?
3. Does the Kcnq5 shift persist under a development-related marker comparison built only from control profiles?
4. Is there direct evidence that a precursor changes transmission onto an inhibitory cell independently of an intrinsic current?
