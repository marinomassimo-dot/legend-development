# Cycle 331 · What if recruited interneurons lose their excitatory drive?

**Circuit control.** [Sanzeni et al., PMID 32598278](https://pmc.ncbi.nlm.nih.gov/articles/PMC7324160/), V1 Figures 2E–L and 3. In awake mice, inhibitory stimulation can first increase inhibitory firing and then reduce firing of both inhibitory and excitatory units. A competing circuit explanation is withdrawal of excitation after the initial inhibitory response. The authors classified 56 of 167 units as inhibitory from responses during broad synaptic blockade. Increased firing under blockade enters the classifier itself. This experiment does not selectively interrupt the VIP relay in [cycle 330](balance330.md) and cannot establish the same regime in Wwox loss.

**Reanalysis.** [Deposited plotting arrays](https://github.com/elifesciences-publications/code-Sanzeni-inhibition-stabilization-cortex/tree/2ca4a875bfb814bea36ccaa46257f59494fa1f6e). Run `drive331.py CACHE OUT` from repository root with existing folders and NumPy. The script retrieves only the hash-checked data archive and executes no external code. Reproduced [unit summaries](drive331.tsv) and [shared animal summaries](joint331.tsv) twice. Set light onset at 20 ms per plot documentation and omit the artifact at zero. Compare 1–12 ms against −12 to −1 and 50–300 ms against −251 to −1, in spikes per second. Fixed windows before calculating contrasts, after reading the study. The sign of a raw window difference is not a test of a detectable peak.

| Class | Units | Early increase | Late decrease | Both within unit | Early change, equal mouse | Late change, equal mouse |
|---|---:|---:|---:|---:|---:|---:|
|Inhibitory|56|28|48|21|+3.107|−5.319|
|Excitatory|111|30|91|23|−0.863|−4.465|

**Timing sensitivity.** All four mice show the inhibitory onset increase and a later decrease of both populations. One mouse has only two inhibitory units. Leaving each mouse out gives +2.63 to +3.65 for inhibitory onset. With the onset window expanded to 24 ms and a matched baseline, only one of four still shows the increase. A longer pre-onset baseline can even reverse the 24 ms mean. The joint late decrease holds in all four mice in all 36 overlapping window choices. These are sensitivity analyses of a sustained stimulus, with neither a second train nor direct measurements of energetic cost.

**Coverage.** Figure 6K–L lists 22 of 42 negative inhibitory slopes in the viral PV series and 24 of 27 in the transgenic series. Both counts reproduce exactly. Different opsins and different expression distributions prevent a causal attribution to coverage alone. Neither proportion estimates the fraction of cells requiring genetic correction.

**Decision.** Neither declining interneuron firing nor fewer principal spikes alone identify a useful response. A recovery claim requires a retained response to weak input, improved selectivity against excess activity, and ability to respond again at comparable afferent drive. If firing normalizes only during direct drive, test withdrawal of excitation and an inhibitory relay before assuming ATP insufficiency. Check the distinct possibility of terminal recovery failure even when the first peak is restored, already recorded in [cycle 207](specificity207.md) from PMID 28099850, Figure 6H. This is the same synaptotagmin observation raised in the independent review.

## Next four

1. Do the two PV expression series differ at the same relative input as well as by fitted slopes?
2. Can increasing direct drive reverse the local inhibitory sign while keeping principal neurons suppressed?
3. Is the direction of the inhibitory response stable when baseline activity falls, and which state comparisons can be matched?
4. Which simultaneous output would expose over-suppression without mistaking it for improved control?
