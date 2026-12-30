# Cycle 351 · Choosing a pair without seeing the test animals

**Decision.** Preserve Kcnb1 and Acan for an independent replication. Downgrade confidence that a search on these data can reliably nominate the best pair. Neither marker identifies a treatment response.

**Nested choice.** Reuse the public [PMID 33184512](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/) cohort from [348](function348.md). In 246 Pvalb cells from 96 mice at room temperature, choose the two best individual predictors from 14 features using five inner mouse folds. Use them jointly on the outer test animals. Over ten partitions with eight outer folds each, the median reduction in mouse-weighted mean squared error for interval variability is −0.83% (range −10.27 to +5.42%). The baseline includes passive properties and cell type. Scores are descriptive across overlapping partitions.

**Recurrence.** Kcnb1 and Acan are selected together in 50 of 80 outer folds. Kcnc4 and Acan follow in nine. Recurrence and accuracy answer different questions. One marker could substitute for a broader cell state. The candidate panel was informed by prior analysis of this same dataset.

**Batch.** Leave out each of 11 sequencing batches and exclude training animals represented in the test batch. The adaptive procedure loses 5.74% relative to baseline. The pair fixed after earlier screens gains 4.79% versus 2.68% for Kcnb1 and 2.08% for Acan alone. This is a sensitivity check on a post hoc choice. It cannot provide fresh validation.

**Implication.** Neither a redox pair nor a matrix intervention gains priority from a search on these recordings. The apparent value of a fixed pair could come from a few animals. The interval phenotype describes a selected sweep, with no direct readout of effective inhibition or repeated recovery.

## Public replay

[Code](nested351.py) · [Errors](nested351.tsv) · [Selection counts](choices351.tsv). Same CACHE OUT as cycle 348. Mouse and batch splits never share a test mouse with training. The seed and ridge penalty are fixed in the script. Earlier work used different splits.

## Next four

1. Does a few-mouse tail drive the fixed pair gain under batch holdout?
2. Does Kcnb1 add information to Acan and vice versa for a typical animal?
3. Does a redox panel improve prediction beyond both markers?
4. Which functional comparison should survive a negative result?
