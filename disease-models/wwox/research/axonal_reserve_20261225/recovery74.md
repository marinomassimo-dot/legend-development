# WOREE | Is there a switch from new glutathione to recycling in Pvalb cells?

2026-12-27T04:25:05Z · Research cycle 74 · Public evidence · No clinical use

Test the apparent synthesis change against other guide targets and the same animals. Challenge precursor, maturation and induction assumptions before preferring a combination.

Lead tested class, perturbation and oligodendroglial stage selection. SCI_CODEX separated circuit effects from redox compensation, Keplero examined guanidinoacetate and Galeno tested exposure behind a proposed precursor substitution. A simple alternative is a cell state with less demand for synthesis.

## A · Seek alternatives in the same perturbation screen

**Few matched guide targets reproduce both redox contrasts.** At five bands, the geometric mean of the three synthesis folds was 0.789, or 0.755 relative to Slc1a1 and 0.687 relative to Gsr. Of 1530 other perturbations with comparable Pvalb support, 19 reached the first relative contrast, 23 the second and 6 reached both. Detection alone yielded 42 joint matches. Exploratory gene and population selection. The two contrasts share a numerator and controls. This is a specificity check, not a significance test. [Comparator counts](cycle74_pv.tsv). Keep perturbations with matched weight between 98 divided by 1.5 and 98 times 1.5. At three and ten bands the joint counts were 5 of 1539 and 8 of 1541. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**A same-mouse comparison weakens claims of a unique Pvalb defect.** Matching Pvalb to Sst profiles across 22 mice, the Pvalb-to-Sst contrast for synthesis relative to recycling was 0.327 with a central litter resampling range of 0.092–0.919. Detection gave 0.684 with 0.238–1.488. For Pvalb versus Lamp5 across 27 mice the CPM contrast was 0.594 with 0.204–1.364. Only eight litters with fixed support. Retain the within-class question while keeping the cross-class difference unresolved. [Paired comparisons](cycle74_paired.tsv). Of 20000 draws 19981 and 19931 respectively retained positive evaluable ratios. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Can recycling compensate for reduced synthesis?

**Active neurons can preserve glutathione through recycling under an acute challenge.** In cultured cortical neurons under peroxide challenge and synthesis blockade, glutathione declined more slowly after synaptic activation. Additional pharmacological inhibition of the reductase reversed the comparison. Reductase activity increased after activation. Figures 2c and 3d,m–n. Distinct pharmacology and activity experiments. No PV selection or compartment-specific NADPH measurement.  [PMID 25854456](https://pubmed.ncbi.nlm.nih.gov/25854456/) · queried not full read.

**Deleting Gclc in PV cells alters circuit plasticity.** After brief monocular deprivation, adult visual cortex contralateral bias was 0.57 in PV-specific mutants versus approximately 0.67 in controls, from an undeprived baseline around 0.68. Figure 4B–F. A circuit plasticity measure, five animals per group. It cannot specify the sign of late inhibitory charge or the effect of a smaller transcriptional change.  [PMID 25758057](https://pubmed.ncbi.nlm.nih.gov/25758057/) · queried not full read.

**Early marker changes can precede a later functional difference.** In global Gclm loss, adult thalamic reticular neurons required a more negative potential for repetitive bursting, −82.5 versus −69.2 mV. An earlier age comparison did not detect the same functional difference. Figures 1–3. Regional and developmental differences. This does not establish a cortical WWOX phenotype.  [PMID 35079122](https://pubmed.ncbi.nlm.nih.gov/35079122/) · queried not full read.

## C · Challenge an apparent creatine precursor imbalance

**Stage selection can remove the apparent GAMT deficit.** In P17 nuclear data, five depth bands and the broad lineage definition give loss to control Gatm 1.309 and Gamt 0.520. The late marker definition without a lineage requirement gives 1.201 and 1.094 respectively. The myelin-rich definition gives 1.087 and 0.782. Late overlap weight 17 with only six mutant Gamt molecules. One pool per genotype. Changing the definition changes who is observed. No equivalence established. [Stage sensitivity](cycle74_glia.tsv). A provisional precursor increase in Gatm, 2.600, cannot identify guanidinoacetate accumulation. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

**A precursor can influence spontaneous activity without changing a test response.** In cultured rat cortical networks, guanidinoacetate at 10 micromolar lowered spontaneous bursting without a detected change in evoked spike number or latency. Figures 2 and 6. No evidence that this concentration occurs in WOREE. Suppressing spontaneous bursts does not establish improved inhibitory function. Prioritize direct precursor and creatine measurements by developmental state over a new delivery proposal. [PMID 36671459](https://pubmed.ncbi.nlm.nih.gov/36671459/) · queried not full read.

## D · Can a precursor restore the final step?

**Gamma-glutamylcysteine can alter synthetase expression after a severe challenge.** The compound attenuated the cortical GSS reduction after experimental ischaemia. PC12 cells showed higher GSS mRNA and protein with the strongest response among tested concentrations at 3.5 millimolar. Figures 3–4. Survival, induction and precursor availability can contribute. No comparable central concentration in children or engagement of PV cells established.  [PMID 36139727](https://pubmed.ncbi.nlm.nih.gov/36139727/) · queried not full read.

**Uptake and breakdown can invalidate a proposed first-step bypass.** In neuron-rich primary cultures, GCL blockade abolished the glutathione response to extracellular gamma-glutamylcysteine. Figure 4. Cleavage and resynthesis are compatible with this result. A precursor upstream of GSS cannot establish rescue of absent GSS.  [PMID 9880576](https://pubmed.ncbi.nlm.nih.gov/9880576/) · queried not full read.

**An increase in whole-brain glutathione leaves the active species open.** Intravenous gamma-glutamylcysteine increased brain glutathione in mice. Abstract. Intact compound in specific neuronal populations, engagement after oral delivery and a functional combination effect remain unverified.  [PMID 21159318](https://pubmed.ncbi.nlm.nih.gov/21159318/) · abstract only.

## Reproducibility and next questions

[Class specificity](cycle74_pv.py) uses the cycle 72 feature cache and an output directory. Calculate the geometric mean of three guide folds and divide by the entry or recycling transcript fold. Match within mouse, batch, group, subclass and depth. For class comparisons use the smaller shared weight per mouse and resample whole litters 20000 times with fixed support. [Glial alternatives](cycle74_glia.py) uses the same inputs as cycle 73 and an output directory. The broad lineage requires two of Olig1, Olig2 and Sox10. Late requires two of Myrf, Opalin and Cldn11 without Pdgfra, Cspg4 or Vcan. Myelin-rich requires three of five myelin genes and the same exclusion. Definitions may overlap.

Next test whether glutathione recycling is accompanied by reducing capacity in PV cells, whether astrocytes provide the inducible response, whether substrate use consumes exportable glutamate and which functional measurement would reverse the preference for induction.

## Decision and delivery review

Keep synthesis and recycling as competing explanations. Withdraw the general glial GAMT premise. Hold gamma-glutamylcysteine with sulforaphane as an unverified substitution control.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | No verification of GSS induction or co-exposure in the relevant cells. The inducer remains conditional. |
| N-acetylcysteine (NAC) (medicine and supplement) + Creatine (supplement) | Stable | 13 → 13 | 3 → 3 (B) | The tissue contrast supplies no additional delivery evidence. |
| Gamma-glutamylcysteine (experimental probe) + Sulforaphane (supplement) | New | New → Hold | New → Hold (H) | H. Only a mechanistic control. No confirmed joint central exposure in the relevant cells. |

[Decisions](cycle74_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.74.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.74.json)
