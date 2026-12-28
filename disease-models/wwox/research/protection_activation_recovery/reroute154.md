# Cycle 154 · Separate an uptake bypass from an enzyme bottleneck

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Favor the NAC and sulforaphane comparison for identifying the limiting reaction. Evidence supports a possible EAAT3 bypass by NAC, conditional on residual synthesis. A requirement for neuronal EAAT3 by sulforaphane in vivo remains unverified. Low baseline glutathione alone cannot choose the partner.

## 1 · Repeat selection

**Reselection.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), [script](reroute154.py) and [results](reroute154.tsv). Run python reroute154.py CACHE AUTHOR_METADATA OUT as in [153](sel153.md). Permute labels within the complete original annotated PV strata while leaving the other assignments fixed. Recompute presence of all three arms in each of the ten support rules for each animal in each of 19,999 draws. Two annotated PV profiles also meet the marker-only excitatory definition. Their new assignment enters both checks consistently. A rerun without them is warranted. Replay matched.

**Selection.** From 37 candidate sources the median retained is 28 (central range 23–32) versus 29 observed. The share gap is +23.56 percentage points against a median +16.97 and central range +8.56 to +25.04. Upper tail 0.05475. This is compatible with a substantial selection effect. Gclm, Gsr and Gpx1 all remain within their respective central ranges. The Wwox RNA fold 0.653 has a nominal lower tail 0.00115. A group-level perturbation signal cannot verify loss in each cell. Conditional exchangeability, marker selection and multiple post hoc contrasts preclude confirmatory inference.

## 2 · Two distinct entry routes

**Bypass.** [PMID 26572666](https://pmc.ncbi.nlm.nih.gov/articles/PMC4720670/), Figs 2–3. In EAAC1-deficient mice NAC increased neuronal GSH in CA1 and diminished oxidative injury markers. Inhibiting GCL removed both effects. [PMID 30692515](https://pmc.ncbi.nlm.nih.gov/articles/PMC6349904/), Figs 2, 4 and 7, retinal responses and GSH were preserved with NAC after EAAC1 loss but not after glial GLAST loss. Developmental windows and tissue differ. Loss of a transporter and loss of synthesis are different conditions.

**Induction.** [PMID 21593323](https://pmc.ncbi.nlm.nih.gov/articles/PMC3339848/), Fig 1 and Figs 5–7. Sulforaphane increased aspartate uptake by 51.3% in C6 cells. The EAAT3-null striatal experiment used tert-butylhydroquinone. It does not show that sulforaphane requires the same neuronal route in vivo. [PMID 14762128](https://pmc.ncbi.nlm.nih.gov/articles/PMC6793572/), Fig 1, supports an astroglial response. Require cell-specific target engagement and new GSH above each single.

## 3 · What could go wrong early?

**Current.** [PMID 30723288](https://pmc.ncbi.nlm.nih.gov/articles/PMC6785155/), Fig 3. Acute NAC in mouse CA1 evoked 36.3 pA inward current versus 0.88 pA with MK801 (4 versus 3 mice). Evoked NMDA field slope did not show a corresponding increase. Receptor dependence does not establish direct receptor reduction or xCT causation. [PMID 20130200](https://pmc.ncbi.nlm.nih.gov/articles/PMC2853968/), Fig 6, distinguishes extracellular and intracellular glutathione interventions in aged hippocampus with different readouts. Monitor tonic current alongside evoked output at comparable exposure.

## 4 · Can a low starting pool choose responders?

**Coupling.** [PMID 34572976](https://pmc.ncbi.nlm.nih.gov/articles/PMC8466838/), Fig 4B, Table 3. Open neonatal hypoxic injury series around the tenth or eleventh infusion with NAC with or without calcitriol. The lower starting value correlated with larger GSH increase. [Algebra](baseline154.py) and [results](baseline154.tsv), python baseline154.py OUT. Table means give GSH +19.9%, total creatine +8.8%, ratio of the two means +10.2%. This last calculation is a sensitivity to reference choice. It does not reproduce an individual ratio.

**Countermodel.** Assuming the reported R² of 0.21 is an ordinary inverse correlation and the same paired observations give SDs 0.28 and 0.31, a common true shift plus independent transient or measurement components reproduces the correlation. Required unshared baseline SD is 0.200 mM, 12.45% of the mean. An assumed 8% variation alone would give a weaker correlation at the implied change SD. This is a feasibility calculation, not an attribution to assay error. The report lists 24 in the table and 23 for the paired GSH test. Use two independent pretreatment measures and a randomized treatment-by-baseline interaction. [PMID 21945305](https://pubmed.ncbi.nlm.nih.gov/21945305/), Fig 1 and Table 1, severe cortical GSH depletion in Gclm-null mice did not guarantee a response to NAC.

**Next four questions.** Do ambiguous labels change the result? Which neuronal and astroglial pathways can still supply an incremental response? Does tonic activation depend on exchange at the concentrations used? How should a controlled comparison distinguish a synthesis block from reduced substrate?
