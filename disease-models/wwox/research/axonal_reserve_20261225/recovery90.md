# WOREE | Does a human organoid signal support global ATP channel blockade?

2026-12-27T06:34:14Z · Research cycle 90 · Public evidence · No clinical use

Revisit the three severe loss series. Check competing sources of the RNA, the sign of a cell-selective intervention and whether a combination effect survives the change from survival to physiological function.

Lead recomputed gene ratios and enumerated library assignments. Keplero checked the cell composition of WWOX organoids. SCI_CODEX sought a counterexample to uniformly harmful ATP release. Galeno separated the direct injury result from functional recovery and reviewed the same clinical cohort across publications.

## A · Test transfer to juvenile mouse tissues and human organoids

**Hippocampus and cortex disagree on Panx1.** In P17 Syn1 loss, coding Panx1 ratios were 1.538 in hippocampus and 0.781 in cortex. Relative to Syn1, Snap25, Syt1 and Map2 they were 1.803 and 0.769. One of ten and nine of 35 label assignments reached the respective absolute log contrast. Raw P2rx7 ratios were 0.874 and 0.797. Three loss vs two or four controls. Small numbers, selected genes and unverified exchangeability. A cortical P2rx7 ratio of 1.979 relative to Aif1 and C1qa illustrates how a collapsing reference reverses the sign. [Bulk](cycle90_bulk.tsv) and [assignments](cycle90_assignments.tsv). The regions are part of one study family. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

**P2RX7 rises in organoids while PANX1 depends on the reference.** In GSE156243 bulk organoids P2RX7 was 2.275 times control and 1.415 relative to AQP4, ALDH1L1, SOX9 and HEPACAM. ABCC1 moved from 1.620 to 1.008 with that reference. PANX1 was 0.800 raw, 1.150 relative to neuronal markers and 0.498 relative to the glial panel. One WiBR3 background, four knockout vs two controls. P2RY12 had zero signal. No ratio to the three-marker homeostatic panel is available. The glial panel is a sensitivity analysis, not a cell count.  [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/) · dataset only.

## B · Can one assign the source of the transcript?

**Radial glia complicate the cell assignment.** The same organoid study used GFAP as a marker shared by radial glia and astrocytes at weeks 15 and 24. S100β and progenitor DNA damage were also assessed. Figure 3 and EV2. Microscopy does not establish a microglial or neuronal source of P2RX7 in the sequenced organoids. Avoid counting it as a new human genetic background.  [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/) · dataset only.

**Functional receptor responses are possible in human astrocytes.** In human iPSC-derived astrocytes, P2X7 antagonists reduced agonist-evoked calcium responses. Figure 2. A plausible alternative cellular source in another system. No WWOX assignment.  [PMID 37453017](https://pubmed.ncbi.nlm.nih.gov/37453017/) · queried not full read.

**PANX1 can localise to several developing cell types.** In a separate organoid model PANX1 was detected at the apical surface of ventricular-like zones and later in neurons and GFAP-positive glia. Figures 3 and 8. Localisation alone cannot determine which channel opens under load.  [PMID 38212304](https://pubmed.ncbi.nlm.nih.gov/38212304/) · queried not full read.

## C · A channel can protect and aggravate within the same model

**The sign of channel loss switches with the targeted cell.** In juvenile mice after kainate, time to bilateral forelimb clonus averaged 19.7 minutes after astroglial Panx1 deletion, 26.1 in controls and 32.3 after neuronal deletion. Figure 1c. Behavioural provocation endpoint. Global pharmacology need not reproduce either conditional genotype.  [PMID 30862176](https://pubmed.ncbi.nlm.nih.gov/30862176/) · queried not full read.

**Less extracellular ATP can accompany greater paroxysmal activity.** Loss of astroglial Panx1 lowered extracellular ATP during activity from 2.55 to 0.53 nM in juvenile hippocampal preparations. Paroxysms emerged and A1 receptor activation restored the ordinary pattern. Figures 5–7. Bulk bath ATP and receptor dependence support a protective route. Local adenosine concentration was inferred. Test the balance of A1 restraint and excitatory signalling in the same circuit.  [PMID 36477165](https://pubmed.ncbi.nlm.nih.gov/36477165/) · queried not full read.

## D · Separate exposure from a target-specific benefit

**Human exposure evidence also signals other transported metabolites.** An exploratory CSF analysis after brain injury found shifts in glutathione and conjugates, sulfate-related metabolites and prostaglandins. Figure 5 and supplement 2. Same small clinical cohort as the pharmacokinetic trial. No independent replication or direct measure of synaptic rescue.  [PMID 29742587](https://pubmed.ncbi.nlm.nih.gov/29742587/) · queried not full read.

**Ask for the increment at matched intracellular precursor exposure.** The pair outperformed NAC after stretch injury for neuronal glutathione and cell survival. Loss of glial ATP signalling could have the opposite functional consequence in an intact circuit. Figure 1A–D for the injury endpoints. Compare absolute late inhibition at matched work, interstitial ATP and adenosine, and spontaneous events. A benefit fully explained by higher NAC exposure would redirect attention to delivery.  [PMID 26830358](https://pubmed.ncbi.nlm.nih.gov/26830358/) · queried not full read.

## Reproducibility and next questions

[Code](cycle90.py) reuses the pinned public inputs in astrostate and takes an output directory. Geometric group ratios use coding mouse TPM or human CPM. Omission limits drop one library. Absolute log contrasts count ties. No pseudocounts. Next check the independent distribution of P2RX7, ABCC1 and PANX1 across developmental cell types.

## Decision and delivery review

Pursue cell identity and local ATP conversion first. Separate substrate delivery from net network inhibition. Keep global channel modulation conditional.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Probenecid (prescription drug) | Stable | 6 → 6 | 3 → 3 (B) | B. Co-detection in injury CSF is informative. The biochemical follow-up reuses the exposure cohort and indicates additional substrates. |
| N-acetylcysteine (NAC) (medicine and supplement) + JNJ-54175446 (experimental drug) | Stable | Hold → Hold | Hold → Hold (H) | Human cell pharmacology and bulk RNA do not establish joint exposure. |

[Decisions](cycle90_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.90.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.90.json)
