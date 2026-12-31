# Cycle 365 · An unusual prediction can still be conditional

**Decision.** Retain the association with intrinsic recruitment in a particular stimulus range. Withdraw a general claim of a WWOX shift between SUR1 partners. Separate seizure susceptibility and plasticity before considering pharmacological direction.

**Interface.** [Detailed figures and omissions](contrast365.md), [PMID 34256843](https://pubmed.ncbi.nlm.nih.gov/34256843/). Relative to three markers at the blood–CSF interface, the transporter-deficient model retains a reduced Slc13a4 estimate. Wwox mouse cortex is sensitive to which reference is used, and the large organoid SLC13A4 increase is strongly attenuated. Keep brain sulfate transfer unassigned.

**Subunit challenge.** [Public analysis and transfer failure](contrast365.md), [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/). A reduction of Abcc8 and Trpm4 alongside higher Kcnj11 in hippocampal excitatory guide profiles looks unusual in a restricted comparison. The count of other perturbations matching all three inequalities is 0/1,152. Allowing both directions and any of the three divisors in a scalar contrast gives 67/1,152. These answer different questions. Among P17 excitatory nuclei the contrast reverses from 0.639 to 1.177. Only the Abcc8 decrease transfers to both hippocampal excitatory comparisons among these three genes. There is no comparable joint pattern in cortical PV profiles.

**Prediction specificity.** [Plan](design365.md) and [full comparison](benchmark365.tsv). In [PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/), 233 Pvalb cells from 96 mice, the initial spike indicator is predicted with each mouse held out. Compare the smaller of the two gains from adding one transcript to an identity and technical model, measured with exon counts and with introns included. Positive gain means lower Brier loss.

| Input | Abcc8 gain | Other genes at least as high / 15,407 | Of 500 nearby | Gain with independent resistance | Other genes / 15,407 | Of 500 nearby |
|---|---:|---:|---:|---:|---:|---:|
| 60 pA | −0.00072 | 7,898 | 277 | −0.00066 | 6,985 | 219 |
| 100 pA | +0.00659 | 70 | 4 | −0.00010 | 2,405 | 84 |
| 140 pA | +0.00753 | 71 | 1 | +0.00332 | 324 | 7 |

At 100 pA, changing the local neighborhood size to 200 or 1,000 yields 3/200 or 8/1,000 before adjustment and 35/200 or 166/1,000 afterwards. Kcnj11 and Trpm4, considered separately, show negative minimum gains at the reference input. The apparent increment after adjustment at 140 pA deserves scrutiny for dependence on a few animals and unmodeled nonlinearities. This post-selection comparison reuses the physiology and RNA in [363](channel363.md), including the buffered internal solution. The tails compare predictions, not intervention effects. None identifies what current is active.

**Functional veto.** [Study, figure and reporting checks](functions365.md), [PMID 26631168](https://pubmed.ncbi.nlm.nih.gov/26631168/), [29971514](https://pubmed.ncbi.nlm.nih.gov/29971514/), [37101159](https://pubmed.ncbi.nlm.nih.gov/37101159/), [27984177](https://pubmed.ncbi.nlm.nih.gov/27984177/). Preserved basal input-output and fewer provoked seizures across distinct TRPM4 models can coexist in the literature with impaired induction of plasticity. Early and late sulfide responses can differ without requiring either KATP or Kv7 as the sole mediator. A second response at matched input, inhibitory recruitment, pathological recurrence and a learning-related endpoint must be separated. A fresh packet reader also recommended comparing acute TRPM4 and Kv7 perturbations. No independent replication is implied by that recommendation.

## Reproduction

[Code](benchmark365.py) after [363](channel363.md), one BLAS thread. Use CACHE SCRATCH prepare, then SCRATCH 0 15409 (disjoint half-open blocks supported), then SCRATCH OUT. Of 15,409 symbols, 15,408 pass a minimum of 20 exon-positive cells. Sqor was retained for display only. For each focal gene take the nearest neighbors excluding itself on standardized fraction positive, mean and SD for each RNA definition in the retained cohort. [Matching distances](distance365.tsv). The same animals are used throughout. The comparison cannot supply an independent calibrated tail probability. Rebuilt summaries and independently refit the focal Abcc8 row. The additional contrast tables are linked in [the transfer checks](contrast365.md).

## Next four

1. Does the post-selection Abcc8 gain at stronger input survive nonlinear passive adjustment, mouse omission and a shift in preparation?
2. Which cell states and other guide targets can account for the difference between the hippocampal subunit contrast and cortical PV Kcnq5?
3. Can the damaging consequences of TRPM4 activity be separated pharmacologically from physiological induction of plasticity?
4. Is there a fair pharmacological comparison with Kv7 and with NAC-derived signaling that protects useful recruitment?
