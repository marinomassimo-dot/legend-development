# WOREE | Would the same pairs advance after a challenge to local NAD synthesis and joint delivery?

2026-12-27T06:48:35Z · Research cycle 93 · Public evidence · No clinical use

Test the retrospective Nmnat2 to Nampt contrast outside the selected profiles. Ask which interpretation changes the next comparison and which part of each leading pair survives removal of one evidence family.

Lead compared alternative perturbations and tissue series. Keplero evaluated partial enzyme loss and transport. SCI_CODEX separated nicotinamide from other precursors. Galeno tested the dependence of the two delivery leaders on separate and joint evidence. These are research questions for WWOX. No regimen or efficacy is inferred.

## A · Challenge specificity and transfer

**The relative signal depends on the way counts are summarised.** In predicted excitatory cells 66 of 1195 other perturbations reached the observed 0.852 or lower by mean per-cell CPM. With weighted counts 225 reached the observed 0.916 or lower. Among 1083 comparable on both supports, 29 met both observed CPM cutoffs but 221 reached the Pvalb to excitatory quotient. Five depth bands and support from two thirds to 1.5 times the Wwox weight. Both cutoffs require at least the 052 ratio and at most the excitatory ratio. Thresholds were selected on the same screen. These counts do not test a genotype by cell class interaction. [Single-class results](cycle93_specificity.tsv) and [two-class contrasts](cycle93_joint.tsv). Both use the same controls and input family. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**Regional concordance is incomplete and the human estimate is unstable.** In neuronal deletion, coding Nmnat2 relative to Nampt was 1.096 in P17 hippocampus and 0.866 in cortex. Seven of ten and 20 of 35 label assignments reached the absolute log contrasts. The human organoid ratio was 0.787 with seven of fifteen as extreme and single omissions from 0.620 to 1.001. Corresponding Sarm1 relative to Nmnat2 was 0.773, 0.850 and 1.845. A shared shift in SARM1 activity is not established by these transcript data. The two mouse regions reuse a study family and the organoids represent one background. [Tissue estimates](cycle93_bulk.tsv) and [assignments](cycle93_assignments.tsv). The human source is GSE156243, PMID 34268881. [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/) · dataset only.

## B · Can a precursor raise somatic NAD while lowering it distally?

