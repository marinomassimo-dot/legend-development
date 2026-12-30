# Cycle 350 · Selection can manufacture a better pair

**Decision.** Keep Kcnb1 and Acan for a stronger prediction check. A marker pair can beat a random comparison while losing to a pair chosen after inspecting the same outcomes. This is not a treatment combination.

**Matched pairs.** Revisit the [PMID 33184512](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/) cohort in [349](challenge349.md). With groups held out by mouse, the two exon markers improve prediction of interval variability by 6.07% versus passive and transcript-type controls. Randomly drawing a marker from each expression-matched pool gives 498 distinct pairs in 500 draws. None matches that gain. These are comparison genes, not known negatives. No independent biological cohort is added.

**Count selection.** Restrict to zero Wildness in the authors' features, meaning no change in count at the artifact check in the [notebook](https://github.com/berenslab/mini-atlas/blob/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/code/preprocess-ephys-files.ipynb). The gain becomes 7.98% in 220 cells from 90 room mice and 32.56% in 10 cells from five warm mice. This removes one selection concern. It does not impose a common input level or rule out differences in maturation.

**Cell families.** Refitting the same models within each family, the full two-marker result is −1.19% in 208 IT cells and +1.73% in 232 Sst cells for room recordings. Only six and 13 detect Acan compared with 83 of 246 Pvalb cells. Different detection rates limit a specificity claim. An RNA signature does not establish a functional perineuronal net.

**Selection.** Draw six candidates per side, then choose the best single marker in each pool on the same held-mouse scores. Five of 500 draws match or beat 6.07%. Picking the highest-scoring member of each full 200-gene pool yields 7.94%. The second procedure deliberately reuses validation outcomes. It illustrates the scope for bias and cannot determine the actual search breadth of this research program. All tests use the same source and fixed ridge penalty.

## Public replay

[Code](selection350.py) · [500-draw summaries](selection350.tsv) · [cell family comparisons](family350.tsv). Supply the same CACHE OUT as 348. The simultaneous two-feature solution is checked against the earlier independent model implementation. The random seed is 20261230. Reported counts are descriptive and not inferential probabilities.

## Next four

1. If marker selection only uses training animals, does predictive gain survive on unseen mice?
2. Which markers recur across the training folds when redox, channel and recipient candidates compete?
3. Does a pre-specified pair transport to intact held-out batches as well as held-out mice?
4. How would a weak or negative result change the compound comparison?
