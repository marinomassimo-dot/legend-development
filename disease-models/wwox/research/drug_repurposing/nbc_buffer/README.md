# Can astrocytes recover pH between bursts after WWOX loss?

**Decision.** Prioritize testing slow recovery between discharges in juvenile cortex. The capacity to buffer pH during successive bursts is unresolved. A smaller Slc4a4 signal is more reproducible than a joint deficiency of NBCe1 and carbonic anhydrase II. A cell can defend its own pH while drawing bicarbonate from the extracellular space. Measure both before assigning a protective or harmful role.

The [starting question](../atp1a2_ph/README.md) was the sign of bicarbonate movement during glutamine release. The Atlas service at 01127953 lacked the precursor finding. Local graph revision 5ad94ebe8 supplied finding:a2-ph-bicarb. See [initial design](design.md) and [methods](methods.md). All experimental ratios below compare loss with control, except the explicitly labeled external comparisons. These WWOX RNA datasets do not measure intracellular or extracellular pH, enzyme activity or responses to successive discharges.

## Reanalysis of WWOX data

**Nuclear evidence.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), P17 mouse hippocampus after neuronal Wwox deletion, has one pool per condition (3,182 control and 2,920 loss nuclei). Glia are potential secondary responders. The analysis reuses the prior pools. In the main selection the effective weighted sizes are about 51 and 78 profiles. These are not animal replicates.

| Astrocyte selection | Control / loss nuclei | Slc4a4 | Car2 | Slc4a4 / Slc1a3 |
|---|---:|---:|---:|---:|
| Balanced | 227 / 191 | 0.752 | 0.863 | 0.390 |
| Strict | 106 / 92 | 0.806 | 1.249 | 0.428 |
| Wider | 421 / 363 | 0.792 | 0.728 | 0.430 |

**Co-detection.** [Slc4a4 and Car2](presence.tsv) are detected together in 38/227 controls and 20/191 loss profiles. In the [main gate](pools.tsv) Slc4a4 has 1,207 vs 714 UMIs, Car2 just 43 vs 30. After [thinning and reclassification](redraw.tsv) at 1,500 and 3,000 UMIs, Slc4a4 falls in 497 and 510 of 512 adjusted draws. Car2 falls in 469 and 266 respectively. The sign of Car2 relative to Slc4a4 also changes across depths. Neither missing RNA nor co-detection establishes protein colocalization.

**Regional contrast.** Calculate the geometric mean of eight astrocyte markers in each library, then compare the group means of within-library ratios. These denominators can move with disease. The cortical result survives changing the marker panel. Hippocampal results depend on it. [Bulk data](bulk.tsv) and [marker sensitivity](mixture.tsv) include single-library omissions.

| Model, control / loss libraries | Slc4a4 | Relative to 8 markers | Relative to 3 markers | Car2 |
|---|---:|---:|---:|---:|
| [Juvenile hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), neuronal deletion 2 / 3 | 0.764 | 1.082 | 0.822 | 0.402 |
| [Juvenile cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), neuronal deletion 4 / 3 | 0.560 | 0.646 | 0.628 | 0.480 |
| [Older P47T hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), 5 / 5 | 0.849 | 0.820 | 0.807 | 0.822 |
| [Human week 15 organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), 2 / 4 | 2.074 | 0.968 | 0.881 | 1.860 |

**Human boundary.** Organoid SLC4A4 relative to the eight markers ranges from 0.871 to 1.079 across single omissions. The bulk elevation cannot establish compensatory astrocyte expression. P47T is a different allele and stage. The juvenile nuclear and bulk datasets share a study family. Cortical tissue cannot certify a per-astrocyte effect.

**Cell mixture.** [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564) [purified mouse cell profiles](reference.tsv) show abundant Car2 in mature oligodendrocytes as well as astrocytes, Car4 particularly in endothelium, and Car14 in multiple non-astrocytic fractions. Car2 relative to the mature myelin panel is 1.77× in juvenile hippocampus and 1.02× in cortex, versus 0.70× and 0.63× relative to an oligodendrocyte lineage panel. Myelin genes themselves change strongly in Wwox loss. Neither adjustment estimates cell counts. The magnitude of a tissue Car2 decrease cannot be assigned to astrocytes.

**Outer membrane.** In juvenile hippocampal tissue Car4 and Car14 are 0.520× and 0.326×. In cortex they are 0.963× and 0.722×. Hippocampal Car4 relative to vascular markers remains 0.605×. In astrocyte-enriched hippocampal nuclei Car4 has only 4 vs 3 UMIs and Car14 has 4 vs 1. The extracellular enzyme question needs separate compartments. No reliable glial fold follows from these counts.