**The consequence of partial enzyme loss depends on the neuronal population.** In sympathetic ganglion cultures halving NMNAT2 did not detectably lower NAD or NADP. With approximately 30 percent residual NMNAT2, NAD fell by about half and neurite outgrowth was impaired. Sensory cultures did not reproduce the basal deficit. Figures 2–5. Neither the protein abundance nor the dependence of these populations can be assigned from the cortical RNA ratio. No transferable critical threshold.  [PMID 39352636](https://pubmed.ncbi.nlm.nih.gov/39352636/) · queried not full read.

**A precursor-specific counterexample makes distal NAD a separate endpoint.** Nicotinamide riboside increased somatic NAD but lowered neurite NAD in the hypomorphic setting. The loss depended on SARM1. A corresponding worsening of morphology was not detected. Figure 5 and related results. Same experiments as the partial-loss comparison. Nicotinamide alone did not significantly elevate NAD(P) in the reported normal sensory culture comparison. The riboside result does not demonstrate harm from nicotinamide.  [PMID 39352636](https://pubmed.ncbi.nlm.nih.gov/39352636/) · queried not full read.

## C · Measure transport and the recovery window

**Local glycolysis can remain necessary even with a mitochondrial substrate.** In cortical NMNAT2 deletion, distal axonal transport failed before comparable proximal changes. Catalytically active enzyme improved the phenotype. Glycolytic inhibition with methyl pyruvate present abolished NAD-mediated rescue of transport. Figures 3–6 and supplement. Complete loss and glycolytic inhibition are severe perturbations. Methyl pyruvate and pyruvate are distinct. This is a reason to preserve glucose and monitor terminal function.  [PMID 38282024](https://pubmed.ncbi.nlm.nih.gov/38282024/) · queried not full read.

**Preloading and post-event rescue give different answers.** In CA1 slices, nicotinamide pretreatment improved recovery after hypoxia prolonged for three minutes after spreading depression onset. Extending that period to five minutes removed the apparent protection. Figures 1 and 2. A negative delayed treatment result was reported without the corresponding graph. These conditions differ from repeated physiological recruitment.  [PMID 24184921](https://pubmed.ncbi.nlm.nih.gov/24184921/) · queried not full read.

## D · Decide which comparison to run first and why

**For an immediate laboratory comparison separate precursor supply from inducible defence.** A staged rat study provides an epilepsy outcome for the treatment sequence and a separate comparison against single agents for thiol measurements. Removing that study removes the main staged epilepsy precedent from this comparison. The seizure outcome does not establish superiority over both single compounds. Compare vehicle, each single, simultaneous and staggered exposure. Track parent exposure, new neuronal GSH, extracellular glutamate, equal initial work and absolute late inhibition.  [PMID 31145451](https://pubmed.ncbi.nlm.nih.gov/31145451/) · queried not full read.

**A direct salvage and substrate comparison remains tied on mechanistic value.** An adult glaucoma comparison supports a functional question about the pair. Without it, the separate animal structural comparison does not establish improved human function. The new RNA comparisons neither require nor exclude a distal salvage problem. Do not use the pair as a substitute for local measurements. With glucose held constant, distinguish NAD synthesis and consumption, axonal transport and second-train recovery over each single. A somatic rise with distal depletion would stop the rescue interpretation.  [PMID 34792559](https://pubmed.ncbi.nlm.nih.gov/34792559/) · queried not full read.

**Only one of the two delivery leaders has a joint human CSF observation.** Vitamins C and E have joint adult CSF support. Removing the related reports together removes that particular basis. Nicotinamide and creatine have separate evidence, with the parent nicotinamide increase concentrated in six of nineteen adults. Count related reports together. Both retain A under the current rubric. Requiring joint CSF separates these two, and requiring joint neuronal sufficiency leaves none of the four leaders verified. This is a sensitivity check on the decision rule.  [PMID 11461772](https://pubmed.ncbi.nlm.nih.gov/11461772/) · queried not full read.

## Reproducibility and next questions

[Screen code](cycle93.py) takes the same [cycle 92 public feature cache](cycle92.sha256) and an output path. [Tissue code](cycle93_transfer.py) takes the output directory from the pinned input root as in cycle 90. Other targets share controls. Omission bounds and label counts are exploratory. Keep two branches open. A loss of glutathione reserve favours the staged redox comparison. An independently demonstrated local energy failure with preserved work favours the precursor and substrate comparison.

## Decision and delivery review

Retain two first mechanistic questions and distinguish the delivery leaders. Use the staged redox comparison first if one assay must be selected without a documented local NAD defect. Reverse that sequence if the measured bottleneck is axonal energy recovery.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| N-acetylcysteine (NAC) (medicine and supplement) + Sulforaphane (supplement) | Stable | 1 → 1 | 3 → 3 (B) | B. The external experiment bypassed oral delivery and does not establish joint human brain exposure. |
| Nicotinamide (NAM) (supplement) + Pyruvate (metabolic substrate) | Stable | 1 → 1 | 9 → 9 (C) | C. A visual endpoint in another disease cannot substitute for measured brain exposure to pyruvate alongside nicotinamide. |
| Nicotinamide (NAM) (supplement) + Creatine (supplement) | Stable | 6 → 6 | 1 → 1 (A) | A under the stated separate central evidence rule. Joint access remains unverified and elevated parent nicotinamide was limited to a subgroup. |
| Ascorbic acid (supplement) + Alpha-tocopherol (vitamin E) (supplement) | Stable | 6 → 6 | 1 → 1 (A) | A. Joint adult CSF increase rests on one study family and is insufficient for a claim of effective neuronal exposure. |

[Decisions](cycle93_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.93.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.93.json)
