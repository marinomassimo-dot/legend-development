# WOREE | Can the same purinergic mechanism support basal glutathione and worsen the response to stress?

2026-12-27T06:24:41Z · Research cycle 88 · Public evidence · No clinical use

Evaluate how unusual the two-class RNA signal is and ask whether loss of receptor function helps the endpoint of interest. Relate this to xCT expression, absolute glutathione and the second inhibitory response.

Lead compared the matched screen with other perturbations and checked two independent calculations against published aggregate statistics. Keplero reviewed the xCT and glutathione branch. SCI_CODEX separated excitatory drive from inhibitory output. Galeno checked human functional evidence distinct from the PET cohort. The two mouse glutathione papers are from a related research group.

## A · A shared change is an attribution problem

**An uncommon two-class RNA pattern survives a change of scale.** P2rx7 relative to controls was 1.448 in subclass 052 and 1.333 in predicted excitatory profiles. Of 1,083 other targets comparable on both supports, eight reached both cutoffs and 17 reached the product. Doubling the support tolerance from unity admitted 1,663 and the joint count was 16. The thresholds came from the observed screen. The product and the joint rule ask different questions. Neither establishes a calibrated probability. Both use shared reference cells and the same underlying screen. [Joint](cycle88_joint.tsv) and [single-group counts](cycle88_specificity.tsv). At the original 1.5 tolerance, weighted counts gave one joint match and detection gave zero. GABA includes Pvalb. Do not count it as replication. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**The neighbouring receptor does not show the same pattern.** P2rx4 guide to control was 0.889 in 052 and 1.072 in excitatory profiles. The relative increase in P2rx7 is therefore not a uniform upward change across these neighbouring genes. The approach cannot resolve receptor protein localization, mapping of specific isoforms or the activity of either channel.  [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

## B · Does loss of the receptor blunt the NAC response?

**A positive observation in one genotype is insufficient for a genotype interaction.** In mouse hippocampus, vehicle to NAC total glutathione changed from 3.98 to 4.53 in wild type and 3.45 to 3.49 in receptor knockout, in micrograms per mg protein. Difference in changes 0.51. Assuming independent means, the propagated standard error is 0.449 and the absolute statistic is 1.14. Figure 2 and results. Seven per group with reported SEM. No evidence that this difference reliably separates the genotypes follows from this approximation. A constitutive deletion is not an acute antagonist. [Interaction calculation](cycle88_NAC.tsv). No participant or animal measurements were reconstructed. [PMID 32316268](https://pubmed.ncbi.nlm.nih.gov/32316268/) · queried not full read.

**More xCT can accompany lower total glutathione.** After an inflammatory challenge, wild-type mouse hippocampal xCT protein reached 137 percent of its control, with total glutathione about 86 percent of baseline. Knockout retained about 95 percent of its own lower baseline. Final levels were 4.29 and 4.31 micrograms per mg protein. Figure 6A–G. Different starting points. Bulk protein cannot establish cystine flux, cellular localization or glutamate release. The immune challenge does not simulate ordinary physiological activity.  [PMID 35453462](https://pubmed.ncbi.nlm.nih.gov/35453462/) · queried not full read.

**The reported summary statistics need clarification.** For the two within-genotype comparisons in Figure 6A, the conventional two-group equal-size calculation gives F near 25.2 and 72.0 from the reported means and SEM, against 11.618 and 19.835 in the text. Assumes independent groups, equal size and analysis on the stated scale. Raw values and underlying model terms were unavailable. Rounding the control reported as 5 to one decimal is an assumption. Do not substitute reconstructed significance for the published analysis. [Consistency calculations](cycle88_lps.tsv). Preserve the descriptive pattern. Do not use the reported F statistics as independent confirmation. [PMID 35453462](https://pubmed.ncbi.nlm.nih.gov/35453462/) · queried not full read.

## C · Absolute inhibition and extracellular clearance

**Glutamate removal can change before enzyme expression.** In an astrocyte-like cell line, purinergic stimulation reduced sodium-dependent glutamate uptake within minutes. Glutamine synthetase activity and abundance fell after two hours. Cell line and agonist pharmacology. This supports a competing rapid uptake mechanism alongside slower changes in xCT. It does not show a WWOX flux defect.  [PMID 18067549](https://pubmed.ncbi.nlm.nih.gov/18067549/) · abstract only.

**A better paired-pulse ratio can accompany weaker inhibition.** Astrocyte activation decreased evoked inhibitory current amplitude by 44.3 percent in wild-type cortex while the paired-pulse ratio rose by 0.16 at 50 ms. The amplitude reduction was 14.3 percent in P2X4 knockout. Figures 6–7. The group sizes for the first amplitude and ratio differed. Do not multiply group means to reconstruct the second response. This is a P2X4 alternative to a P2X7 attribution.  [PMID 24409095](https://pubmed.ncbi.nlm.nih.gov/24409095/) · queried not full read.

## D · Human target signals and decisions

**Specific binding can be stronger outside cortical grey matter.** In resected human epilepsy tissue the specific binding of a P2X7 radioligand was about twice as high in white matter as grey matter. Figures 2–4. Ex vivo receptor distribution is distinct from drug occupancy, a cell assignment or an effect on seizures.  [PMID 36535632](https://pubmed.ncbi.nlm.nih.gov/36535632/) · queried not full read.

**A peripheral response can coexist with an inconclusive functional comparison.** In an independent adult depression study the investigational antagonist reduced stimulated blood cytokine release. The main depression scales did not show a clear advantage. Figures 2–3 and biomarker results. Different disease and endpoints. The study does not answer the seizure or interneuron question.  [PMID 37482560](https://pubmed.ncbi.nlm.nih.gov/37482560/) · queried not full read.

## Reproducibility and next questions

[Screen code](cycle88.py) uses the [cycle 87 feature hashes](cycle87.sha256), that public cache and an output path. The default is five depth bands and support from two thirds to 1.5 times the Wwox value. [Aggregate calculations](cycle88_arms.py) take an output directory. Divide the squared difference of means by the sum of squared SEM for a two-arm consistency check. Next seek transfer to an independent WWOX model, distinguish developmental timing from inflammation and compare the active combinations on the functional evidence that survives omission of a study family.

## Decision and delivery review

Elevate the question of context-dependent xCT and glutathione coupling. Keep receptor blockade on hold. Separate first amplitude, absolute second response and response ratio.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + JNJ-54175446 (experimental drug) | Weakened | Hold → Hold | Hold → Hold (H) | Adult ex vivo distribution and blood pharmacodynamics do not resolve regional selectivity or joint brain exposure. |
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | No exposure change inferred from the inflammatory model. |

[Decisions](cycle88_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.88.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.88.json)
