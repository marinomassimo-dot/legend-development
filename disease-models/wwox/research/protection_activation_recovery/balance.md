# Cycle 139 · The GIRK2 to HCN2 contrast survives, but the channel-family prediction does not

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Preserve a subunit question. Retire a uniform excess of GIRK relative to HCN inferred from the selected genes. Compare latency to the first spike, subsequent spacing and sustained firing independently. Reserve recovery is a competing explanation for loss of late responses.

## 1 · Does the organoid direction transfer?

**Transfer.** [Analysis note](balance_plan.md), [GSE156243 organoids](balance_human.tsv) and [GSE158684 matched P17 excitatory nuclei](balance.tsv). Relative KCNJ6/HCN2 is 2.073 in loss versus control organoids, single omissions 1.917–2.262. All eight cross-group pairs are ordered, but only two control and four loss libraries from one background. Mouse state-matched Kcnj6 rises to 1.141 and Hcn2 falls to 0.897. Their relative shift of 1.271 persists with the stricter gate at 1.366, and with depth alone at 1.242 and 1.275. One pool per condition. This is cross-model agreement of a relative signal, not replication of a current.

**Exception.** In Prox1-detected profiles the ratio moves from 1.113 to 0.955 with stricter inclusion. Outside that subset it moves from 1.349 to 1.491. The prediction of a uniform shift fails the prespecified subgroup sensitivity. Neither detection state is a definitive anatomical label.

## 2 · What happens to sister subunits?

**Families.** In matched mouse profiles Kcnj3 is 0.780 and Hcn1 is 1.102. Summed Kcnj3, Kcnj6 and Kcnj9 relative to summed Hcn1–4 move to 0.835 in mouse and 1.163 in organoids. Equal weighting of transcript counts is a stress test. Distinct channel stoichiometry, localization, gene lengths and nuclear capture make it unsuitable as a conductance estimate. Adora1 in matched mouse profiles is 0.524, so increased activation through this receptor cannot be assumed from Kcnj6.

**Identity.** [PMID 16339040](https://pmc.ncbi.nlm.nih.gov/articles/PMC6725904/), Figures 4 and 8. In mouse CA1 either GIRK1 or GIRK2 loss substantially reduced baclofen current, whereas GIRK1 loss largely spared a nigral response. [PMID 28487514](https://pmc.ncbi.nlm.nih.gov/articles/PMC5431628/), Figures 3 and 6. GIRK2a and GIRK2c restored slow synaptic responses with stronger relative distal support by the longer GIRK2c. Somatic current can obscure a difference in dendritic recruitment. Check whether annotated Kcnj6 transcripts in Wwox models permit this distinction before assigning an isoform.

## 3 · Does restarting imply sustained firing?

**Rebound.** [PMID 41006064](https://pmc.ncbi.nlm.nih.gov/articles/PMC12572932/), Figure 6B–E and supplements. In adult mouse dopamine neurons projecting to dorsolateral striatum, mean rebound latency after hyperpolarization was 0.189 s without D2/GABA-B blockade and about 0.11 s in a separate tertiapin-Q condition. First-interval frequency was 3.54 ± 1.42 versus 9.52 ± 9.87 Hz (mean ± SD). The dispersion and projection dependence matter. The HCN perturbation separated latency from rebound gain. This is a physiological precedent. No direct mapping to thalamic activity, voluntary movement or post-event awareness in WOREE.

## 4 · Which comparator would isolate the brake?

**Load.** [PMID 23637187](https://pmc.ncbi.nlm.nih.gov/articles/PMC3814621/), Figures 1–2 and 5, strong trains with uptake inhibition recruited slow GABA-B responses in only a subset of rat hippocampal interneurons. [PMID 31843812](https://pmc.ncbi.nlm.nih.gov/articles/PMC7011113/), Figure 2, the ganaxolone and tiagabine comparison tested tonic GABA-A current with much lower tiagabine and spiking blocked. A slow inhibitory action on an interneuron is a possible state-specific liability. These two assays cannot establish that it occurs during combination exposure.

**Choice.** Hold the pair pending native post-train recruitment and separate slow current. For retigabine plus beta-hydroxybutyrate, Kcnq2 and Kcnq3 RNA in the matched mouse group are 1.363 and 1.097. Neither a shortage nor a need for more potassium conductance is established. In an energy comparison keep the membrane trajectory and delivered work visible. Faster first firing alone does not qualify as sustained function.

**Replay.** Run `python3 -B PATH/balance.py OUTPUT` with the [existing inputs](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). Reuse cycle 136 matching, ratios of means in nuclei and geometric means of within-library ratios in organoids. Zero counts are not imputed. Both tables matched on replay.

**Next four questions.** Do P47T regions and acquired seizure models have the same Kcnj6/Hcn2 contrast? Does mouse annotation permit separation of the two GIRK2 tails? Which component changes after removing incomplete coding models? What would distinguish a change in receptor coupling from altered energy demand after a pause?
