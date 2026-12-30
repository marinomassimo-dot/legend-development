# Cycle 332 · The minimum is part of the scale

**Calibration.** [PMID 32598278](https://pmc.ncbi.nlm.nih.gov/articles/PMC7324160/), recording methods and Figures 6, 8. The authors normalize drive by the estimated minimum in average superficial inhibitory firing for each experiment. Returning from a low point near that reference is partially built into the comparison. The normalized input cannot be interpreted as a drug concentration, equal absolute drive or an independent prediction. In the [same public archive as cycle 331](drive331.md), the slope and the change to normalized input 1 disagree in eight of 42 viral and two of 27 transgenic PV-series inhibitory units.

**Population responses.** Means in spikes per second in the deposited arrays. Input shown as a multiple of the reference. The letters denote the authors' classifications.

| Preparation | I units | I at 0 / 1 / 2.6 | E units | E at 0 / 1 / 2.6 |
|---|---:|---|---:|---|
|PV viral|42|9.32 / 10.93 / 15.13|152|8.81 / 3.08 / 1.71|
|PV transgenic|27|5.88 / 1.99 / 2.81|63|4.53 / 1.16 / 0.77|
|V1 wide inhibitory drive|56|9.36 / 2.84 / 4.52|111|5.28 / 1.68 / 0.93|

In V1 24/56 inhibitory units decline then rise across these points. Excitatory mean rates keep falling. Both PV series also lose excitatory firing despite opposite initial *population* changes in inhibitory firing. The viral mean increases despite 24/42 units falling. These are unit-weighted descriptive results. Sampled spike rates do not measure preservation of sensory information.

**State discrepancy.** In Figure 8 text, excitatory spontaneous activity falls from 6.4 to 3.5 and inhibitory from 14.5 to 11.6 during light anesthesia. In the V1 before/after plotting matrices the corresponding zero-input means are 5.409 to 3.386 and 11.327 to 8.903. The direction agrees. The published absolute levels are not reproduced from these bins. Both files have 60 E and 20 I rows without stable mouse or unit identifiers. Avoid row-wise pairing and percentage claims about responders. Negative inhibitory slopes occur in 18/20 then 16/20 units. Some series include negative plotted values. Clipping them to zero in sensitivity analysis preserves the population directions above. Reproduce [summary](scale332.tsv) and [input grid](powers332.tsv) with `scale332.py CACHE OUT` and the cycle 331 hash check. Different measurements of the same experiment cannot serve as replication.

**Functional requirement.** In a blinded comparison, score weak-input stimulus detection separately from excessive spontaneous activity. Measure onset latency, trial reliability and the second weak response alongside inhibitory restraint. An apparent gain bought by globally reducing weak responses fails the functional claim. Reversal of an interneuron slope alone is insufficient to favor a pair.

## Next four

1. Does actual AUT00206 exposure have a measured functional endpoint beyond reduced neuroimaging activation?
2. Which conclusions survive the published denominator and outlier rule?
3. Is the functional measure present in the registry and is there independent corroboration in the same disease?
4. Which functional selectivity control should precede a compound comparison in Wwox loss?
