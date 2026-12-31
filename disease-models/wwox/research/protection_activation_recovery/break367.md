# Cycle 367 · Which step survives the exposure and function checks?

**Decision.** Weaken the assumption that NAC raises free neuronal sulfide enough to explain a potassium current. Maintain the NAC plus sulforaphane comparison on its independent redox rationale. Withdraw the apparent cross-species subunit agreement. Keep probenecid as an active comparator. Mechanism and exposure questions change without moving numerical ranks.

**Exposure.** [Direct evidence and exclusions](sulfur367.md) · [PMID 39942681](https://pmc.ncbi.nlm.nih.gov/articles/PMC11820383/), [37646112](https://pubmed.ncbi.nlm.nih.gov/37646112/), [30187770](https://pubmed.ncbi.nlm.nih.gov/30187770/). Under inflammation, rat cortical thiols and sulfate increased with NAC without a detected sulfide or sulfane sulfur increase. A separate hippocampal model found less bound sulfane sulfur after chronic treatment. Demand measurement of the actual chemical pool, time course and cell of origin. Keep the alternative of an activity-linked glial contribution to synaptic function. No equivalent exposure at KATP, Kv7 or Kv2.1 demonstrated.

**Opposite currents.** [PMID 29225568](https://pmc.ncbi.nlm.nih.gov/articles/PMC5705612/) · [charge and its limits](sulfur367.md). A sulfide donor decreased rat CA3 NMDA charge to 34% of control in newborns and increased it to 185% in juveniles. The average recombinant GluN1/2A and GluN1/2B responses give opposite signs but cannot reproduce both native magnitudes under a two-component linear mixture. Preserve receptor context alongside direct channel modulation.

**One short transcript.** [Decomposition, controls and reproducible contrasts](subunit367.md) · [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/). The apparent agreement between the all-transcript mouse hippocampus and the human organoid ratio from [172](stage172.md) fails an analyte check. Omitting ENSMUST00000198283.1 alone changes the hippocampal Grin2a/Grin2b contrast from 1.990 to 0.779. A coding estimate gives 0.767, an excitatory nuclear estimate 1.179 and the postnatal guide comparison 0.989. Do not select an NMDA intervention by the direction of that ratio.

**Exposure versus action.** [Source and arithmetic checks](partner367.md) · [PMID 42032841](https://pmc.ncbi.nlm.nih.gov/articles/PMC13109079/), [PMID 27278858](https://pmc.ncbi.nlm.nih.gov/articles/PMC5572076/), [26830358](https://pubmed.ncbi.nlm.nih.gov/26830358/), [29742587](https://pmc.ncbi.nlm.nih.gov/articles/PMC6095742/) and [28686657](https://pubmed.ncbi.nlm.nih.gov/28686657/). Probenecid alone affected seizure frequency in the rat comparison. Separate systemic accumulation, tissue distribution, action of the partner and intracellular use. Rat mean clearance values imply a 39.4% decrease rather than the stated 65%. The two pediatric analyses reuse a single trial.

**Prediction after activation.** [PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/) · [prior design](design367.md) · [reference losses](baseline367.tsv) · [candidate benchmark](last367.tsv). In 233 healthy mouse Pvalb cells from 96 mice, hold out each mouse, include failures and score late firing as any spike in the last 100 ms of a 600 ms pulse. First-100-ms occurrence and log count improve prediction beyond technical identity and resistance. Compare the minimum gain of each additional marker under both RNA definitions.

| Input | Late positives | Reference Brier | With early response | Added Abcc8 gain | Added Kcnq5 gain |
|---|---:|---:|---:|---:|---:|
| 60 pA |24|0.08261|0.05048|−0.00082|−0.00009|
| 100 pA |97|0.13849|0.07044|−0.00090|−0.00107|
| 140 pA |155|0.12956|0.07078|−0.00053|−0.00117|

Across both definitions at **both** 100 and 140 pA, 499 of 15,408 eligible genes reduce that loss in all four fits. None of the 28 focal markers measured, including Kcnq5, Gpx1, Abcc8 and Kcnj11, meets this criterion. Among them Sqor is below the eligibility threshold and retained for context. Cth did not enter the abundance matrix. The 499 are descriptive comparison counts, not leads or a discovery test. The definitions and currents reuse observations. Conditioning on early activity can remove real effects transmitted through that activity. A single buffered pulse cannot settle energy recovery between trains, and the cells do not model WWOX loss.

[Code](last367.py) with the public data preparation of [365](direction365.md). Run single-threaded on the 15,409-row matrix including the sparse control. Use SCRATCH START END in disjoint half-open blocks covering all rows, then SCRATCH OUT. Merging checks coverage, unique indices and six focal fits in every condition against direct paired predictions.

**Correction before release.** The first internal calculation logged the already log-transformed count a second time. Refit all affected terms with a single log1p and assert agreement with the source count on every cell. The earlier background count of 498 is superseded by 499. None of the focal markers meets the criterion in either run. The separate resistance-only fits were unaffected.

## Next four

1. Does the cortical Kcnq5 and Gpx1 separation recur in disjoint litter subsets, even if other perturbations select the most favorable pair?
2. Can a joint redox and voltage signal recover information missed by single transcripts, or does it mostly predict entry?
3. Can the product of NAC and sulforaphane chemistry be active in its own right, and does it preserve or oppose the redox mechanism?
4. Which functional data separate a direct Kv7 redox effect from loss of presynaptic drive under repeated work?
