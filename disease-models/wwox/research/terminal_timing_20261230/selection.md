# Two technically persistent directions after selection

**Question.** How surprising is the Gabrg2 and Snap25 pair once one can choose between genes? The [sequence of choices](selection_plan.md) retains the distinction between the first and expanded universe. The hypothesis was generated after seeing the estimates. This is a challenge to how the comparison was selected. There is no independent validation set.

## Paired observations

[Data](coincidence.tsv) and [program](choices.py). Compare every hippocampal P47T label with each WT label in the same recorded sex stratum. Require both the higher Gabrg2 inclusion and lower downstream Snap25 share in that comparison **and** in both R1 acquisitions. The [GEO records](geo.tsv) and [matrix](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) are the same material as [cycle 10](n10.md). The earlier [chromosome marker check](../drug_repurposing/wwox_data_it24_p4_20261104/README.md) supports the profile labels but does not resolve provenance.

- Both directions hold for 8/12 comparisons, including 6/6 in M and 2/6 in F. At Q20 the split is 6/6 and 1/6. Combined acquisitions give 9/12 at either quality. Two by three libraries generate six comparisons, each extensively reused. These ratios cannot supply an interaction test.
- Removing F4 leaves 7/9 at both quality levels on repetition, including only 1/3 in F. Since that arm then has one female control, a further omission of that control makes the female comparison unmeasurable. No sex-specific assignment of a mechanism.

## Flexibility of choosing the marker

Preserve the deposited counts of each genotype in each sex stratum, move each technical pair together and give the two strata equal weight. For each gene and acquisition, divide its between-group difference by the root mean square over all assignments. Score zero on sign reversal and otherwise use the smaller absolute standardized shift. The weaker of two genes sets their common threshold. Either orientation is allowed. [Individual scores](choice_genes.tsv) and [paired results](choice_pair.tsv).

| Same material, different comparison | All ten labels | Omit flagged F4 | Omit other WT female |
|---|---:|---:|---:|
| Number of assignments, including actual | 100 | 40 | 40 |
| Score to reach, all reads | 1.875 | 1.317 | 1.372 |
| At least this high for any two among five entrance comparisons | 1 | 5 | 3 |
| Any two among 33 genes | 7 | 32 | 26 |
| Any two among 31 other genes alone | 5 | 31 | 25 |
| Any two among 32 genes, Q20 and corresponding Q20 threshold | 9 | 37 | 25 |

The [expanded check](search_space.py) retains the two original measures. For all other assayed genes except Wwox, use branches from the same donor with ≥20 informative reads per acquisition in every library and pooled minor use ≥1%. Select the best branch per gene. The all-read comparison contains 81 branches covering 33 genes including the two focal ones. This universe is broader than the five main entrances. It differs from the split-diagnostic universe in [cycle 14](n14.md), which used either donor or acceptor, a 10% threshold and a different score. [All single omissions](search.tsv) and [assignment counts by number of genes](search_dist.tsv).

**Strong challenge.** Dropping the other WT female also raises the fraction to 26/40. Omitting either P47T male leaves one male in that arm but gives only 9/40 or 11/40. Scores are recalibrated each time. This sensitivity involves the spread of the remaining observations and the leverage of strata, beyond the F4 ambiguity. The enlarged family excludes unobserved, sparsely observed and untested features, and its genes and assignments are dependent. Without random assignment, the fractions are descriptive ranks. They are neither estimated probabilities of mechanism nor an experiment-wide error rate.

**Decision.** Retain both directional readouts as technically repeatable tissue comparators. Withdraw any claim that this particular pair uniquely identifies a shared pathway. A second collection selected independently of these outcomes and a cell-specific link to precision at fixed inhibitory drive would be more informative than another choice of normalization.

[Independent implementation check](verify_selection.py) starts at the site rows, constructs assignments via control sets and matches both five-entrance counts and repeated pair directions in all 22 settings. This verifies calculations, using the same measurements. It does not rerun the expanded donor extraction.
