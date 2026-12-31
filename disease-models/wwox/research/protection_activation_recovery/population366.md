# Do shifts in two markers belong to one population?

[PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/), [same public mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb) as [365](contrast365.md). All these assessments reuse the same data. The label Wwox indicates guide assignment.

## A pooled signal assembled across cell classes

Keep strata and their original depth bands, split the hippocampal excitatory comparison by annotated subclass and recompute each ratio against the average of both control arms. Per-cell CPM, five bands.

| Subclass | Matched weight | Wwox | Abcc8 | Trpm4 | Kcnj11 |
|---|---:|---:|---:|---:|---:|
| All |100|0.759|0.789|0.716|1.176|
| 016 |16|0.478|0.595|0.236|0.875|
| 017 |39|1.087|0.841|0.915|0.873|
| 025 |18|1.000|1.171|0.408|2.149|
| 037 |25|0.285|0.697|1.518|1.088|

None of the four major subclasses reproduces all three directions. Removing 025 moves Kcnj11 to 0.975 and removing 037 moves Wwox to 0.955. The four weights sum to 98. Two additional units remain in the pooled comparison. The Trpm4 values in 016 and 037 rest on two and one tagged UMIs respectively. Sparse sampling suffices to explain discordant signs. Do not assign a subtype-specific interaction from this table. With counts pooled before normalization the Wwox estimate itself changes from 0.759 to 0.908.

[Breakdown](field366.tsv) · [contrasts](joint366.tsv) · [script](field366.py) CACHE OUT, same genes and cache as [subunit365](subunit365.py).

## Allowing other perturbations a choice too

Cortical Pvalb cells. Recompute matched support separately for each guide target using pooled depth bands within each three-arm comparison as in [365](context365.py). Compare against targets with weights between 1/1.5 and 1.5 times the Wwox weight. Test the Kcnq5 versus Gpx1 fold quotient and a wider panel from [363](bands363.py), adding Kcnq2, Kcnq3, Kcnj11, Abcc8 and Ethe1. For each of 21 pairs standardize log2 fold differences by subtracting the peer median and dividing by the peer median absolute deviation. Compare absolute deviations and, separately, the two observed signed inequalities.

| Reference | Kcnq5 | Gpx1 | Joint signed extremes | Two-sided quotient | Any pair, any sign |
|---|---:|---:|---:|---:|---:|
| Non-target |1.359|0.508|0|2|17|
| Safe target |1.384|0.554|1|3|19|
| Mean of controls |1.371|0.530|1|3|15|

Each row compares with 1,528 other targets. The Wwox weight is 98. For mean controls the quotient is 2.588. With three or ten bands, 18/1,536 and 19/1,541 peers reach the same absolute standardized separation with their best pair. The focal pair also maximizes the absolute separation for Wwox in this panel. These are descriptive tails. Conditions for exchangeability are unverified, the genes and cell type were selected after seeing the screen, and the exercise accounts only for choices *within* this panel. The separate [co-detection check](search250.md) found six positive for both among 98 tagged profiles with 6.17 expected under fixed conditional margins. A contrast between population means does not establish an intracellular relation. The earlier analysis fixed bands on controls. Changing bands, weighting and the comparator question changes counts, without adding an independent replication.

[Script](pv366.py) CACHE OUT · [input digests](pv366.sha256) · [all choices](pv366.tsv). Coverage is conditional on complete positive marker estimates for each target, with no added counts. Distinguish testing a previously noticed pair, selecting the largest separation among seven genes and screening the transcriptome without restriction.
