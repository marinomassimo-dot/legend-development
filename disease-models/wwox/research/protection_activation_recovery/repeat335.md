# Cycle 335 · What a third response can resolve

**Depletion.** In [the two recovery illustrations](clocks334.md), replace equal starting loss by a fraction d of currently available resource removed on each challenge. At a fixed interval Δ update availability x to 1 − [1 − (1 − d)x] exp(−Δ/τ). Starting from x = 1 gives x₂ = 1 − d exp(−Δ/τ). With τ = 2.17 or 4.89 s from [PMID 28099850](https://pmc.ncbi.nlm.nih.gov/articles/PMC5276807/), Figure 6H, and Δ = 3.170 s, the faster process can leave *less* available on the second challenge in 15 of 81 combinations of d from 0.1 to 0.9 in steps of 0.1. All nine equal-loss cases order correctly. This grid illustrates dependence on initial depletion, not the prevalence of a phenotype.

**Localize.** Let measured restraint depend on release, receptor availability and effective driving force. In a multiplicative illustration exchanging the time courses assigned to any two factors leaves all downstream observations unchanged. This statement remains true at any sequence of intervals. [Five-response examples](product335.tsv) use the independent washout time constants from [PMID 11050111](https://pmc.ncbi.nlm.nih.gov/articles/PMC6772729/), Figure 4c as additional illustrative scales. For three unknown factors a positive product and two independent factors suffice only under the exact model. In tissue, measure delivered GABA and receptor response to the same GABA exposure at fixed drive, then check the inferred ion contribution against native reversal and actual spiking. Conductance shunting and network feedback violate the simple product.

**Matched second.** A constructed fast process losing 0.676 and a slow one losing 0.300 both give 0.843 at 3.170 seconds. After a further one second the third values are 0.542 and 0.666. After a further five seconds they are 0.927 and 0.853. Thus even the sign of a third comparison can depend on the second gap. These are separate schedules, not successive points of one schedule. [Code](repeat335.py) and [24 matched examples](repeat335.tsv) replayed. A third challenge can distinguish two specified resource trajectories while leaving the compartment unnamed.

**Unknown discharge.** Compare effective target restraint at the same afferent input even if discharge fraction remains unavailable. Do not select a precursor based only on less transmitter per fusion. The [vesicle-loading](../drug_repurposing/vesicle_loading/README.md) and [membrane recovery](../vesicle_recovery_20261230/README.md) reviews distinguish availability, cargo and actual discharge. Preserve absolute first output and weak-input response before interpreting the second or third. Use a receptor-independent ion measurement for a chloride decision.

## Next four

1. How much does the predicted crossover vary when the first gap and starting deficit change?
2. Which release comparisons remain informative without independent fusion counts?
3. Can lowering the energetic cost per GABA still increase cost per useful response?
4. Which compound decision would change if energy improved only at lower work?
