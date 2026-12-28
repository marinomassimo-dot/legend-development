# Cycle 108 · Does metabolic recovery change the response to inhibition?

After the [region-dependent sign of GABA modulation](isobole.md), the next question is whether the timing of release from inhibition and cellular energy together set the next response. A competing account is that cortical recruitment governs the network even when local rebound disappears. Public evidence only. No classification of individual clinical events.

## 1 · Keep the waveform and the endpoint separate

**Direct Wwox anchor.** [Wwox-null pups, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC13343157/) had excess spikes on electrocorticography and the authors also quantified generalized spike-wave events. The neuronal WWOX restoration group had fewer such events. This supports a genotype-sensitive network readout. It does not localize the origin, establish behavioral arrest or demonstrate typical absence epilepsy, a particular receptor mechanism or any drug effect.

**Time course.** [Dynamic clamp in young rat thalamocortical cells, Figs. 1–2 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC7529462/) compared slow GABA-B conductance waveforms. At the reported double scale, relative burst probability across 47 cells changed by +63% with a GAT1 block waveform, +106% with a GAT3 block waveform and −82% with the joint blockade waveform. These are relative changes. The charge-controlled contrast is a simulation. The slowest decay can permit reinactivation of T-type channels before release from inhibition. This is a timing comparison under GABA-B drive. It cannot be substituted for a measurement of tonic GABA-A conductance in cycle 107.

## 2 · Location can reverse the inference

**Regional block.** In [GAERS, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6278913/), local TTA-P2 (experimental probe) suppressed bursting in all seven recorded ventrobasal relay neurons without detectable seizure reduction in the corresponding bilateral intervention (eight rats). Extending the effect toward reticular thalamus reduced seizures by about half in six rats. A cortical intervention reduced them by about 36% in sixteen rats. Diffusion limits a cell-specific inference. Residual tonic spikes synchronized by cortical drive and reticular inhibition are a rival to obligatory relay bursting.

