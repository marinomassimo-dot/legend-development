# Cycle 349 · Regularity tracks two markers better than the redox extension

**Decision.** Move a possible marker pair for firing regularity forward for a selection check. This is a question about sources of variance. The pair consists of genes and has no pharmacological rank.

**Comparators.** [PMID 33184512](https://pmc.ncbi.nlm.nih.gov/articles/PMC8113357/), the same Pvalb motor cells as [348](function348.md). Compare 200 exon markers per candidate from the room-temperature series, matched for detection and mean log1p CPM when detected. Two comparators reach or exceed the Kcnb1 held-mouse reduction in mean squared error for interval variability, two for Acan, and 169 for Kcns3. Omit one mouse from evaluation without refitting. Kcnb1 retains a gain of at least 2.40% in the main series and 16.96% in the follow-up. For Acan, the warm range crosses zero. These comparator counts are descriptive, with many choices made after inspection.

**Redox extension.** Beyond Kcnb1 and Acan, adding the five-gene redox panel changes prediction error by −1.55% in the room series and +5.13% in the warm series on the gain scale. Adding both marker-by-panel products to that larger model yields −1.52% and −16.15%. Gpx1 alone added to the two markers gives +0.62% and −4.73%. No reliable advantage for the redox terms. This challenges an RNA prediction and leaves channel oxidation during stress open.

**Joint markers.** Kcnb1 and Acan together improve prediction of the coefficient of variation by 6.07% in the main series (54/96 mice improved), 32.81% in the small warm series (3/5 mice improved). Adding Acan to Kcnb1 yields 3.36% and 13.30% respectively. The warm increment can become negative on omission of one evaluation animal. A joint predictive gain does not establish an interaction between a potassium channel and a perineuronal net.

**Outcome definition.** Inspect the [authors' notebook](https://github.com/berenslab/mini-atlas/blob/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/code/preprocess-ephys-files.ipynb), cell index 20. The sweep index starts at the first maximum spike count and can move back after an artifact check. Interval variability refers to this selected sweep. It does not measure regularity at equivalent input or communication during a second train. Adding maximum count as a sensitivity covariate leaves 4.49% and 22.58% gains, but the warm minimum on omission becomes −11.58%. Firing capacity is another outcome and conditioning on it can bias interpretation. With log variability, Kcnb1 retains positive average gains, 2.93% and 18.14%.

## Public replay

[Code](challenge349.py) · [matched comparisons](controls349.tsv) · [220 contrasts](challenge349.tsv). Use CACHE OUT as in 348. Exclude all candidate symbols from the comparator pool. Use standardized Euclidean distance among genes detected in more than 5% of the room cells. Keep all other 348 covariates and penalty 1. Each training fold standardizes the raw products and main effects separately. Reporting multiple correlated checks does not replace a new study. Public data and authors' code inspection only.

## Next four

1. How often do matched pairs of unrelated transcripts improve predictions as much as the two single-marker leads together?
2. Do signs and gains persist after restricting to recordings with no change in count at the artifact check?
3. Is the predictive contribution of a matrix transcript specific to Pvalb cells or shared by other cell families?
4. Could selection among many pairs explain the gain even when the cells used for scoring come from different mice?
