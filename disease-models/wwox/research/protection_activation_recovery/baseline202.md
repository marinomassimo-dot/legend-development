# Which inhibition does a ketone restore?

Cycle 202 · Public evidence. [Question recorded first](plan202.md). The distinction matters for combining a putative fuel with an energy buffer or a channel modifier. A higher spontaneous event rate could reflect better provision of energy, release of more transmitter at first, less recruitment failure or simply a different starting condition.

## 1 · Resolve the baseline before extrapolating

**Baseline conflict.** [PMID 36197967, Fig. 6D–L and adjacent results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276203/). The 1.63 versus 4.50 Hz comparison is glucose transporter deficient (G1D) versus WT relay neurons under different glucose conditions. The separate comparison at 20 mM glucose reports 4.20 ± 0.65 versus 4.31 ± 0.84 Hz (24 versus 18 neurons). Similar means are compatible with acute glucose sensitivity. These are distinct records. The test did not establish equivalence.

The baseline for panel L is 20 mM glucose in the results but 2.5 mM in the caption. The [published plot](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d354/10276203/27ba55a79119/nihms-1904657-f0006.jpg) labels the solution **after** 10 min, 2.5 mM glucose plus 2.5 mM BHB. It cannot resolve the conflict. In a separate current clamp experiment (Fig. 7 text), all eight WT reticular neurons depolarized irreversibly on switching 20 to 2.5 mM. A severe response of the input population makes an unmatched glucose baseline consequential.

**Chart audit.** [PMID 36197967, Fig. 6L](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276203/figure/F6/). At 30 min the purple mean reads about 155% of baseline. Moving the centre by three pixels and axes by one gives 145–166%. This does not accommodate the textual increase of 16% (116% of baseline). The 50 min points read about 209% and 43%, compatible with the textual twofold and 46%. The coordinate range measures reading precision only. Seven neurons per arm do not imply seven independent animals. No exact early effect, fit to time constants or pointwise significance inferred.

## 2 · A decline can still be partial protection

**Untreated trajectory.** [PMID 36197967, thalamic results before Fig. 6L](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276203/) reports WT sIPSC frequency at 28.2% of baseline after 40 min of 20 to 2.5 mM glucose alone (five cells, exclusion for access resistance increase above 20%). This trajectory is not in panel L. If the results description rather than the caption describes the baseline, the BHB group ends 17.8 percentage points higher than that separate experiment despite losing 54 points relative to its own baseline. This arithmetic neither pairs the cells nor identifies a treatment effect. If the caption is correct the subtraction lacks a common baseline.

**Missing comparison.** Let g be the unknown G1D terminal fold without BHB under the very same switch. On an additive scale the putative excess G1D response is (2 − g) − (0.46 − 0.282) so zero occurs at g = 1.822. On a multiplicative scale the tie occurs at g = 2 × 0.282 / 0.46 = 1.226. For g = 1.4 the additive and multiplicative readings even favour opposite groups. The value 1.4 is a counterexample, not an estimate. Without the matched no-BHB trajectory the discriminating quantity is missing. Raw event changes also require the original baseline frequencies and their within-cell dependence. Multiplying percentages by the cross-sectional starting means would invent paired records.

## 3 · Recruitment, release and timing make different predictions

**Rival circuits.** [PMID 17409226, Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6672398/) reports roughly 32% lower firing of challenged GABAergic nigral neurons with BHB and a requirement for KATP signalling. A different direction is plausible in a different circuit. After dietary adaptation [PMID 33536056, Figs. 4 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC7860047/) reports larger evoked CA1 inhibition and lower paired-pulse ratio. A PV-cell ErbB4 perturbation attenuated the reported response. Separate significance levels do not establish an interaction. Whole diet, mixed recruitment and chronic adaptation cannot isolate an acute ketone.

**Discriminant.** Preserve initial extracellular glucose and record absolute reticular spikes, stimulus failures, first and late relay IPSC latency, dispersion, charge per successful axonal spike and charge per input including failures. More spontaneous events plus a larger first response but fewer late successful events favours a release or recruitment trade-off. Preserved inhibitory timing at the second train without extra pathological activity would change the comparison. A thalamic relay is not a cortical Pvalb terminal in WOREE.

## 4 · Do not conflate molecules or compartments

**Local supply.** [PMID 21070829, abstract](https://pubmed.ncbi.nlm.nih.gov/21070829/) reports two estimates of hippocampal extracellular BHB in adolescent diet-fed mice, 43.4 and 50.7 μM. The nominal 2,500 μM thalamic bath is about 58 and 49 times those values. Different regions and interventions preclude a minimum effective exposure or a claim of impossibility. Concentration alone cannot identify turnover. This is the same exposure evidence already carried by Galeno.

**Chemical identity.** [PMID 36197967, Fig. 8B](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276203/) reports 0/12 versus 8/12 provoked generalized tonic-clonic seizures with β-ketopentanoate versus no pretreatment. This is a C5 metabolite tested in a separate experiment, not evidence for the C4 ketone of Fig. 6L, the parent triheptanoin, an active combination, spontaneous seizure burden or functional persistence.

**Review.** [PMID 36197967](https://pubmed.ncbi.nlm.nih.gov/36197967/) offers a conditional substrate question. Keep D-BHB with creatine conditional, triheptanoin with BHB exploratory, and retigabine with BHB on hold. No new joint availability result, no movement.

## Public audit

[Data File S1](https://pmc.ncbi.nlm.nih.gov/articles/instance/10276203/bin/NIHMS1904657-supplement-Data_File_s1.xlsx) did not yield a workbook through the public routes checked. The static archive lists manuscript files only, the PMC link returned a preparation page and the journal supplement was inaccessible. No raw-data verification, leave-out analysis or final-bin estimate from individual cells is claimed. [fetch202.py](fetch202.py) verifies the figure digest. [contrast202.py](contrast202.py) reads manual coordinates and outputs [display precision](chart202.tsv), [missing comparison sensitivity](missing202.tsv) and [baseline scaling illustration](units202.tsv). Targeted results, captions, figure and abstracts only.

## Next comparisons

1. Does giving a C7 parent measurably deliver the relevant C5 species in the relevant compartment?
2. Can precursor oxidation and replenishment of intermediates be separated from altered excitability?
3. Is the glucose context the same in mechanistic tests and functional comparisons?
4. Which C7, C5 or C4 comparison could actually displace the simpler single-fuel route?