**Counterexample.** [Reticular CaV3.2 and CaV3.3 double loss](https://pubmed.ncbi.nlm.nih.gov/25071191/) abolished reticular bursting yet increased chemically induced discharges. In another [digenic model, Figs. 3 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13426438/), global Cacna1g loss suppressed seizures while a behavioral deficit persisted. The latter is not a selective relay perturbation. Acute regional pharmacology, developmental deletion, provoked events and spontaneous discharges test different causal questions.

## 3 · The channel ratio in Wwox is not a thalamic measurement

**Regions.** Compared with controls, Cacna1g/Cacna1i RNA was 3.855 in the [P17 neuronal knockout hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and 1.526 in [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682). Relative to four neuronal markers the components were 1.201 and 0.312 in hippocampus, 0.664 and 0.435 in cortex. The cortical ratio increases with both components lower. The hippocampal numerator spans one on single-library omission. Cacna1g relative to the same markers gave 0.386 in a second hippocampal knockout design. A universal gain is a poor explanation.

**Transfer.** [Adult P47T hippocampus, parietal and prefrontal cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) gave ratios of 1.874, 2.568 and 2.176. Cerebellum gave 0.701. [Human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) gave 0.773 despite increases of both components against neuronal markers. [Matched P17 excitatory-enriched hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) gave Cacna1g, Cacna1h and Cacna1i 1.451, 1.472 and 0.776. Requiring three lineage markers gave 1.398, 1.604 and 0.786. The inhibitory Cacna1g comparison moved from two vs twelve to two vs two UMIs on common support. No inhibitory estimate is actionable. These public datasets do not isolate relay or reticular neurons. They cannot establish thalamic channel current or an individual syndrome.

## 4 · An energy-dependent prediction with a serious alternative

**ATP.** [Rat central medial thalamus, Table 2 and Figs. 2, 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5819668/) shifts the question. With cesium internal solutions, steady-state T-current inactivation midpoint was −81.56 mV without ATP and −73.70 mV with ATP (15 versus 21 cells). With ATP but no GTP it was −75.15 mV. Tetramethylammonium solutions also showed a shift but different absolute midpoints. During current clamp both Mg-ATP and GTP were omitted in the comparison solution. Membrane potential, ionic composition, current density and the distinction between whole-cell dialysis and physiological ATP fluctuations matter.

**Sensitivity.** Applying the authors’ two group-mean slopes and midpoints to the standard availability curve 1 / (1 + exp((V − Vhalf) / slope)) gives 44.2% versus 73.6% available at −80 mV, a 29.4 percentage point difference. At −100 and −60 mV the differences are only 4.5 and 6.0 points. At −80 mV the difference remains 27.9 points if slope is held fixed. This is a calculated illustration using steady-state fits, not a measured channel fraction, a burst probability or a prediction of supplementation. Central medial and ventrobasal nuclei differ.

**Pharmacology.** [Tiagabine with ethosuximide, mouse PTZ model, abstract](https://pubmed.ncbi.nlm.nih.gov/18566800/) showed an additive interaction in a clonic seizure assay while total brain ethosuximide increased by 64% without a detectable plasma change. This comparison cannot isolate a T-channel mechanism. We keep it as a pharmacokinetic confounder outside the selected recovery pairs. In [other rat experiments, Figs. 3 and 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC2824149/) ethosuximide suppressed discharges elicited by increasing thalamic GABA signaling. That is a control for network suppression.

**Decision.** Ask whether the *same* brief inhibitory input yields recovered stimulus-locked activity, excess rebound or neither as local ATP returns. Match actual early activity, inhibitory waveform and initial voltage. Track ATP and membrane state in the same compartment, evoked response accuracy, uncommanded spikes, wakeful performance and pathological synchrony separately. If the gain persists when T-current is suppressed, investigate recruitment or other conductances. If removing local rebound spares the network rhythm, deprioritize the local burst as the driver. This is a reason to check energy and excitability together, not a reason to withhold energy or sequence treatments. No tested WWOX combination or exposure advantage.

### Reproduce

Python and NumPy. In this directory run `python3 rebound.py CACHE OUT` with [the pinned files](preservation.sha256) and `python3 avail.py OUT`. Run `python3 -B disease-models/wwox/research/protection_activation_recovery/renuc.py OUT` from repository root with the [existing nuclear inputs](../drug_repurposing/redox_lipid_recovery_20261225/replay.py). [Ratios](rebound_ratios.tsv) · [exclusions](rebound_missing.tsv) · [matched means](rebound_means.tsv) · [curve illustration](avail_curves.tsv). Same families, reference markers, exploratory permutations and nuclear matching rules as [cycle 105](tonic.md). One nuclear pool per arm. Targeted results, figure legends and abstracts. No new animal replication.

## Next four questions

1. Which T-channel splice forms actually account for the numerator and denominator shifts?
2. Is an HCN-dependent change in pacemaking a better explanation than increased T-type current?
3. Does early versus late inhibition change sensory transmission without changing the mean firing rate?
4. Which readout would reveal whether substrate support restores useful gain or merely increases susceptibility to synchronized rebound?

### Primary source locators

[PMID 42422765](https://pubmed.ncbi.nlm.nih.gov/42422765/) · [PMID 32902384](https://pubmed.ncbi.nlm.nih.gov/32902384/) · [PMID 29662216](https://pubmed.ncbi.nlm.nih.gov/29662216/) · [PMID 25071191](https://pubmed.ncbi.nlm.nih.gov/25071191/) · [PMID 42536722](https://pubmed.ncbi.nlm.nih.gov/42536722/) · [PMID 29468189](https://pubmed.ncbi.nlm.nih.gov/29468189/) · [PMID 18566800](https://pubmed.ncbi.nlm.nih.gov/18566800/) · [PMID 19966779](https://pubmed.ncbi.nlm.nih.gov/19966779/)
