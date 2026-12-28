# Cycle 149 · Same-animal cortical comparisons change which redox question comes first

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Test new glutathione synthesis and recycling side by side in identified cortical interneurons. Then ask whether any recovery changes absolute inhibition. The screen does not warrant assigning PV-specific mitochondrial failure, a selenium deficit or a therapeutic sequence.

## 1 · Compare cortex with cortex

**Pairing.** [Mouse guide preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. Use [rdclass.py](rdclass.py) with CACHE OUT as in [148](rdnull.md). [Aggregate output](rdclass.tsv) reproduced byte for byte. Preserve within-class three-arm overlap and compare only animals represented in both cortical classes. Weight each such animal equally within each arm before taking the guide to average-control ratio for each class. Divide the PV fold by the excitatory fold. This contrasts relative perturbation associations, not absolute expression between different cell types. Both use cortical annotations without guaranteed local pairing. State matching includes Dcx or Sox11 detection and Calb1 detection. It retains 95 PV and 290 excitatory guide profiles from 43 shared animals in eight litters. The simpler match retains 45 animals. Different support and target engagement can mimic a class interaction.

**Peroxide.** Gpx1 0.589 in PV and 0.861 in excitatory profiles, ratio 0.684. Separate controls give 0.629 and 0.755, omitting single litters gives 0.605–0.785. Resampling whole litters with replacement 9,999 times on fixed support gives a much wider central 95% range of 0.398–1.088. Nnt 1.080 (0.781–1.594) becomes 0.933 on simpler matching. Wwox itself has contrast 0.897 (0.633–1.239). No secure selective enzyme assignment.

**Split.** With state matching Gclm 0.567 (0.335–0.793), Gsr 1.928 (1.034–3.516), Gss 0.706 (0.319–1.174). Simpler matching gives Gclm 0.767 (0.495–1.007) and Gsr 1.537 (0.855–2.630). These are selected, unadjusted descriptive percentiles. Eight clusters are too few to establish calibrated uncertainty. Exclude nonpositive or nonfinite bootstrap ratios, retaining the tabulated denominators. A shared synthesis limitation with activity-dependent recycling is a candidate explanation alongside cell selection. Measure de novo glutathione and disulfide recovery separately. Reuse of the guide screen adds no independent replication.

## 2 · Cause or consequence

**Reverse.** [PMID 39349423](https://pmc.ncbi.nlm.nih.gov/articles/PMC11443148/), Figs 1–3. In rat dentate gyrus blocking glutathione synthesis reduced both PV and GPX1 immunoreactivity. Mitochondrial fragmentation also lowered both. A lower marker can be downstream. [PMID 25758057](https://pmc.ncbi.nlm.nih.gov/articles/PMC4514575/), Figs 2 and 4F. After PV-specific Gclc deletion, a plasticity contrast emerged with visual deprivation despite similar initial contralateral bias. Identify lineage independently of the affected markers.

## 3 · Baylor-facing functional contrast

**Transmission.** [PMID 32653807](https://pmc.ncbi.nlm.nih.gov/articles/PMC7350153/), Figs 6E–H and 7B–D. In rat hippocampal slices, substituting lactate for glucose weakened fast-spiking to pyramidal inhibition at 10 Hz despite no detected change in current-step spike count. Imposed chloride, presumed PV identity and substrate replacement limit transfer. At fixed glucose measure first and late absolute inhibition per command and per verified presynaptic spike, then restraint of pyramidal discharge with native chloride. Greater spike reliability alone cannot demonstrate that inhibitory output has recovered. This is a question for the Baylor model, without assuming the intervention identity.

## 4 · Why two rankings remain useful

**Distribution.** [PMID 19761651](https://pmc.ncbi.nlm.nih.gov/articles/PMC3730134/), experiment 2, Figs 4B–C and 5. High combined vitamin exposure increased cortical vitamin E without a corresponding spatial memory benefit. The lower combination showed benefit without a detectable cortical increase. Same study as [126](history.md), no additional replication. Retain the delivery precedent and earlier functional reservation. This comparison does not address pediatric exposure or repeated inhibitory transmission.

**Next four questions.** Does the split survive independent lineage identification and matched perturbation? Which redox trajectory recovers last? Does restoring that trajectory rescue late inhibitory charge at matched spike work? Does the incremental advantage over each component persist at verified active coexposure?
