# WOREE | Which inhibitory cells carry the contrast, and did creatine reduce the work?

2026-12-27T02:51:26Z · Research cycle 67 · Public evidence · No clinical use

Does a cell class explain the apparent mismatch between monocarboxylate and mitochondrial entry? Can a change in firing mimic preservation of energy?

One initial explanation was contamination of the comparison by predicted chandelier cells. A less obvious rival was a large contribution from one of several other cell classes. Lead refit the mosaic analysis, Keplero separated inhibitory circuits, SCI_CODEX assessed creatine against acute output and Galeno checked the most relevant joint formulation. Lead independently replayed the electrophysiology workbook.

## A · Reopen the residual inhibitory category

**Chandelier cells were not estimable on matched support.** The preceding residual group excluded class 052 but allowed 051. Excluding both Pvalb labels changed the Slc16a7 and Mpc1 guide ratios from 1.253 and 0.887 to 1.257 and 0.888 under five depth bands. Isolating 051 yielded no common support. Zero support does not imply absence of an effect. Recomputing depth bands changes some weights even when omitted profiles contribute no direct matched counts. [Class estimates](cycle67_classes.tsv). Compare the separate predicted classes before merging any Pvalb result. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The joint direction is concentrated in the predicted Lamp5 group.** Class 049 had Slc16a7 1.350 and Mpc1 0.843 with matched weight 63 per arm from 37 mice and eight litters. Class 053 Sst had 0.966 and 0.995 with weight 33. Excluding 049 from the residual group left 1.111 and 0.948 by cell-average CPM but 0.975 and 1.019 by weighted counts. Predicted subclass and marker expression differ. The cell sets supporting different contrasts overlap. Only 39 weighted Slc16a7 guide UMIs in 049. No subtype-specific disease effect is established. Within 049 the count ratios were 1.326 and 0.881. Verify within-class composition, litter influence and relative detection in this subclass. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The perturbation comparison depends on the measurement scale.** After excluding 051 and 052, among 965 other perturbations with comparable matched support, 9 matched or exceeded both directions on cell-average CPM, 35 on weighted counts and none on detected fraction. For the ratio alone the respective counts were 43, 95 and 27. The same comparison pool was reused and the target contrast selected after inspection. These counts describe the matched screen. They have no calibrated inferential interpretation. [Both outcomes and the ratio evaluated separately](cycle67_background.tsv). A zero for the joint event cannot certify uniqueness. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Does recruitment have the same sign across circuits and phases?