**Alternative transport.** Slc4a7 (NBCn1) increases 2.00× in juvenile hippocampus, 1.06× in cortex. The nuclear estimate ranges from 0.75× to 2.71× across astrocyte selections. [Neuronal NBCn1, Fig. 1](https://pubmed.ncbi.nlm.nih.gov/32620847/) supports a rival neuronal origin. Slc9a1 (NHE1) has 22 vs 29 UMIs in the main profiles. Its upward direction survives the gate changes but the magnitude varies widely. [Mouse astrocyte cultures](https://pubmed.ncbi.nlm.nih.gov/15013953/) show impaired recovery after an acid load without NHE1 in bicarbonate-free conditions. Sodium-dependent acid extrusion could preserve intracellular pH while raising sodium clearance costs. It cannot directly replace outward bicarbonate transfer.

**Rivals.** In [developmental cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE272573), Slc4a4 relative to Aldh1l1 is 0.587 for P7 vs P14 and 0.948 for P14 vs P21. In [epileptic hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237321), kainate vs PBS astrocytic RiboTag RNA gives 0.812 for Slc4a4 and 1.277 for Car2 relative to Aldh1l1. Car2 in the corresponding whole input gives 0.688. Changing reference to Slc1a3 brings Slc4a4 to 1.366 in RiboTag RNA. These [comparisons](challenge.tsv) leave secondary reactivity, stage and denominator effects open. They do not identify a WWOX-specific lesion.

## What other models actually show

**Bicarbonate transfer.** In [Theparambil et al., Fig. 7e–h](https://pmc.ncbi.nlm.nih.gov/articles/PMC7545092/), partial astrocytic NBCe1 knockdown reduced transcript by about 25% and immunostaining density by about 40%. Extracellular acidification emerged during a 20 s sensory stimulus in mouse somatosensory cortex. The numerical resemblance to the WWOX nuclear RNA ratio cannot calibrate transport. Region, technique, perturbation and workload differ. This is one stimulus train, not a series of WOREE seizures.

**Inner and outer buffers.** [Mouse cortical astrocytes](https://pubmed.ncbi.nlm.nih.gov/25820238/) show a large transport contribution to effective cytosolic buffering. During recovery from imposed intracellular alkalosis, [reversed NBCe1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4560583/) accounted for over 70% of the rate. CA inhibition or CAII deficiency reduced recovery rate by about 40% in bicarbonate-containing conditions. In contrast, [hippocampal CAII deficiency](https://pubmed.ncbi.nlm.nih.gov/10878599/) left the extracellular alkaline shift statistically unresolved at 0.09 vs 0.08 pH units after 10 Hz for 5 s. CA catalysis accelerates equilibration. It does not create lasting buffer supply.

**Extracellular redundancy.** In another [hippocampal slice study, Fig. 4A](https://pmc.ncbi.nlm.nih.gov/articles/PMC1283849/), a 50 Hz train for 5 s gave alkaline shifts of 0.04, 0.06, 0.03 and 0.14 pH units for wild type, CA IV loss, CA XIV loss and double loss (16, 14, 22 and 20 slice observations). Only the double loss clearly enlarged the transient relative to each other group. First and last field responses were comparable. This concerns an early alkaline shift, distinct from failure to buffer extracellular acid.

**Cost of protection.** In [mouse cortex, Figs. 1c, 2c and 5b–c](https://pmc.ncbi.nlm.nih.gov/articles/PMC10705779/), elevated potassium produced smaller intracellular alkalinization in NBCe1-null astrocytes (0.07 vs 0.21 pH units). During chemical ischemia deletion worsened cellular acidification while pharmacological NBC inhibition attenuated the ATP reporter decline in a separate comparison. Different manipulations, nested cells and a severe metabolic challenge prevent extrapolation to ordinary discharges. Less sodium entry may save energy at a pH cost.

## Falsifiable prediction

**Direction switch.** The [coupled-cycle calculation](direction.tsv) at −75 mV, pHi minus pHo of −0.15, equal CO₂ and extracellular sodium 145 mM places reversal at −85.0 mV with intracellular sodium 12 mM and −74.2 mV at 18 mM. The favored direction changes from inward to barely outward. At −65 mV it is inward in both examples. Reduced transporter abundance alone cannot set the direction. Rapid CO₂ disequilibrium would further limit this equilibrium calculation.

**Repetition.** In an [illustrative recovery model](trains.tsv), equally spaced acid challenges initially produce identical displacements. At one reference recovery time between challenges, residual displacement just before the fifth is 0.571 first-response units at reference clearance and 0.851 at 75% clearance. The corresponding fifth peaks are 1.571 and 1.851. The hypothetical 25% clearance reduction is independent of the measured RNA. The model tests identifiability and gives no absolute pH estimate for WWOX.

**Next comparison.** Pair intracellular astrocyte and local extracellular pH trajectories with sodium, voltage and ATP recovery in juvenile cortex under matched spike burden and first response. Compare the early alkaline peak, late acid area, recovery time and residual just before a later train. Include longer gaps and check late evoked inhibition, excitation, chloride driving force and extracellular K⁺ and glutamate. Match work throughout so silence cannot masquerade as rescue.

- A normal first response followed by growing residuals at short gaps, relieved by longer gaps, supports insufficient recovery. Persistence after verified restoration of local NBCe1 transport weakens that mechanism.
- Normal intracellular recovery with a larger extracellular acid burden and sodium cost supports redistribution. An isolated enlarged early extracellular alkaline peak points to extracellular CA activity instead.
- Preserved recovery on both sides at equal work and intact late responses would deprioritize the branch. A smaller pH excursion with poorer neural output is not evidence of benefit. Neither direction of pharmacological modulation follows from the present data.
