# Cycle 368 · Stable population contrasts need not predict a cell's performance

**Decision.** Retain a coupled redox and voltage comparison as a biological question. Deprioritize choosing the direction of a channel intervention from the Kcnq5 and Gpx1 signature. Keep the redox comparison and its chemistry controls. Neither an increase in antioxidant capacity nor a direct opener yet demonstrates recovery of useful inhibition.

**Separated litters.** [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · [partition and selection controls](halves368.md). Cortical Pvalb Wwox guide profiles have higher Kcnq5 and lower Gpx1 relative to averaged controls in all 70 groups of four litters. The fixed pair was known from the pooled screen. When selecting afresh among seven genes on one side and scoring on the other, both selected signs persist only 43 times. The lower member selected on the training half is Gpx1 69 times. The fixed directions are unusually stable against averaged controls, with a much weaker margin against non-targeting controls. These repeated partitions do not increase the number of independent litters beyond eight.

**Joint prediction.** [PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/) · [plan](design368.md) · [point estimates](single368.tsv) · [refits](pair368.tsv). Separate dataset, healthy Pvalb cells. In turn hold out each of 96 mice. From log-normalized Kcnq5 and Gpx1 use their difference, two predictors, or those predictors and their product. Require benefit under both RNA definitions at 100 and 140 pA. Positive values improve the Brier score. Each table entry is the smallest gain across four conditions and the number of paired resamples with all four gains positive out of 1,000.

| Reference | Difference | Two terms | With product |
|---|---:|---:|---:|
| Entry given identity and quality |−0.00341 (8)|−0.00959 (1)|−0.01188 (1)|
| Entry also given resistance |−0.00156 (3)|−0.00464 (0)|−0.00613 (0)|
| Late response also given initial activity |−0.00159 (2)|−0.00331 (3)|−0.00324 (3)|

The two-term and product approaches never exceed the better of reference or either single in every main condition in the same resample. That is a demanding descriptive comparison against an oracle chosen on observed errors. It is not a calibrated probability. Stronger shrinkage also fails to give consistent benefit. The sparse 60 pA responses are reported separately. These recordings buffer ATP and lack a WWOX perturbation. Neither a low gain nor a product term tests biochemical interaction, and improved first-spike output need not identify improved synaptic transmission.

[Code](pair368.py) using the [367](break367.md) scratch inputs and corrected single-log early count. SCRATCH BLOCKS LO HI on [0,1001), then SCRATCH BLOCKS OUT. Direct fits are checked against the prior single-marker calculation. Use one BLAS thread.

**Chemical identity.** [Source checks](signal368.md) · [PMID 16117612](https://pubmed.ncbi.nlm.nih.gov/16117612/), [PMID 21681606](https://pmc.ncbi.nlm.nih.gov/articles/PMC3253624/), [34202008](https://pmc.ncbi.nlm.nih.gov/articles/PMC8309207/), [20541518](https://pmc.ncbi.nlm.nih.gov/articles/PMC2992988/) and [39028412](https://pmc.ncbi.nlm.nih.gov/articles/PMC12202693/). A response to preformed SFN-NAC is compatible with release of parent. The conjugate can appear after sulforaphane alone. Whole brain correlations with plasma are insufficient to estimate active exposure in the cell. Do not equate metabolite detection with engagement by two agents.

**Electrical alternative.** [Functional comparisons](signal368.md) · [PMID 36803414](https://pmc.ncbi.nlm.nih.gov/articles/PMC9988260/), [36549648](https://pmc.ncbi.nlm.nih.gov/articles/PMC9852549/), [28716904](https://pubmed.ncbi.nlm.nih.gov/28716904/), [14736843](https://pubmed.ncbi.nlm.nih.gov/14736843/), [24327204](https://pubmed.ncbi.nlm.nih.gov/24327204/), [12576170](https://pubmed.ncbi.nlm.nih.gov/12576170/) and [25796298](https://pubmed.ncbi.nlm.nih.gov/25796298/). A direct opener response can persist when peroxide modulation is lost in expressed Kv7.4. Isolated terminals can release less of both inhibitory and excitatory markers after retigabine. Stage, compartment and subunit identity matter.

A fresh Explore First and Galeno method reader favored challenging a protective activity reduction, including a direct opener as a control if restoring redox capacity improves entry yet worsens recovery. Retain the challenge. Distinguish an initial suppression that reduces metabolic cost from a gain at matched actual work. No new compound recommendation follows.

## Next four

1. Does a direct sulfur modification of KATP transfer from vascular Kir6.1 to neuronal Kir6.2 with the relevant regulatory partner?
2. Which neuronal or vascular population could receive the active signal, and can two RNAs be detected there beyond chance?
3. Does inhibiting a protective conductance rescue recruitment at the expense of the next response, and where does inhibition fail?
4. Which existing pair distinguishes a local sulfur response from systemic delivery or a vascular effect without assuming that more NAC is better?
