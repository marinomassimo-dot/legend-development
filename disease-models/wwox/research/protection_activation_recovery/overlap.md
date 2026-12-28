# Cycle 137 · Who carries the activity contrast and who bears the ionic cost?

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** The high Nptx2/Arc contrast does not establish a switch inside one cell. Two timing problems deserve separate comparisons. A local excitatory contact onto a PV interneuron can recover before its thalamic input does. Better chloride extrusion by a recipient can also have a potassium cost for nearby cells. Neither transfer has been demonstrated in WWOX deficiency.

## 1 · Co-detection rather than the ratio alone

**Overlap.** [Public GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [table](overlap.tsv). Use the same P17 excitatory profiles as [cycle 136](activity.md). With two identity markers, raw Nptx2 detections increased from 60 to 143, Arc decreased from 82 to 42, yet only six profiles in each group contained both. If the two detection labels were assigned independently within each arm and exact matching stratum, holding the marginal counts fixed, expected intersections sum to 7.30 and 6.08. With three markers, observed 5 and 4 versus expected 7.13 and 5.04. A descriptive reference only. Sparse capture limits the ability to exclude dependence, and one pool per genotype prevents animal-level inference.

**Control.** For Nptx2 with Slc12a5, 35 versus 78 raw dual detections look different, but the same calculation predicts 35.40 versus 77.52. Population overlap adds little beyond the marginal detection changes. Weighted values give the same caution.

## 2 · Do two different changes make the same ratio?

**Strata.** With Prox1 detected, Nptx2 and Arc means both rise (12.64 and 1.36 relative to control). With Prox1 undetected the directions oppose (2.63 and 0.46). The stricter gate reproduces this contrast (11.00 and 2.49 versus 2.57 and 0.41). Only five and nine Arc-positive profiles with Prox1 at the broader gate. A raw zero overlap in that stratum is compatible with expectations of 0 and 0.74. Marker detection cannot prove anatomical identity or a differential response. The apparent large Nptx2 effect also starts from 1.70 CPM in controls compared with 7.48 outside this stratum. Compare absolute output and activity history before selecting a subfield.

## 3 · Which input recovers first?

**Contacts.** [PMID 34508001](https://pmc.ncbi.nlm.nih.gov/articles/PMC8449314/), Figures 1 and 3. In juvenile mouse visual cortex one day of monocular deprivation transiently removed about half of nearby pyramidal inputs onto PV cells. Surviving contacts need not lose amplitude. NPTX2 overexpression prevented disconnection. The population recovery by day two does not identify the same synaptic pairs.

**Timing.** [PMID 36598942](https://pmc.ncbi.nlm.nih.gov/articles/PMC9926253/), Figures 1 and 4. Gamma power elevation after deprivation lasted 93 ± 22 minutes. Thalamic input to layer IV PV cells was already depressed at two hours and remained low at one day. Different layers, preparations and timescales. Compare afferent-specific recruitment and local coupling alongside gamma at equivalent wake state. A transient oscillation cannot stand in for all three.

## 4 · Can chloride recovery have a parallel cost?

**Ions.** [PMID 20211979](https://pmc.ncbi.nlm.nih.gov/articles/PMC2876807/), Figures 2 and 4, high-frequency stimulation in rat CA1. Furosemide suppressed the extracellular potassium rise without a significant reduction in estimated initial chloride loading. Multiple drug targets limit attribution. Conversely [PMID 33239270](https://pmc.ncbi.nlm.nih.gov/articles/PMC7986536/), Figure 3H, KCC2 inhibition prolonged chloride recovery from 21.4 to 188.1 seconds during ictal-like activity in culture (24 cells in four slices, high dispersion). Different models and blockers cannot partition the net effect. Measure the potassium peak and clearance alongside native inhibitory reversal and late recruitment.

**Exposure.** [PMID 36889319](https://pmc.ncbi.nlm.nih.gov/articles/PMC10040380/), Figures 3D–H and 4A. OV350 shifted reversal under chloride loading and in a separate slice assay delayed persistent discharges from 12.4 to 28.4 minutes. This is a disease-model endpoint under magnesium withdrawal. Neither the unbound concentration at the relevant terminals nor a creatine increment at comparable work follows from it. Retain the joint comparison only if verified reserve loading addresses a second limitation. An added potassium burden or reduced useful response would count against it.

**Replay.** Run `python3 -B PATH/overlap.py OUTPUT` with the [existing inputs](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). For each stratum sum the product of positive totals divided by size. Weighted columns apply the matching weights before summation. The variable weight column counts support with both labels variable. All subgroups reuse the overall support. Byte-matched replay.

**Next four questions.** How much of each shift occurs outside the Prox1 stratum? Can the activity ratio rise without more Nptx2 in human organoids? Do serotonin or noradrenergic state changes alter the sign of recruitment? Which KCC2 modulation data measure both chloride and potassium under the same conditions?
