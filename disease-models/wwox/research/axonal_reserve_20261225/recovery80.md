# WOREE | Can recycling oxidized vitamin C consume the reserve required for the next response?

2026-12-27T05:53:11Z · Research cycle 80 · Public evidence · No clinical use

Separate transport, conversion and useful synaptic work. Test whether a tissue expression ratio transfers across three existing WWOX datasets and whether a shared sign has a shared cause.

Independent perspectives included a neuronal and glial recycling check by Keplero, a bidirectional synaptic check by SCI_CODEX and a formulation check by Galeno. Lead computed tissue contrasts and checked the reported conversion rate and the astrocyte concentration plot. Several checks reuse the same study.

## A · Entry and activation can separate

**Brain tracer accumulation can miss a loss of conversion capacity.** In rats after experimental glutathione depletion, the estimated conversion rate for labelled dehydroascorbate fell from 14.15 to 7.48 per second, approximately 47 percent. PET did not detect a corresponding difference in brain tracer accumulation. Figures 4b and 5. Separate tracer methods. Depletion by diethyl maleate has additional effects. This does not quantify conversion after oral vitamin C or in WWOX neurons.  [PMID 29786697](https://pubmed.ncbi.nlm.nih.gov/29786697/) · queried not full read.

**Cortical neurons can recover from a transient glutathione cost.** In cultured rat cortical neurons oxidized vitamin C caused a transient GSH decrease followed by recovery, with greater pentose phosphate activity and lactate uptake and reduced glycolysis. The reduced vitamin is a different substrate. A transient cost need not impair later firing. No matched second response.  [PMID 24460956](https://pubmed.ncbi.nlm.nih.gov/24460956/) · abstract only.

## B · Can astrocytes carry the cost?

**The glial response reverses across concentration and culture state.** Figure 5B shows a sharp divergence at the high end of the concentration series. After ten minutes at 1 mM oxidized vitamin C, GSH rose in 15-day cultures while only about a tenth of control remained in 30-day cultures. At lower concentrations both could gain. Figures 4 and 5. Culture age and activation covary. The high condition is a stress test. It is not evidence that the exposure is achieved in children.  [PMID 41830672](https://pubmed.ncbi.nlm.nih.gov/41830672/) · queried not full read.

**Tocopherol can preserve ascorbate accumulation without GSH restoration.** After a lipophilic oxidant challenge, alpha-tocopherol restored astrocyte accumulation of ascorbate from dehydroascorbate while glutathione remained depleted. A net pool cannot separate altered transport, protection against loss and increased reduction. The finding challenges any requirement that total GSH must recover first.  [PMID 12112364](https://pubmed.ncbi.nlm.nih.gov/12112364/) · abstract only.

## C · The same tissue ratio can conceal opposite numerator changes

**The ascorbate carrier relative to two glucose carriers shifts by region.** For SLC23A2 divided by the geometric mean of SLC2A1 and SLC2A3, loss to control was 1.352 in mouse hippocampus, 0.703 in cortex and 0.679 in human organoids. Omitting any one library preserved each sign. The numbers of equally or more extreme absolute log differences were 2/10, 7/35 and 2/15 across label assignments. Bulk mixtures. RNA for the two glucose carriers cannot specify flux of oxidized vitamin C. Assignment fractions assume exchangeability and are exploratory. [Tissue contrasts](cycle80_bulk.tsv) and [assignments](cycle80_assignments.tsv). A similar ratio in two models is insufficient for a shared lesion. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

**A shared ratio does not establish reduced transporter availability.** Relative to the geometric mean of SYN1, SNAP25, SYT1 and MAP2, SLC23A2 was 0.627 in S-KO cortex and 2.411 in KO organoids. Changing the denominator to either glucose carrier alone moves both below one. Same libraries. The cell types contributing these transcripts can differ across tissues. This contrast does not isolate a neuronal effect.  [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/) · dataset only.

**Two reductase transcripts carry a new discriminator.** TXNRD1 relative to GSR was 0.964 in hippocampus, 0.793 in cortex and 0.762 in organoids. The respective assignment counts were 8/10, 3/35 and 1/15. Exploratory screen with multiple comparisons. Check isoforms, developmental state and cellular origins before considering a shift between reducing systems.  [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

## D · An extracellular gain can be a warning

**Extracellular ascorbate can prolong glutamate exposure.** In anaesthetized rats the highest local ascorbate condition more than doubled striatal basal glutamate and added over 100 seconds to the return within ten percent of baseline after stimulation. Reverse dialysis. Release and clearance can both contribute. This local exposure cannot be inferred from the oral pair.  [PMID 15781152](https://pubmed.ncbi.nlm.nih.gov/15781152/) · abstract only.

**A weak sodium gradient could reduce terminal vitamin loading despite an extracellular gain.** Compare terminal ascorbate and extracellular persistence alongside sodium recovery. A slower terminal influx could leave more ascorbate outside. Synaptosomes in Figures 3 and 4 establish transport dependence. A lower evoked supply or altered glial release could produce the opposite extracellular sign. No WWOX flux data.  [PMID 26366722](https://pubmed.ncbi.nlm.nih.gov/26366722/) · queried not full read.

## Reproducibility and next questions

[Code](cycle80.py) takes an output directory using the pinned review 25 input paths. Mouse coding TPM and human gene counts. Controls and loss libraries 2/3, 4/3 and 2/4. Mouse G6pdx and human G6PD use separate symbols. Do not treat missing orthologue labels as zero. Check which reductase contribution survives cell matching and whether targeting selenium supply would address that step.

## Decision and delivery review

Retain the reduced vitamin comparison. An increase in uptake alone cannot justify prioritizing oxidized vitamin C. Distinguish glutathione recycling from the parallel thioredoxin branch.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Ascorbic acid (supplement) + Alpha-tocopherol (vitamin E) (supplement) | Stable | 6 → 6 | 1 → 1 (A) | A remains conditional on the original joint CSF evidence. A tracer of oxidized vitamin C does not raise confidence in neuronal conversion. |
| N-acetylcysteine (NAC) (medicine and supplement) + Ascorbic acid (supplement) | Stable | 23 → 23 | 9 → 9 (C) | No demonstrated paired terminal exposure or evidence that oral oxidized vitamin C bypasses the relevant constraint. |

[Decisions](cycle80_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.80.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.80.json)
