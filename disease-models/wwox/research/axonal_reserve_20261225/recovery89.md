# WOREE | Does the purinergic signal transfer across WWOX models or track seizure history?

2026-12-27T06:30:38Z · Research cycle 89 · Public evidence · No clinical use

Look for a P2rx7 increase in an independent Wwox allele, challenge the cell assignment in two time courses, then compare the temporal predictions with measured functional outcomes.

Lead recomputed three public series. Keplero separated WWOX rescue and gliosis. SCI_CODEX checked the timing of purinergic currents and astrocyte exchange. Galeno audited brain exposure and the timing of seizure reduction. The next comparison needs pre-seizure measurements in a severe developmental model.

## A · A second genetic background

**The bulk increase does not carry across to P47T.** Sex-balanced P2rx7 mutant to control was 1.005 in prefrontal cortex, 1.004 in hippocampus, 0.947 in cortex and 0.963 in cerebellum. In cortex P2rx4 was 1.325, Panx1 1.385 and Abcc1 1.330. Cerebellar Abcc1 was 0.806. GSE215425, five per group in forebrain, four controls and three mutants in cerebellum. Six cerebellar omissions retain both sexes per arm. Regions may reuse animals. Adult partial loss and bulk measurement do not exclude an interneuron effect. [Regions](cycle89_regions.tsv). Fixed normalisation under omissions. [PMID 36828035](https://pubmed.ncbi.nlm.nih.gov/36828035/) · dataset only.

**Restoring neuronal WWOX also changes glial markers.** In global knockout mice, early neuronal WWOX replacement reduced cortical hyperactivity and the number of CA3 cells positive for GFAP or Iba1 at P19. Figure 3A–B and E–G. Histology used three animals per genotype. Development, injury and activity can all change together. Glial activation could be secondary. The study does not attribute rescue to P2X7.  [PMID 34747138](https://pubmed.ncbi.nlm.nih.gov/34747138/) · queried not full read.

## B · Which cells should form the denominator?

**A large tissue signal can lag the innate response.** In pilocarpine CA1, P2rx7 rose to 1.137, 1.909 and 3.051 times time-matched control at 12, 36 and 72 h. Relative to the geometric mean of Aif1 and C1qa the ratios were 1.343, 0.660 and 0.416. Relative to Cx3cr1, P2ry12 and Tmem119 they were 4.554, 2.233 and 1.018. Three per arm per time. Both reference panels can change within a cell. In an independent acquired kainate series, six per arm, day 7 P2rx7 was 2.102 and only 0.232 relative to Aif1 and C1qa. Ratios demonstrate sensitivity to the reference, not estimates of cell fraction. [GSE241219](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE241219) and [GSE319769](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE319769). PMID for CA1. [PMID 38092829](https://pubmed.ncbi.nlm.nih.gov/38092829/) · dataset only.

**A single seizure can increase purinergic current without a detectable RNA increase.** After electroconvulsive shock, mean ATP-evoked current density in microglia was 0.596 versus 0.152 pA per pF in controls, eight versus twelve cells. No corresponding significant increase in P2rx7 transcript was detected. Figures 7–8. Acute seizure model. ATP current does not uniquely measure a single receptor subtype.  [PMID 31058213](https://pubmed.ncbi.nlm.nih.gov/31058213/) · queried not full read.

## C · Challenge an assumed sequence from purinergic activation to xCT

**Astrocyte xCT can rise later than the acute seizure window.** After pilocarpine the CA1 astrocyte signal increased at days 14, 21 and 28, with no detected increase at days 1 and 7. Lowering Slc7a11 predominantly in astrocytes reduced extracellular glutamate. Figures 3 and 4. The transcript series above ends at 72 hours in CA1. This separate experiment cannot show that the early purinergic response caused later exchange.  [PMID 39310099](https://pubmed.ncbi.nlm.nih.gov/39310099/) · queried not full read.

## D · Exposure and seizure effects need their own clocks

**A delayed seizure signal needs a matched exposure time course.** In epileptic mice JNJ-54175446 reached brain at three hours in a separate concentration cohort. The comparison of seizure rates gave p=0.096 during treatment and p=0.022 after withdrawal, eight animals per group in the EEG analysis. Figure 2 and S2. Different p values alone cannot establish a phase interaction. No matched washout occupancy, no NAC arm and no WWOX. A persistent pharmacological effect and disease modification are unresolved.  [PMID 38259288](https://pubmed.ncbi.nlm.nih.gov/38259288/) · queried not full read.

**Test receptor function before the first electrographic event.** Compare cell-resolved ATP responses before and after onset, at comparable seizure burden with and without neuronal WWOX restoration. Include a seizure-reduced group with Wwox unchanged. A pre-onset change surviving seizure suppression would favour an upstream role. A signal confined to affected tissue after seizures would instead direct attention to the reactive compartment. No such contrast is claimed here.  [PMID 34747138](https://pubmed.ncbi.nlm.nih.gov/34747138/) · queried not full read.

## Reproducibility and next questions

[Code](cycle89.py) takes the GSE215425 folder, the separate seizure series folder and an output path. See [input hashes](transition.sha256) and [regional results](cycle89_regions.tsv). Positive-row median ratios are estimated within each time or region. Recheck severe loss in the juvenile brain and human organoids using separate references for innate, neuronal and glial contributions.

## Decision and delivery review

Challenge an assumed early P2X7 to late xCT sequence. Test whether changes in transmitter handling precede seizures and survive matching the activity burden. Keep the two drug comparisons separate.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + JNJ-54175446 (experimental drug) | Stable | Hold → Hold | Hold → Hold (H) | Separate brain PK in mice helps interpret the antagonist. Joint central exposure during the EEG response remains unknown. |
| N-acetylcysteine (NAC) (medicine and supplement) + Probenecid (prescription drug) | Stable | 6 → 6 | 3 → 3 (B) | B. Separate the human injury CSF evidence from speculation about regional channel function. |

[Decisions](cycle89_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.89.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.89.json)
