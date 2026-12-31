# Cycle 363 · A prediction from SUR1 depends on the electrical comparison

**Decision.** Keep the possibility of a channel effect mediated through baseline electrical properties open. Seek a size and partner control before interpreting a SUR1 association as KATP. Test a separate developmental explanation for an NAC effect on inhibitory recruitment.

**Adjustment.** [Prespecified sensitivity](design363.md), reusing the healthy mouse motor cortex cohort of [PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/). Leave out one entire mouse at a time. At +100 pA the 233 eligible Pvalb cells from 96 mice show small gains in predicting any spike in the initial 100 ms from Abcc8 and Kcnj11 together. Brier gain vs identity and technical features is 0.00533/0.01259 for exon / exon plus intron measurements. It is 0.00626/0.01334 with initial voltage added. With voltage and negative-sweep properties available it is −0.00105/−0.00007. In 881 of 1,000 mouse resamples the last comparison gives a smaller gain than identity alone under both RNA definitions. Correlated passive features could be mediators or proxies for a different cause. Intracellular ATP and phosphocreatine were supplied during whole-cell recording. A test of native metabolic gating is outside this preparation.

**Subunit and transfer.** Abcc8 alone improves the +100 pA prediction in both RNA definitions for 819/1,000 resamples against identity, 468/1,000 after passive adjustment. The gain for the poorer RNA definition is 0.00659 (resampled 2.5–97.5 percentiles −0.00329 to 0.02328) and 0.00128 (−0.00448 to 0.01047), respectively. Require gains at all three currents (60/100/140 pA) and both definitions and the counts fall to 106 and 34. Abcc8 improves prediction of log resistance measured on separate negative sweeps by 2.30/4.58% and log(1 + early count) by 1.63/4.44%, with negative slopes. Kcnj11 alone and Kcnq5 alone increase Pvalb entry loss at +100 pA in both definitions before and after passive adjustment. The Abcc8 gain after adjustment is negative in Sst but positive in IT. This does not isolate a particular conductance or identify a WWOX response.

**State.** [Developmental sensitivity](baseline363.md), [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/). Across 90 correlated adjustments for interneuron maturation markers, cortical Kcnq5 point estimates remain higher and Gpx1 lower in Wwox guide profiles. The lowest Kcnq5 estimate omitting a litter crosses one. Marker adjustment cannot establish the state of the net surrounding a cell.

**Alternative route.** [Targeted checks](baseline363.md) of [PMID 31780643](https://pubmed.ncbi.nlm.nih.gov/31780643/) and [PMID 33945789](https://pubmed.ncbi.nlm.nih.gov/33945789/). Distinguish correction of puncta or perineuronal staining from restoration of synaptic drive to a defined cell and the inhibition it delivers. Test sulfate availability separately from rapid sulfide signaling and glutathione synthesis. No functional WWOX combination result.

## Replay

From [361](common361.md) SCRATCH with one BLAS thread, run [external363.py](external363.py) CACHE SCRATCH OUT, [direction363.py](direction363.py) SCRATCH OUT, [current363.py](current363.py) SCRATCH OUT, then the latter SCRATCH BLOCKS 0 1001 and BLOCKS OUT. Block ranges can be split without overlap. Index 0 is the original cohort. The paired resamples use mouse multiplicities for training and held-out losses. Higher gain favors adding the feature. Remove is the gain against identity less that after adding passive features. Both rows use the minimum across the two definitions within each resample. Counts measure sensitivity to sample weighting, not a probability of true effect.

[Coverage](external363.tsv) · [Direction](direction363.tsv) · [Fixed comparisons](current363.tsv) · [Mouse resampling](resample363.tsv) · [Marker sensitivity](bands363.tsv).

## Next four

1. Does developmental sulfate supply reproduce an NAC effect, and does the timing distinguish it from rapid sulfur signaling?
2. Do sulfate activation, matrix sulfation and PV markers behave similarly after Wwox loss and reduced sulfate transport?
3. Could Abcc8 track a passive size difference or a channel partner other than Kir6.2?
4. Which functional or tracing result would distinguish a change of matrix substrate supply from an acute intrinsic effect?