**Convulsive and electrographic events can diverge.** Activation of hippocampal chandelier cells in an adult mouse kainate model was associated with convulsions in 2 of 10 animals compared with 8 of 10 controls. Electrographic events still occurred across groups. Figures 1 and 4. No inference of ATP reserve, Wwox response or identity of cortical cells from the separate mosaic screen. Record both event types and local recruitment. [PMID 41159492](https://pubmed.ncbi.nlm.nih.gov/41159492/) · queried not full read.

**Less late interneuron activity can abbreviate an established event.** In a different cortical seizure model, driving PV cells toward hyperpolarization after more than two seconds shortened seizures by 29.1% over 31 trials in six mice. Results referring to supplementary Figure 5. Timing, location, circuit and chloride history differ. Neither result predicts the effect of restoring a physiological second response. Distinguish seizure phase and native chloride from ordinary inhibitory work. [PMID 30874549](https://pubmed.ncbi.nlm.nih.gov/30874549/) · queried not full read.

## C · Challenge apparent energetic protection by measuring output

**Fixed current did not ensure matched work during acute creatine exposure.** In both source sheets together, 51 cortical neurons produced 582 spikes before acute creatine, 532 during exposure and 578 after washout at 300 pA. Within cells, 23 fell, 23 were unchanged and 5 increased. Median change was zero. Figure 7F–G. The selected sensitive group accounts for 47 of the net 50 fewer spikes. These cells cannot be treated as independent animals. Current injection does not measure output in WOREE. [Public source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC10735228.1/elife-89317-fig7-data1.xlsx). All 21 current levels together gave 9102, 8468 and 9211 spikes. The steps are repeated measures. [PMID 38126335](https://pubmed.ncbi.nlm.nih.gov/38126335/) · dataset only.

**Preserved cellular energy did not guarantee protection from peroxide.** In embryonic neuronal cultures creatine preserved the combined ATP and PCr measurement under moderate peroxide challenge, yet it failed to prevent peroxide-induced injury and worsened toxicity at high exposure. Figures 3–5. The combined energy readout cannot resolve PCr kinetics. This model differs from ordinary firing and from the isolated mitochondrial creatine kinase preparation. Compare baseline and post-load peroxide alongside tissue injury at equal output. [PMID 22347384](https://pubmed.ncbi.nlm.nih.gov/22347384/) · queried not full read.

## D · Which formulation could test the phosphate buffer?

**The combination protected some biochemical endpoints in a different lesion.** Concurrent creatine and pyruvate during induction of experimental phenylketonuria in young rats prevented some redox and phosphotransfer abnormalities. No attribution of an increment over each single, direct measure of PCr half-refill or matched evoked response. The article reports several regional comparisons. No reliance on an ambiguous cortical statistic. A protective enzyme activity result would still leave net forward and reverse rates in active neurons unresolved. [PMID 31352540](https://pubmed.ncbi.nlm.nih.gov/31352540/) · abstract only.

**Higher plasma peak for a salt does not establish joint delivery.** In six adults the creatine peak with creatine pyruvate was 1.29 times that with creatine monohydrate, p=0.075. Table 3. No demonstration of a gain versus monohydrate or of simultaneous cerebral pyruvate delivery. The salt is a different intervention from separately supplied substrates. Keep the formulation and biological comparison distinct. [PMID 17997838](https://pubmed.ncbi.nlm.nih.gov/17997838/) · queried not full read.

**A smaller energetic dip may reflect a changed input to the circuit.** If acute creatine changes thresholds in a subset, protocol-matched stimulation could reduce total work and appear to preserve reserve without improving late transmission. Separate models and cell types. The cortical workbook does not identify a responsive inhibitory subtype. Contrast fixed command with fixed delivered spikes and calcium burden. Retain a buffering hypothesis if initial output remains intact and late absolute output improves at comparable work. [PMID 38126335](https://pubmed.ncbi.nlm.nih.gov/38126335/) · queried not full read.

## Reproducibility and next questions

[Subclass and background code](cycle67.py) uses the cycle 66 inputs, predicted classes 049 Lamp5, 053 Sst, 051 Pvalb chandelier and 052 Pvalb, preserving exact source, batch, group and subclass matching. Refit 3, 5 or 10 depth bands. The background uses five bands, positive measurable contrasts and perturbations within 25% or 50% of matched weight. Output reproduced on duplicate runs. [Spike code](cycle67_spikes.py) checks the source hash and reads F and G together and separately. [Aggregates](cycle67_spikes.tsv) include changes against control and mean of both flanking conditions.

Next questions. A. Is Lamp5 sensitive to individual litter or within-class composition? B. Which features distinguish a compensatory transport signal from a shift in cellular identity? C. What type of inhibition might be missed by measuring only the first fast current? D. Does any comparator sustain late inhibitory output without erasing useful excitation?

## Decision and delivery review

Preserve creatine with pyruvate as a conditional comparison. Require actual output matching and separate assessment of the Lamp5 signal. No promotion of an interneuron-targeted pair.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Creatine (supplement) + Pyruvate (metabolic substrate) | Stable | 3 → 3 | 9 → 9 (C) | No new evidence for joint exposure from the oral salt. A plasma creatine peak does not qualify neuronal pyruvate delivery. |
| N-acetylcysteine (NAC) (medicine and supplement) + Creatine (supplement) | Stable | 13 → 13 | 3 → 3 (B) | The new cellular readout does not settle joint brain exposure. |
| AUT00206 (investigational drug) + Creatine (supplement) | Unresolved | Hold → Hold | Hold → Hold (H) | Hold. No evidence that this pair reproduces the unnamed Wwox intervention or reaches both intended targets together. |

[Decisions](cycle67_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.67.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.67.json)
