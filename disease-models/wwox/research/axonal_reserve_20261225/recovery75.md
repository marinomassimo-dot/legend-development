# WOREE | Can an inducible reductase be supplied in the right cell?

2026-12-27T05:09:40Z · Research cycle 75 · Public evidence · No clinical use

Ask what could support glutathione recycling during matched activity. Compare a mitochondrial alternative, a neighbouring astrocyte and an accessible drug metabolite.

Lead challenged transcript specificity and genetic background. Keplero separated maximum capacity from activity-linked supply. SCI_CODEX considered the cellular site of induction. Galeno separated exposure to the parent from the active metabolite. Free reconsideration allowed a lower-demand state to remain a rival to failed compensation.

## A · Separate transcriptional demand and reductant supply

**The synthesis signal survives alternative identity denominators.** Across 98 guide profiles with matched support at five bands, the synthesis fold was 0.789. It was 0.775 relative to Gad1, Gad2 and Slc32a1, 0.771 relative to Pvalb, Kcnc1 and Kcnc2 and 0.801 relative to Pkm and Pfkp. Additional matching on detected Pvalb together with either channel gave 0.788 for synthesis alone. All comparisons reuse the same screen. Adjusting for state may condition on an effect of perturbation. Marker panels cannot establish equal firing. [Module contrasts](cycle75_modules.tsv) and [gene estimates](cycle75_supply.tsv). [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The data do not isolate PGD as the constraint in Pvalb cells.** G6pdx was 0.787 and Pgd 1.000. Their geometric mean relative to Gsr was 0.773 with a fixed-support litter range of 0.544–1.070. Idh1 and Me1 moved in opposite directions with only 16 and 7 guide molecules. No identified flux or general collapse. The apparent Gsr increase alone also has a broad range, 0.785–1.570. Low counts make exact alternative source assignment unsafe.  [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**Mitochondrial partners deserve a separate check.** Nnt was 0.725 with 108 molecules in guide profiles. The geometric mean of Nnt and Idh2 was 0.790, whereas Nadk2 was 0.975. The source methods describe C57BL/6J or CD-1 crossed with Cas9 mice. A common-mouse comparison reduces background imbalance. The animal sheet used for litter matching does not resolve functional Nnt alleles, protein or reaction direction. A matrix signal cannot establish the cytosolic source. Nnt alone and two-gene panels are distinct estimates. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**A known background allele complicates a functional reading of Nnt RNA.** The C57BL/6J line can carry an in-frame deletion of Nnt exons 7–11 with absent protein. A signal elsewhere in the transcript cannot establish intact enzyme. An external genetic result. It does not genotype the crossed mice or explain a within-mouse difference. Confirm background and protein before selecting an NNT-dependent intervention.  [PMID 16804088](https://pubmed.ncbi.nlm.nih.gov/16804088/) · abstract only.

## B · Can continued work disguise a change in substrate use?

**Activity in supplied cofactor and endogenous flux are separable.** The activity assay supplied NADPH. Neuronal activation increased reductase capacity, yet lower Gsr RNA after NMDA blockade in young animals did not establish a corresponding reduction in activity. Methods, Figures 2–3 and S4. Reanalysis of the same study as the prior cycle. It cannot measure the cofactor available during repeated firing.  [PMID 25854456](https://pubmed.ncbi.nlm.nih.gov/25854456/) · queried not full read.

**A preserved initial field integral does not resolve the redox cost of a train.** Under G6PDi-1, stimulation-associated glucose use declined to 79.8 percent of control while the integrated population spike response was 99.3 percent in the reported CA1 comparison. Figures 2–6. The ROS series used a different age group. No measured PV NADPH or subsequent inhibitory output. Resolve cytosolic and mitochondrial NADPH, GSSG recovery and response to a second train with verified first-train output. [PMID 38339211](https://pubmed.ncbi.nlm.nih.gov/38339211/) · queried not full read.

## C · Which cell responds to the inducer?

**A mixed neural response can be predominantly astrocytic.** In mixed cortical cultures, sulforaphane-associated antioxidant response element reporter activity appeared predominantly in GFAP-positive cells. Figure 1B,E. Subsequent mechanistic controls used another inducer. Reporter location does not establish transfer to PV neurons.  [PMID 14762128](https://pubmed.ncbi.nlm.nih.gov/14762128/) · queried not full read.

**An early neuronal response remains plausible.** In immature hippocampal cultures enriched in neurons, sulforaphane increased Gclm approximately twofold under the control condition. Gclc induction was inconclusive. Figure 6. Residual glia, maturity and stress state matter. Functional glutathione synthesis in mature PV cells remains unmeasured.  [PMID 19998483](https://pubmed.ncbi.nlm.nih.gov/19998483/) · queried not full read.

**Maturation can change the cell competent to respond.** Cortical neurons showed a developmental decrease in Nrf2 expression and their response to an inducer differed with maturity. Figures 1 and 3. The inducer was tBHQ. A maturation effect in these cultures cannot predict the magnitude of the sulforaphane response in WOREE. Separate glial induction and transfer of labelled substrate from neuronal induction. Resolve the cell in which new glutathione appears and the cell controlling its supply. [PMID 25967870](https://pubmed.ncbi.nlm.nih.gov/25967870/) · queried not full read.

## D · Would an alternative inducer be a better partner?

**Dimethyl fumarate offers a distinct recycling control.** In HT22 cells dimethyl fumarate increased reductase and supported reduced glutathione without extracellular cystine. Acute inhibition of the reductase impeded the recovery. Figures 1 and 4. Inhibiting this enzyme for longer itself induced a protective response. Timing, line and parent compound matter.  [PMID 28116039](https://pubmed.ncbi.nlm.nih.gov/28116039/) · queried not full read.

**The measured human CSF analyte was monomethyl fumarate.** The reported adult CSF concentration of monomethyl fumarate was 11 percent of plasma. The reported peaks occurred at seven and five hours respectively. Abstract, 16 adults with progressive multiple sclerosis. This does not establish central exposure to the parent used in the cell experiment, a shared peak concentration ratio or transfer to children.  [PMID 33773271](https://pubmed.ncbi.nlm.nih.gov/33773271/) · abstract only.

**An MRS change leaves synthesis and recycling unresolved.** An open adult study reported higher estimated prefrontal glutathione over time without the same finding in the occipital voxel. It used total creatine fixed at 10 millimolar as the internal reference. Table 5 and methods. Tissue ratios cannot resolve cellular flux. Reusing the reference assumption would be especially problematic in a study designed to change creatine.  [PMID 37651844](https://pubmed.ncbi.nlm.nih.gov/37651844/) · queried not full read.

## Reproducibility and next questions

[Code](cycle75.py) takes the same public mosaic cache and output arguments as cycle 72 with [these feature hashes](cycle75.sha256). Gpx4 was unavailable by the requested symbol and was omitted. The extra match called both uses a binary flag for detection of Pvalb together with either Kcnc1 or Kcnc2. Compare the individual flags as well. Report 2.5th–97.5th percentiles over positive finite results from 20000 fixed-support whole-litter resamples. These ranges describe sensitivity after selection.

Next resolve whether apparent matrix loss is shared by other mitochondrial transcripts or depends on background. Test how readily inducible glia transfer a useful metabolite and whether an alternative parent and its metabolite give the same response. Check whether redox recovery diverts glucose from terminal work.

## Decision and delivery review

Retain the synthesis and recycling comparison without assigning the deficit to PGD. Keep NAC with dimethyl fumarate on hold as a chemical identity control. Verify background before extending the NNT signal.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | A glial response could matter without high exposure in each PV cell. No direct joint delivery or measured transfer demonstrated. |
| Pyruvate (metabolic substrate) + AG1 (experimental probe) | Stable | 23 → 23 | 16 → 16 (D) | Expression data cannot remove the delivery barrier for the experimental activator. |
| N-acetylcysteine (NAC) (medicine and supplement) + Dimethyl fumarate (prescription drug) | New | New → Hold | New → Hold (H) | H. Adult CNS metabolite data do not validate engagement of the parent or the combination. |

[Decisions](cycle75_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.75.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.75.json)
