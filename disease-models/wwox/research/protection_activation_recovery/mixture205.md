# Can a single change of cellular composition explain the carboxylase result?

Cycle 205 · Public research following [cycle 204](subunits204.md). [Plan](plan205.md). A wide variation among cell types permits a large shift if the proportions can change arbitrarily. Here we constrain the *changes*, leaving the initial composition completely free. The narrow model fails. The calibration below shows why that failure is insufficient to identify an intracellular lesion.

## 1 · What is the most that the estimated shifts could do?

**Fixed mixture.** [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564), [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682). Seven sorted cortical reference classes. Estimate a contribution multiplier per class from 24 independent-of-target markers, the median log fold of the ratios of arithmetic group means. Exclude all cycle 204 candidates. For the primary contrast, use arithmetic mean TPM restricted to complete coding transcripts so that a linear mixture is preserved. The means differ from the earlier geometric average of library ratios.

| Contrast | Hippocampus, observed | Feasible interval | Cortex, observed | Feasible interval |
|---|---:|---:|---:|---:|
| Pcca/Pccb | 0.574 | 0.948–1.739 | 0.606 | 0.882–1.164 |
| Mccc1/Mccc2 | 0.629 | 0.888–1.038 | 0.816 | 0.923–1.021 |
| Slc5a6/Hlcs | 0.542 | 0.945–1.843 | 0.653 | 0.910–1.261 |

**Bound.** Let dᵢ be a positive within-class expression ratio, rᵢ the positive multiplier of the class contribution and pᵢ that class's unknown fraction of baseline denominator RNA. Under fixed profiles the ratio change equals Eₚ(rd) / [Eₚ(r) Eₚ(d)]. Hold Eₚ(r) fixed. The remaining objective is a ratio of two linear functions of p with positive denominator. Its extrema occur at vertices of the simplex cut by that one equality, which have support on at most two classes. Along the edge i,j the stationary weight at i is √(rⱼdⱼ) / [√(rᵢdᵢ) + √(rⱼdⱼ)]. Evaluate each edge and the vertices. This is a hard bound under stated inputs. It does not estimate tissue fractions. Any one ratio outside its interval excludes a simultaneous exact fit. Individually feasible ratios do not imply a common mixture.

## 2 · Challenge the model itself

**Robustness.** Each of three disjoint eight-marker subsets still excludes the Pcca/Pccb shift. Keeping all 24 markers and alternating reference replicates in all 128 combinations also excludes it, including every single library omission, 640/640 combinations in hippocampus and 896/896 in cortex. These are perturbations of the same observations. Mccc1/Mccc2 is less stable. Slc5a6/Hlcs even changes direction in the cortex on including incomplete coding paths, reaching 1.567. No universal biotin programme follows.

**Calibration.** Independent variation of every rᵢ by a factor of two in either direction lowers the Pcca/Pccb extrema to 0.570 and 0.555, allowing both observed contrasts. The Mccc1/Mccc2 lower bound for hippocampus remains 0.766 under that relaxation but the signal depends on transcript definition. The factor of two is a sensitivity, not a measured error. [Marker spread](spread205.tsv) confirms marked heterogeneity.

As a check after the primary result, challenge each class model with other genes. For each side use the 50 nearest reference profiles within a factor of two of pooled tissue abundance, excluding target and marker genes. The overflow is the absolute log2 distance outside the admissible interval, zero inside. Of 2,500 Pcca/Pccb-like ordered controls, 50.88% and 56.96% fall outside their own intervals, while 3.80% and 2.64% overflow at least as far as the observed contrast. With all transcripts those last proportions rise to 8.32% and 13.16%. The controls share genes and may have real biology. These proportions measure background mismatch, not false discovery rates. The strongest conclusion is specificity worth following **under complete coding annotation**.

## 3 · Is vascular entry the relevant change?

**Vascular timing.** [PMID 33914858, S-KO Results](https://academic.oup.com/brain/article/144/10/3061/6259140) places seizure onset around P9, before the P17 molecular comparison. [PMID 24305053, Figs. 1h–i and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3947100/) finds that seizure-associated reductions in vascular growth in developing mice need not transfer to adult animals. It is an alternative causal direction. The initial cortical endothelial marker multiplier is 0.685, hippocampal 1.057. These are unscaled RNA ratios of the selected markers. Neither is vascular length, blood flow or permeability. Distinguish fewer vessels, less transporter per vessel, substrate crossing, and intracellular activation of a cofactor. Compare timing before and after the network phenotype.

**Transport competition.** [PMID 3734807, abstract](https://pubmed.ncbi.nlm.nih.gov/3734807/) describes saturable rat brain pantothenate influx with half-saturation near 19 μM and inhibition by biotin under the tested conditions. [PMID 3098919, abstract](https://pubmed.ncbi.nlm.nih.gov/3098919/) reports inhibition of biotin transfer by pantothenate. [PMID 25809983, abstract](https://pubmed.ncbi.nlm.nih.gov/25809983/) implicates SLC5A6 in uptake into human endothelial cells and reports inhibition by lipoate. Neither a shared route nor these external concentrations prove competition in WOREE. In particular these results do not imply competition between thiamine and biotin.

## 4 · Which comparison is still informative?

**Priority.** [PMID 30352999, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC6199309/) leaves the incremental brain effect of pantothenate over PZ-2891 unresolved. Keep that pair on hold, together with the separate thiamine–biotin comparison. Do not combine three competing substrates on the strength of the RNA ratios. Strengthen interest in a cell-resolved uptake and utilization comparison, with no change in exposure tier. The conditional C7 interpretation from cycle 203 stands.

## Public replay and next questions

Run [mix205.py](mix205.py) then [calibrate205.py](calibrate205.py) with the pinned inputs in the headers. [Marker selection](signatures205.tsv), [exact bounds](bounds205.tsv), [extreme mixtures](witnesses205.tsv), [peer set](calibrationpeers205.tsv), [calibration](calibration205.tsv). [verify205.py](verify205.py) checks 120 generated examples including constant inputs, reciprocal ratios, the extrema and 2.4 million random compositions [summarized here](verification205.tsv). [Draw comparison](chart205.py). Mathematical checks do not validate the assumptions about marker specificity. Targeted results and abstracts only.

1. Does a cellular comparison preserve Pcca/Pccb after depth and state matching?
2. Which class supplies Slc5a6 and is the change more specific than endothelial identity?
3. Can the PANK2 functional phenotype separate cellular CoA utilization from the delivery of B5?
4. Which comparison can test a cofactor route without assuming that more substrate reaches the intended pool?
