# Cycle 330 · Separate changing the animals from changing the weights

**Decomposition.** Repeat the [cortical mosaic contrast](conditional329.md) with the same control definitions. Relative Slc12a2/Slc12a5 is the Wwox-guide effect in PV divided by that in SST. Both endpoints in the first and fourth rows reproduce cycle 329 before interpreting intermediate steps.

| Common animals | Conditions | Non-targeting | Safe-targeting |
|---:|---|---:|---:|
|20|Primary matching|0.466|0.546|
|14|Only mice retained after tightening, original weights|0.904|0.596|
|14|Only the profiles surviving tighter matching, regrouped into original strata|1.042|0.663|
|14|Same surviving profiles with finer weights|1.059|0.652|

The largest step against the non-targeting controls is sample restriction. Reweighting the identical retained profiles changes little in either comparison. Both controls share the Wwox-guide profiles. This order of decomposition is descriptive, not a unique causal attribution.

**Guide support.** In the same [public mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), adding twelve guide-count bands to the original within-class match gives Wwox PV-to-SST relative expression ratios 0.930 and 1.123. With exact guide UMI matching, the marker ratios are 1.816 and 2.436 and the transporter ratios are 2.420 and 1.039. Only eight animals, five litters and 16 PV and nine SST Wwox-guide profiles remain. Even coarse matching on just those animals already yields 1.457 and 1.323 for the transporters. Exact guide counts do not measure genetic disruption. Neither a specific transporter deficit nor a stronger perturbation in PV is robust. [Aggregate output](balance330.tsv) reproduced by `balance330.py CACHE OUT` with [these inputs](source329.sha256). No selection on the Wwox RNA outcome.

**Relay.** [PMID 24097352](https://pmc.ncbi.nlm.nih.gov/articles/PMC4017628/), Figure 2 and Results for Figure 3c–f. In mouse auditory and prefrontal cortical slices VIP interneurons inhibit many somatostatin cells and a smaller fraction of PV cells. The reported decay constants are 18 ± 2 and 6 ± 1 ms respectively. The latter connection depresses more during repeated stimulation. In the auditory experiment, 25 of 97 tone-responsive units in the inhibited population fired less and 28 in the delayed activated population fired more during concurrent VIP activation. In vivo response classes cannot assign each pathway. Neither model tests Wwox or either compound.

**Choice.** First compare direct interneuron drive and afferent recruitment at equal input, recording axonal arrivals and principal-cell restraint through the next train. A loss limited to recruitment with preserved direct response warrants testing the upstream drive, including an inhibitory relay. A deficit under direct drive with normal fixed GABA response suggests intrinsic recruitment or release, distinguished by arrivals and GABA per arrival. Normal arrivals with reduced response to receptor stimulation at fixed ion gradient justify a receptor assessment first. Require an independent recovery defect of the chloride gradient in the same useful pathway before adding an ion intervention. Neither pair moves off hold.

## Next four

1. Does measured disinhibition survive a cell-specific interruption of a competing route?
2. Which timing and input signatures distinguish inhibition of one interneuron by another from direct inhibition of the principal neuron?
3. Can onset and maintenance diverge when the same cell class is recruited repeatedly?
4. Which sign of a network response would rule out a useful receptor or ion intervention even with improved single-cell readouts?
